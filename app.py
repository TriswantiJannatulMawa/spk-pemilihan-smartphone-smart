import streamlit as st
from smart_engine import (
    load_master_data,
    hitung_smart_jurnal,
    tambah_smartphone,
    ubah_smartphone,
    hapus_smartphone,
    update_bobot_kriteria,
    reset_bobot_jurnal
)

# ==============================================================================
# KONFIGURASI HALAMAN & MODERN UI STYLING (ROSE PINK & MAROON EDITION)
# ==============================================================================
st.set_page_config(
    page_title="SPK Pemilihan Smartphone • SMART",
    page_icon="",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    /* Global Typography & Background */
    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
    }
    .stApp {
        background-color: #FFF9FA;
    }

    /* Sembunyikan Sidebar & Header Bawaan */
    [data-testid="stSidebar"], [data-testid="collapsedControl"] {
        display: none !important;
    }
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}

    .block-container {
        padding-top: 1.8rem;
        padding-bottom: 3rem;
        max-width: 1240px;
    }

    /* Hero Banner Header */
    .hero-banner {
        background: linear-gradient(135deg, #6B142C 0%, #9F1D42 52%, #FF4F81 100%);
        border-radius: 20px;
        padding: 1.75rem 2.2rem;
        color: #FFFFFF;
        box-shadow: 0 12px 28px -8px rgba(107, 20, 44, 0.35);
        margin-bottom: 1.4rem;
        position: relative;
        overflow: hidden;
    }
    .hero-pill {
        display: inline-block;
        background: rgba(255, 255, 255, 0.16);
        backdrop-filter: blur(6px);
        border: 1px solid rgba(255, 255, 255, 0.28);
        border-radius: 999px;
        padding: 0.28rem 0.85rem;
        font-size: 0.76rem;
        font-weight: 600;
        letter-spacing: 0.4px;
        margin-bottom: 0.65rem;
        color: #FFE4EC;
    }
    .hero-title {
        font-size: 1.95rem;
        font-weight: 800;
        line-height: 1.2;
        margin-bottom: 0.35rem;
        color: #FFFFFF;
    }
    .hero-subtitle {
        font-size: 0.94rem;
        color: #FFE4EC;
        opacity: 0.92;
        margin: 0;
    }

    /* KPI Summary Cards */
    .kpi-card {
        background: #FFFFFF;
        border: 1px solid #F8D7E0;
        border-radius: 16px;
        padding: 1rem 1.25rem;
        box-shadow: 0 4px 14px rgba(107, 20, 44, 0.04);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }
    .kpi-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 20px rgba(255, 79, 129, 0.12);
    }
    .kpi-label {
        font-size: 0.78rem;
        font-weight: 600;
        color: #884A5B;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin-bottom: 0.25rem;
    }
    .kpi-value {
        font-size: 1.45rem;
        font-weight: 800;
        color: #5C1126;
    }
    .kpi-sub {
        font-size: 0.78rem;
        color: #9E6B79;
        margin-top: 0.15rem;
    }

    /* Filter Container Card */
    .filter-label-header {
        font-size: 0.85rem;
        font-weight: 700;
        color: #6B142C;
        margin-top: 0.4rem;
        margin-bottom: 0.35rem;
    }

    /* Styling Input & Selectbox */
    div[data-baseweb="select"] > div,
    div[data-baseweb="input"] > div {
        border-radius: 12px !important;
        border-color: #F3C6D3 !important;
        background-color: #FFFFFF !important;
    }
    div[data-baseweb="select"] > div:focus-within,
    div[data-baseweb="input"] > div:focus-within {
        border-color: #FF4F81 !important;
        box-shadow: 0 0 0 2px rgba(255, 79, 129, 0.2) !important;
    }

    /* Top Navbar Tabs Pill Styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
        background-color: #FFFFFF;
        padding: 0.45rem;
        border-radius: 16px;
        border: 1px solid #F8D7E0;
        box-shadow: 0 4px 12px rgba(107, 20, 44, 0.04);
        margin-bottom: 1.2rem;
    }
    .stTabs [data-baseweb="tab"] {
        height: 44px;
        border-radius: 12px;
        padding: 0 1.2rem;
        font-weight: 600;
        font-size: 0.9rem;
        color: #6B142C;
        background-color: transparent;
        border: none !important;
    }
    .stTabs [data-baseweb="tab"]:hover {
        background-color: #FFF0F4;
        color: #FF4F81;
    }
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #6B142C 0%, #FF4F81 100%) !important;
        color: #FFFFFF !important;
        box-shadow: 0 4px 12px rgba(255, 79, 129, 0.3);
    }
    .stTabs [data-baseweb="tab-highlight"] {
        display: none !important;
    }

    /* Top 3 Podium Cards */
    .podium-card {
        background: #FFFFFF;
        border-radius: 18px;
        padding: 1.3rem 1.4rem;
        border: 1px solid #F8D7E0;
        box-shadow: 0 8px 22px rgba(107, 20, 44, 0.06);
        position: relative;
        transition: all 0.25s ease;
        height: 100%;
    }
    .podium-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 14px 28px rgba(255, 79, 129, 0.16);
        border-color: #FF7AA2;
    }
    .podium-gold {
        background: linear-gradient(160deg, #FFFFFF 45%, #FFF0F5 100%);
        border: 2px solid #FF4F81;
    }
    .podium-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 0.65rem;
    }
    .rank-pill {
        background: linear-gradient(135deg, #6B142C, #FF4F81);
        color: #FFFFFF;
        font-size: 0.78rem;
        font-weight: 700;
        padding: 0.25rem 0.75rem;
        border-radius: 999px;
    }
    .rank-pill-soft {
        background: #FFE4EC;
        color: #6B142C;
        font-size: 0.78rem;
        font-weight: 700;
        padding: 0.25rem 0.75rem;
        border-radius: 999px;
    }
    .code-tag {
        font-size: 0.78rem;
        font-weight: 700;
        color: #9E6B79;
        background: #FFF5F8;
        padding: 0.2rem 0.55rem;
        border-radius: 8px;
        border: 1px solid #F8D7E0;
    }
    .phone-title {
        font-size: 1.22rem;
        font-weight: 800;
        color: #3D0A18;
        margin-bottom: 0.35rem;
    }
    .score-box {
        display: inline-block;
        background: #FFF0F5;
        border: 1px solid #FFC2D4;
        color: #B91C47;
        font-size: 0.95rem;
        font-weight: 800;
        padding: 0.3rem 0.75rem;
        border-radius: 10px;
        margin-bottom: 0.85rem;
    }
    .spec-grid {
        display: grid;
        grid-template-columns: repeat(2, 1fr);
        gap: 0.45rem;
        border-top: 1px dashed #F3C6D3;
        padding-top: 0.75rem;
        font-size: 0.8rem;
        color: #5C2B38;
    }
    .spec-item {
        background: #FFF9FA;
        padding: 0.32rem 0.55rem;
        border-radius: 8px;
        font-weight: 500;
    }
    .price-banner {
        margin-top: 0.65rem;
        background: #6B142C;
        color: #FFFFFF;
        text-align: center;
        padding: 0.42rem;
        border-radius: 10px;
        font-weight: 700;
        font-size: 0.88rem;
    }

    /* Section Header */
    .section-heading {
        font-size: 1.15rem;
        font-weight: 700;
        color: #5C1126;
        margin-bottom: 0.2rem;
    }

    /* Buttons */
    .stButton > button, .stDownloadButton > button, .stFormSubmitButton > button {
        background: linear-gradient(135deg, #6B142C 0%, #FF4F81 100%) !important;
        color: #FFFFFF !important;
        border: none !important;
        border-radius: 12px !important;
        font-weight: 600 !important;
        padding: 0.5rem 1.2rem !important;
        box-shadow: 0 4px 12px rgba(255, 79, 129, 0.25) !important;
        transition: all 0.2s ease !important;
    }
    .stButton > button:hover, .stDownloadButton > button:hover, .stFormSubmitButton > button:hover {
        transform: translateY(-1px) !important;
        box-shadow: 0 6px 16px rgba(255, 79, 129, 0.38) !important;
        opacity: 0.95 !important;
    }
    .stButton > button:disabled {
        background: #E5E7EB !important;
        color: #9CA3AF !important;
        box-shadow: none !important;
    }
</style>
""", unsafe_allow_html=True)

# ==============================================================================
# LOAD & HITUNG DATA
# ==============================================================================
try:
    df_brand, df_kriteria, df_skala, df_smartphone = load_master_data()
except Exception as e:
    st.error(f"❌ Koneksi Database MySQL Gagal: {e}")
    st.info("Pastikan MySQL di Laragon/XAMPP aktif dan `db_spk_smartphone_smart.sql` sudah di-import.")
    st.stop()

df_rating_all, df_utility_all, df_terbobot_all, df_hasil_all = hitung_smart_jurnal(
    df_smartphone, df_kriteria, df_skala
)

# ==============================================================================
# HERO HEADER BANNER
# ==============================================================================
st.markdown("""
<div class="hero-banner">
    <div class="hero-pill">DECISION SUPPORT SYSTEM • METODE SMART</div>
    <div class="hero-title">SPK Pemilihan Smartphone Terbaik</div>
    <p class="hero-subtitle">Sistem Pendukung Keputusan berbasis <b>Simple Multi-Attribute Rating Technique</b> terintegrasi MySQL dengan evaluasi kriteria <i>Cost</i> & <i>Benefit</i>.</p>
</div>
""", unsafe_allow_html=True)

# ==============================================================================
# BARIS FILTER PENCARIAN (LEBAR PENUH & RAPI)
# ==============================================================================
st.markdown('<div class="filter-label-header">Filter Rekomendasi Berdasarkan Brand, Cost (Harga), & Benefit (RAM)</div>', unsafe_allow_html=True)
c_brand, c_cost, c_benefit, c_search = st.columns([1.1, 1.2, 1.1, 1.5])

with c_brand:
    opsi_brand = ["Semua Brand"] + df_brand['nama_brand'].tolist()
    selected_brand = st.selectbox("Brand", opsi_brand)

with c_cost:
    opsi_harga = [
        "Semua Harga",
        "< Rp 4 Juta",
        "Rp 4 - 9 Juta",
        "Rp 9 - 14 Juta",
        ">= Rp 14 Juta"
    ]
    selected_harga = st.selectbox("Filter Cost (Harga)", opsi_harga)

with c_benefit:
    opsi_ram = [
        "Semua RAM",
        "RAM >= 4 GB",
        "RAM >= 6 GB",
        "RAM >= 8 GB",
        "RAM >= 12 GB"
    ]
    selected_ram = st.selectbox("Filter Benefit (RAM)", opsi_ram)

with c_search:
    search_query = st.text_input("Cari Model / Kode", placeholder="Ketik model atau kode (misal: A1, Galaxy, iPhone)...")

# Terapkan Filter
df_tampil = df_hasil_all.copy()

if selected_brand != "Semua Brand":
    df_tampil = df_tampil[df_tampil['nama_brand'] == selected_brand]

if selected_harga == "< Rp 4 Juta":
    df_tampil = df_tampil[df_tampil['harga_rupiah'] < 4000000]
elif selected_harga == "Rp 4 - 9 Juta":
    df_tampil = df_tampil[(df_tampil['harga_rupiah'] >= 4000000) & (df_tampil['harga_rupiah'] < 9000000)]
elif selected_harga == "Rp 9 - 14 Juta":
    df_tampil = df_tampil[(df_tampil['harga_rupiah'] >= 9000000) & (df_tampil['harga_rupiah'] < 14000000)]
elif selected_harga == ">= Rp 14 Juta":
    df_tampil = df_tampil[df_tampil['harga_rupiah'] >= 14000000]

if selected_ram == "RAM >= 4 GB":
    df_tampil = df_tampil[df_tampil['ram_gb'] >= 4]
elif selected_ram == "RAM >= 6 GB":
    df_tampil = df_tampil[df_tampil['ram_gb'] >= 6]
elif selected_ram == "RAM >= 8 GB":
    df_tampil = df_tampil[df_tampil['ram_gb'] >= 8]
elif selected_ram == "RAM >= 12 GB":
    df_tampil = df_tampil[df_tampil['ram_gb'] >= 12]

if search_query.strip():
    q = search_query.strip().lower()
    df_tampil = df_tampil[
        df_tampil['nama_model'].str.lower().str.contains(q) |
        df_tampil['nama_brand'].str.lower().str.contains(q) |
        df_tampil['kode_alternatif'].str.lower().str.contains(q)
    ]

st.markdown("<div style='height: 0.4rem;'></div>", unsafe_allow_html=True)

# ==============================================================================
# TOP NAVBAR (4 TAB UTAMA)
# ==============================================================================
nav_hasil, nav_detail, nav_kriteria, nav_crud_data = st.tabs([
    "Hasil Perangkingan",
    "Transparansi Perhitungan",
    "Kriteria & Bobot (CRUD)",
    "Kelola Data Smartphone (CRUD)"
])

# ==============================================================================
# TAB 1: HASIL PERANGKINGAN (TOP 3 PODIUM + TABEL FULL WIDTH HIGHLIGHT TOP 10)
# ==============================================================================
with nav_hasil:
    if df_tampil.empty:
        st.warning("Tidak ada smartphone yang cocok dengan kombinasi filter Cost, Benefit, atau kata kunci tersebut.")
    else:
        st.markdown('<div class="section-heading">Top 3 Rekomendasi Tertinggi</div>', unsafe_allow_html=True)
        st.caption("Kartu peringkat teratas berdasarkan kalkulasi nilai akhir metode SMART.")

        top3 = df_tampil.head(3)
        cols_top = st.columns(3)
        medals = ["Peringkat #1", "Peringkat #2", "Peringkat #3"]

        for idx in range(len(top3)):
            row = top3.iloc[idx]
            card_class = "podium-card podium-gold" if idx == 0 else "podium-card"
            pill_class = "rank-pill" if idx == 0 else "rank-pill-soft"

            with cols_top[idx]:
                st.markdown(f"""
                <div class="{card_class}">
                    <div class="podium-header">
                        <span class="{pill_class}">{medals[idx]}</span>
                        <span class="code-tag">Kode: {row['kode_alternatif']}</span>
                    </div>
                    <div class="phone-title">{row['nama_brand']} {row['nama_model']}</div>
                    <div class="score-box">Skor SMART: {row['nilai_akhir']:.4f}</div>
                    <div class="spec-grid">
                        <div class="spec-item">{int(row['storage_gb'])} GB Storage</div>
                        <div class="spec-item">{int(row['ram_gb'])} GB RAM</div>
                        <div class="spec-item">{row['kamera_utama_mp']:.0f} MP Kamera</div>
                        <div class="spec-item">{int(row['kapasitas_baterai_mah'])} mAh</div>
                    </div>
                    <div class="price-banner">Rp {row['harga_rupiah']:,.0f}</div>
                </div>
                """, unsafe_allow_html=True)

        st.markdown("<div style='height: 1.4rem;'></div>", unsafe_allow_html=True)

        st.markdown(f'<div class="section-heading">Daftar Peringkat Lengkap ({len(df_tampil)} Smartphone)</div>', unsafe_allow_html=True)

        tabel_df = df_tampil[[
            'peringkat', 'kode_alternatif', 'nama_brand', 'nama_model',
            'nilai_akhir', 'harga_rupiah', 'storage_gb', 'ram_gb',
            'kamera_utama_mp', 'kapasitas_baterai_mah'
        ]].copy()
        tabel_df.columns = [
            'Peringkat', 'Kode', 'Brand', 'Model',
            'Nilai Akhir', 'Harga (Rp)', 'Storage (GB)', 'RAM (GB)',
            'Kamera (MP)', 'Baterai (mAh)'
        ]

        def highlight_top10(row):
            if row['Peringkat'] <= 10:
                return ['background-color: #FFE4EC; color: #6B142C; font-weight: 700;'] * len(row)
            return [''] * len(row)

        styled_df = (
            tabel_df.style
            .apply(highlight_top10, axis=1)
            .format({
                'Nilai Akhir': '{:.4f}',
                'Harga (Rp)': 'Rp {:,.0f}',
                'Storage (GB)': '{:.0f}',
                'RAM (GB)': '{:.0f}',
                'Kamera (MP)': '{:.0f}',
                'Baterai (mAh)': '{:.0f}'
            })
        )

        st.dataframe(styled_df, use_container_width=True, height=500, hide_index=True)

        csv_data = tabel_df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="⬇️ Unduh Laporan Peringkat (CSV)",
            data=csv_data,
            file_name="hasil_ranking_smart.csv",
            mime="text/csv"
        )

# ==============================================================================
# TAB 2: TRANSPARANSI PERHITUNGAN
# ==============================================================================
with nav_detail:
    st.markdown('<div class="section-heading">Transparansi Tahapan Perhitungan SMART</div>', unsafe_allow_html=True)
    st.caption("Telusuri perubahan nilai dari spesifikasi mentah, konversi skala rating, nilai utility, hingga skor terbobot akhir.")

    kode_aktif = set(df_tampil['kode_alternatif'])

    t1, t2, t3, t4 = st.tabs([
        "1️⃣ Data Mentah Spesifikasi",
        "2️⃣ Matriks Nilai Rating (10–100)",
        "3️⃣ Matriks Utility (100 - Rating)",
        "4️⃣ Matriks Skor Terbobot"
    ])

    with t1:
        st.dataframe(
            df_smartphone[df_smartphone['kode_alternatif'].isin(kode_aktif)].drop(columns=['id_smartphone', 'id_brand']),
            use_container_width=True, height=460, hide_index=True
        )

    with t2:
        st.dataframe(
            df_rating_all[df_rating_all['kode_alternatif'].isin(kode_aktif)],
            use_container_width=True, height=460, hide_index=True
        )

    with t3:
        st.caption("Rumus Utility sesuai Jurnal: $u_i(a_i) = 100 \times (100 - \text{Rating}) / 100$")
        st.dataframe(
            df_utility_all[df_utility_all['kode_alternatif'].isin(kode_aktif)],
            use_container_width=True, height=460, hide_index=True
        )

    with t4:
        df_tb = df_terbobot_all[df_terbobot_all['kode_alternatif'].isin(kode_aktif)].copy()
        df_tb['Nilai Akhir'] = df_tb[['C1', 'C2', 'C3', 'C4', 'C5', 'C6']].sum(axis=1)
        st.dataframe(df_tb, use_container_width=True, height=460, hide_index=True)

# ==============================================================================
# TAB 3: KRITERIA, BOBOT (CRUD) & SKALA RATING
# ==============================================================================
with nav_kriteria:
    st.markdown('<div class="section-heading">Manajemen Bobot Kriteria (Cost & Benefit) & Skala Rating</div>', unsafe_allow_html=True)
    c_left, c_right = st.columns([1.2, 1.3])

    with c_left:
        st.markdown("**Tabel Bobot & Sifat Kriteria Aktif**")
        df_k_view = df_kriteria[['kode_kriteria', 'nama_kriteria', 'satuan', 'bobot']].copy()
        df_k_view['Jenis'] = df_k_view['kode_kriteria'].apply(
            lambda x: 'Cost (Makin murah makin baik)' if x == 'C6' else 'Benefit (Makin besar makin baik)'
        )
        df_k_view['Normalisasi'] = (df_k_view['bobot'] / df_k_view['bobot'].sum()).round(2)
        df_k_view = df_k_view[['kode_kriteria', 'nama_kriteria', 'Jenis', 'bobot', 'Normalisasi']]
        df_k_view.columns = ['Kode', 'Kriteria', 'Sifat Kriteria', 'Bobot (%)', 'Normalisasi']
        st.dataframe(df_k_view, use_container_width=True, hide_index=True)

        st.markdown("---")
        st.markdown("**Ubah Bobot Kriteria (Total Wajib 100%)**")
        with st.form("form_ubah_bobot"):
            bobot_input = {}
            cols_b1 = st.columns(3)
            cols_b2 = st.columns(3)
            semua_cols_b = cols_b1 + cols_b2

            for idx, row_k in df_kriteria.iterrows():
                kode_k = row_k['kode_kriteria']
                nama_k = row_k['nama_kriteria']
                val_k = int(row_k['bobot'])
                with semua_cols_b[idx]:
                    bobot_input[kode_k] = st.number_input(
                        f"{kode_k} - {nama_k} (%)",
                        min_value=1,
                        max_value=95,
                        value=val_k,
                        step=1
                    )

            total_sementara = sum(bobot_input.values())
            if total_sementara == 100:
                st.success(f"Total Bobot: **{total_sementara}%** (Valid & Siap Disimpan)")
            else:
                st.warning(f"Total Bobot saat ini: **{total_sementara}%** — sesuaikan agar tepat **100%**.")

            btn_col1, btn_col2 = st.columns(2)
            with btn_col1:
                simpan_bobot = st.form_submit_button("Simpan Bobot Baru", use_container_width=True)
            with btn_col2:
                reset_bobot = st.form_submit_button("Reset ke Bobot Jurnal", use_container_width=True)

            if simpan_bobot:
                try:
                    update_bobot_kriteria(bobot_input)
                    st.success("✅ Bobot kriteria berhasil diperbarui & perangkingan dihitung ulang!")
                    st.rerun()
                except Exception as e:
                    st.error(f"❌ {e}")

            if reset_bobot:
                try:
                    reset_bobot_jurnal()
                    st.success("✅ Bobot dikembalikan ke standar jurnal (20/15/10/12/18/25%)!")
                    st.rerun()
                except Exception as e:
                    st.error(f"❌ {e}")

    with c_right:
        st.markdown("**Tabel Skala Konversi Rating (10 – 100)**")
        df_s_view = df_skala.merge(df_kriteria[['id_kriteria', 'kode_kriteria', 'nama_kriteria']], on='id_kriteria')
        df_s_view = df_s_view[['kode_kriteria', 'nama_kriteria', 'label_rentang', 'nilai_rating']]
        df_s_view.columns = ['Kode', 'Kriteria', 'Rentang Nilai', 'Rating']
        st.dataframe(df_s_view, use_container_width=True, height=580, hide_index=True)

# ==============================================================================
# TAB 4: KELOLA DATA SMARTPHONE (CRUD: TAMBAH, UBAH, HAPUS)
# ==============================================================================
with nav_crud_data:
    st.markdown('<div class="section-heading">Kelola Data Alternatif Smartphone (Tambah, Edit & Hapus)</div>', unsafe_allow_html=True)
    st.caption("Setiap perubahan data akan langsung disimpan ke MySQL dan memperbarui hasil perangkingan SMART secara otomatis.")

    sub_tambah, sub_edit, sub_hapus = st.tabs([
        "Tambah Smartphone Baru",
        "Edit Data Smartphone",
        "Hapus Data Smartphone"
    ])

    # 1. TAMBAH DATA
    with sub_tambah:
        with st.form("form_tambah_sp", clear_on_submit=True):
            next_num = len(df_smartphone) + 1
            default_kode = f"A{next_num}"

            col1, col2, col3 = st.columns(3)
            with col1:
                in_kode = st.text_input("Kode Alternatif", value=default_kode, placeholder="Contoh: A408")
                in_brand_pilih = st.selectbox("Pilih Brand yang Ada", ["-- Ketik Brand Baru --"] + df_brand['nama_brand'].tolist())
                in_brand_baru = st.text_input("Atau Ketik Brand Baru", placeholder="Isi jika memilih Ketik Brand Baru")
            with col2:
                in_model = st.text_input("Nama Model Smartphone", placeholder="Contoh: Galaxy S24 Ultra")
                in_storage = st.number_input("Storage (GB)", min_value=1, max_value=2048, value=128, step=32)
                in_ram = st.number_input("RAM (GB)", min_value=1, max_value=64, value=8, step=2)
            with col3:
                in_layar = st.number_input("Ukuran Layar (inci)", min_value=3.0, max_value=10.0, value=6.50, step=0.05, format="%.2f")
                in_kamera = st.number_input("Kamera Utama (MP)", min_value=1.0, max_value=300.0, value=50.0, step=1.0, format="%.1f")
                in_baterai = st.number_input("Kapasitas Baterai (mAh)", min_value=500, max_value=15000, value=5000, step=100)

            in_harga_usd = st.number_input("Harga (USD) — otomatis dikonversi Rp (x 15.700)", min_value=1.0, max_value=10000.0, value=299.0, step=10.0, format="%.2f")
            st.info(f"Estimasi Harga Rupiah di Database: **Rp {in_harga_usd * 15700:,.0f}**")

            submit_tambah = st.form_submit_button("Simpan Smartphone Baru")
            if submit_tambah:
                brand_final = in_brand_baru.strip() if in_brand_pilih == "-- Ketik Brand Baru --" else in_brand_pilih
                if not in_kode.strip() or not brand_final or not in_model.strip():
                    st.error("❌ Kode Alternatif, Brand, dan Nama Model wajib diisi!")
                else:
                    try:
                        tambah_smartphone(
                            in_kode, brand_final, in_model,
                            in_storage, in_ram, in_layar,
                            in_kamera, in_baterai, in_harga_usd
                        )
                        st.success(f"✅ Smartphone **{brand_final} {in_model} ({in_kode.upper()})** berhasil ditambahkan!")
                        st.rerun()
                    except Exception as e:
                        st.error(f"❌ Gagal menambah data: {e}")

    # 2. EDIT DATA
    with sub_edit:
        if df_smartphone.empty:
            st.info("Belum ada data smartphone.")
        else:
            opsi_sp_edit = {
                f"{row['kode_alternatif']} - {row['nama_brand']} {row['nama_model']}": row
                for _, row in df_smartphone.iterrows()
            }
            pilih_label_edit = st.selectbox("Pilih Smartphone yang Akan Diedit", list(opsi_sp_edit.keys()))
            row_edit = opsi_sp_edit[pilih_label_edit]

            with st.form("form_edit_sp"):
                ec1, ec2, ec3 = st.columns(3)
                with ec1:
                    ed_kode = st.text_input("Kode Alternatif", value=row_edit['kode_alternatif'])
                    brand_list = df_brand['nama_brand'].tolist()
                    idx_brand = brand_list.index(row_edit['nama_brand']) if row_edit['nama_brand'] in brand_list else 0
                    ed_brand = st.selectbox("Brand", brand_list, index=idx_brand)
                    ed_model = st.text_input("Nama Model", value=row_edit['nama_model'])
                with ec2:
                    ed_storage = st.number_input("Storage (GB)", min_value=1, max_value=2048, value=int(row_edit['storage_gb']), step=1)
                    ed_ram = st.number_input("RAM (GB)", min_value=1, max_value=64, value=int(row_edit['ram_gb']), step=1)
                    ed_layar = st.number_input("Ukuran Layar (inci)", min_value=3.0, max_value=10.0, value=float(row_edit['ukuran_layar_inci']), step=0.01, format="%.2f")
                with ec3:
                    ed_kamera = st.number_input("Kamera Utama (MP)", min_value=1.0, max_value=300.0, value=float(row_edit['kamera_utama_mp']), step=0.1, format="%.1f")
                    ed_baterai = st.number_input("Kapasitas Baterai (mAh)", min_value=500, max_value=15000, value=int(row_edit['kapasitas_baterai_mah']), step=50)
                    ed_harga_usd = st.number_input("Harga (USD)", min_value=1.0, max_value=10000.0, value=float(row_edit['harga_usd']), step=1.0, format="%.2f")

                st.caption(f"Estimasi Harga Rupiah: **Rp {ed_harga_usd * 15700:,.0f}**")
                submit_edit = st.form_submit_button("Simpan Perubahan Data")
                if submit_edit:
                    if not ed_kode.strip() or not ed_model.strip():
                        st.error("❌ Kode Alternatif dan Nama Model tidak boleh kosong!")
                    else:
                        try:
                            ubah_smartphone(
                                row_edit['id_smartphone'], ed_kode, ed_brand, ed_model,
                                ed_storage, ed_ram, ed_layar,
                                ed_kamera, ed_baterai, ed_harga_usd
                            )
                            st.success(f"✅ Data **{ed_brand} {ed_model} ({ed_kode.upper()})** berhasil diperbarui!")
                            st.rerun()
                        except Exception as e:
                            st.error(f"❌ Gagal mengubah data: {e}")

    # 3. HAPUS DATA
    with sub_hapus:
        if df_smartphone.empty:
            st.info("Belum ada data smartphone.")
        else:
            opsi_sp_hapus = {
                f"{row['kode_alternatif']} - {row['nama_brand']} {row['nama_model']} (Rp {float(row['harga_rupiah']):,.0f})": row
                for _, row in df_smartphone.iterrows()
            }
            pilih_label_hapus = st.selectbox("Pilih Smartphone yang Akan Dihapus", list(opsi_sp_hapus.keys()))
            row_hapus = opsi_sp_hapus[pilih_label_hapus]

            st.warning(f"Anda akan menghapus **{row_hapus['kode_alternatif']} - {row_hapus['nama_brand']} {row_hapus['nama_model']}** secara permanen dari database.")
            konfirmasi_hapus = st.checkbox("Saya yakin ingin menghapus data smartphone ini.")

            if st.button("Hapus Smartphone Sekarang", disabled=not konfirmasi_hapus):
                try:
                    hapus_smartphone(row_hapus['id_smartphone'])
                    st.success(f"✅ Data **{row_hapus['kode_alternatif']} - {row_hapus['nama_brand']} {row_hapus['nama_model']}** berhasil dihapus!")
                    st.rerun()
                except Exception as e:
                    st.error(f"❌ Gagal menghapus data: {e}")