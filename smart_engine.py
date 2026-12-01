import pandas as pd
import numpy as np
from db_config import fetch_dataframe, execute_query, get_connection

def load_master_data():
    df_brand = fetch_dataframe("SELECT * FROM brand ORDER BY nama_brand ASC")
    df_kriteria = fetch_dataframe("SELECT * FROM kriteria ORDER BY id_kriteria ASC")
    df_skala = fetch_dataframe("SELECT * FROM skala_rating ORDER BY id_kriteria ASC, batas_bawah ASC")
    query_sp = """
        SELECT s.id_smartphone, s.kode_alternatif, b.id_brand, b.nama_brand, s.nama_model,
               s.storage_gb, s.ram_gb, s.ukuran_layar_inci, s.kamera_utama_mp,
               s.kapasitas_baterai_mah, s.harga_usd, s.harga_rupiah
        FROM smartphone s
        JOIN brand b ON s.id_brand = b.id_brand
        ORDER BY s.id_smartphone ASC
    """
    df_smartphone = fetch_dataframe(query_sp)
    return df_brand, df_kriteria, df_skala, df_smartphone

def hitung_smart_jurnal(df_smartphone, df_kriteria, df_skala):
    """
    Menghitung metode SMART sesuai rumus jurnal menggunakan bobot aktif di database.
    """
    if df_smartphone.empty:
        return pd.DataFrame(), pd.DataFrame(), pd.DataFrame(), pd.DataFrame()

    df_sp = df_smartphone.copy()
    num_cols = ['storage_gb', 'ram_gb', 'ukuran_layar_inci', 'kamera_utama_mp',
                'kapasitas_baterai_mah', 'harga_usd', 'harga_rupiah']
    for col in num_cols:
        df_sp[col] = df_sp[col].astype(float)

    kriteria_col_map = {
        'C1': 'storage_gb',
        'C2': 'ram_gb',
        'C3': 'ukuran_layar_inci',
        'C4': 'kamera_utama_mp',
        'C5': 'kapasitas_baterai_mah',
        'C6': 'harga_rupiah'
    }

    df_rating = df_sp[['kode_alternatif', 'nama_brand', 'nama_model']].copy()
    df_utility = df_sp[['kode_alternatif', 'nama_brand', 'nama_model']].copy()
    df_terbobot = df_sp[['kode_alternatif', 'nama_brand', 'nama_model']].copy()

    total_bobot = float(df_kriteria['bobot'].sum())

    for _, k_row in df_kriteria.iterrows():
        id_k = k_row['id_kriteria']
        kode = k_row['kode_kriteria']
        bobot = float(k_row['bobot'])
        col_sumber = kriteria_col_map[kode]
        skala_k = df_skala[df_skala['id_kriteria'] == id_k]

        # 1. Konversi Rating (10 - 100)
        ratings = np.zeros(len(df_sp), dtype=float)
        nilai_series = df_sp[col_sumber].values
        for _, s_row in skala_k.iterrows():
            b_bawah = float(s_row['batas_bawah'])
            b_atas = float(s_row['batas_atas']) if pd.notnull(s_row['batas_atas']) else None
            r_val = float(s_row['nilai_rating'])
            if b_atas is None:
                mask = (nilai_series >= b_bawah)
            else:
                mask = (nilai_series >= b_bawah) & (nilai_series < b_atas)
            ratings[mask] = r_val

        df_rating[kode] = ratings.astype(int)

        # 2. Utility sesuai Jurnal: 100 x (100 - Rating) / 100
        util = 100.0 * (100.0 - ratings) / 100.0
        df_utility[kode] = np.round(util, 2)

        # 3. Skor Terbobot = (bobot / total_bobot) * utility
        bobot_norm = bobot / total_bobot
        df_terbobot[kode] = np.round(util * bobot_norm, 4)

    # 4. Nilai Akhir & Peringkat
    kode_list = list(kriteria_col_map.keys())
    df_hasil = df_sp[['id_smartphone', 'kode_alternatif', 'nama_brand', 'nama_model',
                      'storage_gb', 'ram_gb', 'ukuran_layar_inci', 'kamera_utama_mp',
                      'kapasitas_baterai_mah', 'harga_usd', 'harga_rupiah']].copy()
    df_hasil['nilai_akhir'] = np.round(df_terbobot[kode_list].sum(axis=1), 4)
    df_hasil = df_hasil.sort_values(by=['nilai_akhir', 'id_smartphone'], ascending=[False, True]).reset_index(drop=True)
    df_hasil['peringkat'] = df_hasil['nilai_akhir'].rank(method='min', ascending=False).astype(int)

    return df_rating, df_utility, df_terbobot, df_hasil

def sinkron_penilaian_dan_ranking():
    """
    Memperbarui tabel 'penilaian' dan 'hasil_perangkingan' di MySQL setiap kali
    data smartphone atau bobot kriteria ditambah, diubah, atau dihapus.
    """
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM hasil_perangkingan")
        cursor.execute("DELETE FROM penilaian")

        query_insert_penilaian = """
            INSERT INTO penilaian (id_smartphone, id_kriteria, nilai_rating, utility, skor_terbobot)
            SELECT v.id_smartphone, k.id_kriteria, s.nilai_rating,
                   100 * (100 - s.nilai_rating) / 100,
                   k.bobot * (100 * (100 - s.nilai_rating) / 100) / t.total_bobot
            FROM (
                SELECT id_smartphone, 'C1' AS kode, storage_gb              AS nilai FROM smartphone
                UNION ALL SELECT id_smartphone, 'C2', ram_gb                FROM smartphone
                UNION ALL SELECT id_smartphone, 'C3', ukuran_layar_inci     FROM smartphone
                UNION ALL SELECT id_smartphone, 'C4', kamera_utama_mp       FROM smartphone
                UNION ALL SELECT id_smartphone, 'C5', kapasitas_baterai_mah FROM smartphone
                UNION ALL SELECT id_smartphone, 'C6', harga_rupiah          FROM smartphone
            ) v
            JOIN kriteria k     ON k.kode_kriteria = v.kode
            JOIN skala_rating s ON s.id_kriteria = k.id_kriteria
                               AND v.nilai >= s.batas_bawah
                               AND (s.batas_atas IS NULL OR v.nilai < s.batas_atas)
            CROSS JOIN (SELECT SUM(bobot) AS total_bobot FROM kriteria) t
        """
        cursor.execute(query_insert_penilaian)

        query_insert_ranking = """
            INSERT INTO hasil_perangkingan (id_smartphone, nilai_akhir, peringkat)
            SELECT x.id_smartphone, x.nilai_akhir, RANK() OVER (ORDER BY x.nilai_akhir DESC)
            FROM (SELECT id_smartphone, SUM(skor_terbobot) AS nilai_akhir
                  FROM penilaian GROUP BY id_smartphone) x
        """
        cursor.execute(query_insert_ranking)
        conn.commit()
    except Exception as e:
        conn.rollback()
        raise RuntimeError(f"Gagal menyinkronkan perhitungan ke database: {e}")
    finally:
        cursor.close()
        conn.close()

# ==============================================================================
# CRUD DATA SMARTPHONE
# ==============================================================================
def tambah_smartphone(kode_alternatif, nama_brand_baru_atau_pilih, nama_model,
                      storage_gb, ram_gb, ukuran_layar_inci, kamera_utama_mp,
                      kapasitas_baterai_mah, harga_usd):
    nama_brand = nama_brand_baru_atau_pilih.strip()
    df_b = fetch_dataframe("SELECT id_brand FROM brand WHERE LOWER(nama_brand) = LOWER(%s)", (nama_brand,))
    if df_b.empty:
        id_brand = execute_query("INSERT INTO brand (nama_brand) VALUES (%s)", (nama_brand,))
    else:
        id_brand = int(df_b.iloc[0]['id_brand'])

    query = """
        INSERT INTO smartphone
        (kode_alternatif, id_brand, nama_model, storage_gb, ram_gb, ukuran_layar_inci,
         kamera_utama_mp, kapasitas_baterai_mah, harga_usd)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
    """
    execute_query(query, (
        kode_alternatif.strip().upper(), id_brand, nama_model.strip(),
        int(storage_gb), int(ram_gb), float(ukuran_layar_inci),
        float(kamera_utama_mp), int(kapasitas_baterai_mah), float(harga_usd)
    ))
    sinkron_penilaian_dan_ranking()

def ubah_smartphone(id_smartphone, kode_alternatif, nama_brand_baru_atau_pilih, nama_model,
                    storage_gb, ram_gb, ukuran_layar_inci, kamera_utama_mp,
                    kapasitas_baterai_mah, harga_usd):
    nama_brand = nama_brand_baru_atau_pilih.strip()
    df_b = fetch_dataframe("SELECT id_brand FROM brand WHERE LOWER(nama_brand) = LOWER(%s)", (nama_brand,))
    if df_b.empty:
        id_brand = execute_query("INSERT INTO brand (nama_brand) VALUES (%s)", (nama_brand,))
    else:
        id_brand = int(df_b.iloc[0]['id_brand'])

    query = """
        UPDATE smartphone
        SET kode_alternatif = %s,
            id_brand = %s,
            nama_model = %s,
            storage_gb = %s,
            ram_gb = %s,
            ukuran_layar_inci = %s,
            kamera_utama_mp = %s,
            kapasitas_baterai_mah = %s,
            harga_usd = %s
        WHERE id_smartphone = %s
    """
    execute_query(query, (
        kode_alternatif.strip().upper(), id_brand, nama_model.strip(),
        int(storage_gb), int(ram_gb), float(ukuran_layar_inci),
        float(kamera_utama_mp), int(kapasitas_baterai_mah), float(harga_usd),
        int(id_smartphone)
    ))
    sinkron_penilaian_dan_ranking()

def hapus_smartphone(id_smartphone):
    execute_query("DELETE FROM smartphone WHERE id_smartphone = %s", (int(id_smartphone),))
    sinkron_penilaian_dan_ranking()

# ==============================================================================
# CRUD / UPDATE & RESET BOBOT KRITERIA
# ==============================================================================
def update_bobot_kriteria(bobot_dict):
    """
    bobot_dict: {'C1': 20, 'C2': 15, ...} dengan total harus = 100
    """
    total = sum(int(v) for v in bobot_dict.values())
    if total != 100:
        raise ValueError(f"Total bobot semua kriteria harus tepat 100% (saat ini: {total}%).")

    conn = get_connection()
    try:
        cursor = conn.cursor()
        for kode, nilai_bobot in bobot_dict.items():
            cursor.execute(
                "UPDATE kriteria SET bobot = %s WHERE kode_kriteria = %s",
                (int(nilai_bobot), kode)
            )
        conn.commit()
    except Exception as e:
        conn.rollback()
        raise RuntimeError(f"Gagal memperbarui bobot kriteria: {e}")
    finally:
        cursor.close()
        conn.close()

    sinkron_penilaian_dan_ranking()

def reset_bobot_jurnal():
    bobot_default = {
        'C1': 20,
        'C2': 15,
        'C3': 10,
        'C4': 12,
        'C5': 18,
        'C6': 25
    }
    update_bobot_kriteria(bobot_default)
