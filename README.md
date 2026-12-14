# Aplikasi Manajemen Servis Bengkel Mobil

## Deskripsi Proyek

Aplikasi Manajemen Servis Bengkel Mobil merupakan aplikasi berbasis Python yang digunakan untuk membantu pengelolaan data operasional bengkel, mulai dari data pelanggan, teknisi, hingga tiket servis kendaraan.

Aplikasi ini menggunakan SQLite sebagai database dan Rich untuk menampilkan antarmuka terminal (TUI) agar informasi lebih mudah dibaca.

## Fitur Aplikasi

### 1. Manajemen Pelanggan
- Menampilkan seluruh data pelanggan.
- Menambahkan pelanggan baru.
- Mencari pelanggan berdasarkan nama atau nomor HP.
- Mengubah data pelanggan.
- Menghapus data pelanggan.

### 2. Manajemen Teknisi
- Menampilkan data teknisi.
- Menambahkan teknisi.
- Mencari teknisi.
- Mengubah data teknisi.
- Menghapus data teknisi.

### 3. Manajemen Tiket Servis
- Menambahkan tiket servis kendaraan.
- Menampilkan data tiket servis.
- Mencari tiket servis.
- Mengubah data tiket servis.
- Menghapus tiket servis.

### 4. Laporan
- Laporan tiket servis aktif.
- Laporan kinerja teknisi.
- Ringkasan status tiket servis.
- Perhitungan total biaya dan pendapatan.

## Tangkapan Layar Aplikasi

> *Letakkan file gambar tangkapan layar ke dalam folder `screenshots/` lalu sesuaikan nama filenya di bawah ini.*

1. **Menu Utama Aplikasi**
   ![Menu Utama](screenshots/menu_utama.png)

2. **Operasi CRUD (Tiket Servis / Pelanggan / Teknisi)**
   ![CRUD Data](screenshots/crud_tiket.png)

3. **Laporan Operasional (JOIN & Agregasi)**
   ![Laporan Operasional](screenshots/laporan.png)

## Teknologi yang Digunakan

- **Python** — bahasa pemrograman utama.
- **SQLite** — sistem manajemen database.
- **Rich** — library untuk mempercantik tampilan terminal.
- **Git dan GitHub** — pengelolaan versi dan kolaborasi proyek.

## Struktur Folder

```text
manajemen-servis/
│
├── database/
│   └── bengkel.db
│
├── sql/
│   ├── 01_schema.sql
│   ├── 02_seed.sql
│   └── 03_queries.sql
│
├── db.py
├── main.py
├── pelanggan_ui.py
├── teknisi_ui.py
├── laporan.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Instalasi dan Persiapan

1. Pastikan Python sudah terinstal.
2. Buka folder proyek melalui VS Code.
3. Buat virtual environment:

```bash
python -m venv .venv
```

4. Aktifkan virtual environment pada Windows:

```bash
.venv\Scripts\activate
```

5. Instal library yang dibutuhkan:

```bash
pip install -r requirements.txt
```

## Cara Menjalankan Aplikasi

Jalankan file utama aplikasi menggunakan perintah:

```bash
python main.py
```

## Database

Aplikasi menggunakan SQLite dengan nama database `bengkel.db`.

Database menyimpan beberapa jenis data, yaitu:
- Pelanggan.
- Teknisi.
- Tiket servis.

Struktur tabel dan data awal disimpan dalam folder `sql`.

## Pembagian Tugas Anggota

| Peran | Nama | NIM | Branch | Tanggung Jawab |
| :--- | :--- | :--- | :--- | :--- |
| Anggota A (Ketua) | .................. | .................. | `fitur/sql-dan-teknisi` | Setup repo GitHub, `sql/01_schema.sql`, `sql/02_seed.sql`, `sql/03_queries.sql`, `teknisi_ui.py`, review & merge PR |
| Anggota B | .................. | .................. | `fitur/database` | Lapisan data SQLite (`db.py`): koneksi, `PRAGMA foreign_keys`, CRUD 3 tabel, query laporan |
| Anggota C | .................. | .................. | `fitur/ui-ticket` | Menu utama & CRUD TUI tiket servis (`main.py`) |
| Anggota D | .................. | .................. | `fitur/pelanggan-laporan` | CRUD TUI pelanggan (`pelanggan_ui.py`), laporan (`laporan.py`), dan dokumentasi (`README.md`) |

## Tujuan Proyek

Proyek ini dibuat sebagai penerapan materi Dasar-Dasar Pemrograman, khususnya penggunaan Python, fungsi, pengelolaan database SQLite, operasi CRUD, dan pengembangan antarmuka terminal.

---

**Proyek Kelompok: Aplikasi Manajemen Servis Bengkel Mobil**
