-- 03_queries.sql
-- Minimal 3 query analitik yang menghasilkan informasi bermakna (JOIN, agregasi, GROUP BY).

-- Query 1 (Multi-JOIN):
-- Menampilkan daftar tiket aktif (Antre / Dikerjakan) beserta nama pelanggan dan nama teknisi.
SELECT
    t.id,
    p.nama AS pelanggan,
    t.plat_nomor,
    t.model_mobil,
    t.problem,
    COALESCE(k.nama, 'Belum ditentukan') AS teknisi,
    t.status,
    t.tanggal_masuk
FROM tiket_servis t
JOIN pelanggan p ON p.id = t.pelanggan_id
LEFT JOIN teknisi k ON k.id = t.teknisi_id
WHERE t.status IN ('Antre', 'Dikerjakan')
ORDER BY t.id ASC;

-- Query 2 (LEFT JOIN + Agregasi COUNT/SUM + GROUP BY):
-- Rekap jumlah mobil yang ditangani dan total pendapatan per teknisi.
SELECT
    k.id,
    k.nama AS teknisi,
    k.spesialisasi,
    COUNT(t.id) AS total_tiket,
    COALESCE(SUM(t.biaya), 0) AS total_pendapatan
FROM teknisi k
LEFT JOIN tiket_servis t ON t.teknisi_id = k.id
GROUP BY k.id, k.nama, k.spesialisasi
ORDER BY total_tiket DESC, total_pendapatan DESC;

-- Query 3 (Agregasi COUNT/SUM + GROUP BY):
-- Ringkasan jumlah tiket dan total biaya berdasarkan status pengerjaan servis.
SELECT
    status,
    COUNT(id) AS jumlah_tiket,
    COALESCE(SUM(biaya), 0) AS total_biaya
FROM tiket_servis
GROUP BY status
ORDER BY jumlah_tiket DESC;
