-- 01_schema.sql
-- DDL (Data Definition Language) Sistem Manajemen Servis Bengkel Mobil
-- 3 tabel berelasi dengan constraint PRIMARY KEY, FOREIGN KEY, NOT NULL, dan UNIQUE.

PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS pelanggan (
    id    INTEGER PRIMARY KEY AUTOINCREMENT,
    nama  TEXT NOT NULL,
    no_hp TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS teknisi (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    nama         TEXT NOT NULL UNIQUE,
    spesialisasi TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS tiket_servis (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    pelanggan_id  INTEGER NOT NULL,
    teknisi_id    INTEGER,
    plat_nomor    TEXT NOT NULL,
    model_mobil   TEXT NOT NULL,
    problem       TEXT NOT NULL,
    status        TEXT NOT NULL DEFAULT 'Antre',
    biaya         INTEGER NOT NULL DEFAULT 0,
    tanggal_masuk TEXT NOT NULL,
    FOREIGN KEY (pelanggan_id) REFERENCES pelanggan(id),
    FOREIGN KEY (teknisi_id) REFERENCES teknisi(id)
);
