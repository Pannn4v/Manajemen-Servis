-- 02_seed.sql
-- DML (Data Manipulation Language) - Minimal 10 baris data sampel per tabel utama.

PRAGMA foreign_keys = ON;

-- 10 data sampel pelanggan (pemilik mobil)
INSERT OR IGNORE INTO pelanggan (nama, no_hp) VALUES
    ('I Made Surya',       '081234560001'),
    ('Ni Luh Putu Ayu',    '081234560002'),
    ('I Ketut Darmawan',   '081234560003'),
    ('Ni Komang Triani',   '081234560004'),
    ('I Gede Pratama',     '081234560005'),
    ('Anak Agung Raka',    '081234560006'),
    ('Dewi Kartika',       '081234560007'),
    ('Budi Hartono',       '081234560008'),
    ('Rina Kusuma',        '081234560009'),
    ('Hendra Wijaya',      '081234560010');

-- 10 data sampel teknisi (mekanik bengkel mobil)
INSERT OR IGNORE INTO teknisi (nama, spesialisasi) VALUES
    ('Wayan Gede Putra',   'Mesin'),
    ('Kadek Adi Saputra',  'Kelistrikan'),
    ('Komang Yogi',        'Kaki-Kaki & Rem'),
    ('Nyoman Arta',        'AC Mobil'),
    ('Agus Setiawan',      'Transmisi'),
    ('Putu Mahendra',      'Mesin'),
    ('Dewa Bagus',         'Kelistrikan'),
    ('Made Wirawan',       'Kaki-Kaki & Rem'),
    ('Rudi Prasetyo',      'AC Mobil'),
    ('Slamet Riyadi',      'Transmisi');

-- 10 data sampel tiket_servis (lintas status: Antre, Dikerjakan, Selesai, Diambil)
INSERT INTO tiket_servis (
    pelanggan_id, teknisi_id, plat_nomor, model_mobil, problem, status, biaya, tanggal_masuk
) VALUES
    (1, 1,    'DK 1423 AB', 'Toyota Avanza 2021',    'Oli mesin bocor dan suara kasar',       'Selesai',    650000, '2026-12-01 08:30'),
    (2, 4,    'DK 1890 CD', 'Honda Brio 2022',       'AC mobil tidak dingin saat macet',      'Diambil',    450000, '2026-12-01 09:15'),
    (3, 3,    'DK 1102 EF', 'Mitsubishi Xpander',    'Rem depan berbunyi saat diinjak',       'Dikerjakan', 520000, '2026-12-02 10:00'),
    (4, 2,    'DK 1754 GH', 'Suzuki Ertiga 2020',    'Aki cepat tekor dan lampu redup',       'Selesai',    380000, '2026-12-02 11:20'),
    (5, 5,    'DK 1920 IJ', 'Toyota Innova Reborn',  'Perpindahan gigi matic terasa tersendat','Dikerjakan', 1250000,'2026-12-02 13:45'),
    (6, NULL, 'DK 1344 KL', 'Daihatsu Terios 2021',  'Getaran kuat pada setir di kecepatan 80','Antre',      0,      '2026-12-03 08:10'),
    (7, 6,    'DK 1588 MN', 'Honda HR-V 2023',       'Servis berkala 20.000 km dan ganti oli','Diambil',    850000, '2026-12-03 09:40'),
    (8, 8,    'DK 1621 OP', 'Mazda CX-5 2020',       'Shockbreaker belakang bunyi saat lubang','Dikerjakan', 980000, '2026-12-03 14:00'),
    (9, NULL, 'DK 1299 QR', 'Hyundai Stargazer',     'Sensor parkir belakang tidak berbunyi', 'Antre',      0,      '2026-12-04 08:05'),
    (10, 1,   'DK 1776 ST', 'Toyota Fortuner 2022',  'Mesin overheat saat jalan menanjak',    'Dikerjakan', 1450000,'2026-12-04 08:45');
