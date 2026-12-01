# Sistem Pendukung Keputusan Pemilihan Smartphone (Metode SMART)

Aplikasi web berbasis **Python (Streamlit)** dan **MySQL** untuk mengimplementasikan Sistem Pendukung Keputusan (SPK) pemilihan smartphone menggunakan metode **SMART (Simple Multi-Attribute Rating Technique)**.

## Struktur Folder
- `db_spk_smartphone_smart.sql` : Skrip SQL lengkap untuk membuat database beserta 407 data smartphone.
- `db_config.py` : Konfigurasi koneksi database MySQL (`mysql-connector-python`).
- `smart_engine.py` : Modul perhitungan metode SMART (konversi rating, *utility*, skor terbobot, dan sinkronisasi database).
- `app.py` : Antarmuka utama web interaktif menggunakan Streamlit.
- `requirements.txt` : Daftar pustaka Python yang dibutuhkan.

## Cara Menjalankan Proyek

1. **Siapkan Database MySQL:**
   - Nyalakan **Apache** dan **MySQL** di XAMPP atau Laragon.
   - Buka `http://localhost/phpmyadmin`.
   - Klik menu **Import**, pilih file `db_spk_smartphone_smart.sql`, lalu klik **Go**.
   - Sesuaikan pengaturan `user` dan `password` di file `db_config.py` jika MySQL kamu menggunakan password.

2. **Install Library Python:**
   Buka terminal/CMD di dalam folder proyek ini, lalu jalankan:
   ```bash
   pip install -r requirements.txt
   ```

3. **Jalankan Aplikasi Streamlit:**
   ```bash
   streamlit run app.py
   ```
   Aplikasi akan otomatis terbuka di browser pada alamat `http://localhost:8501`.
