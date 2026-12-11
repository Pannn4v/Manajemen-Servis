import sqlite3
from datetime import datetime
from pathlib import Path


DB_PATH = Path("database/bengkel.db")
SCHEMA_PATH = Path("sql/01_schema.sql")
SEED_PATH = Path("sql/02_seed.sql")


def get_connection() -> sqlite3.Connection:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def init_db() -> None:
    with get_connection() as conn:
        if SCHEMA_PATH.exists():
            conn.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))

        # Cek apakah tabel pelanggan masih kosong agar seed tidak terduplikasi
        check = conn.execute("SELECT COUNT(*) AS total FROM pelanggan").fetchone()
        if check["total"] == 0 and SEED_PATH.exists():
            conn.executescript(SEED_PATH.read_text(encoding="utf-8"))
        conn.commit()


# CRUD Pelanggan

def create_pelanggan(nama: str, no_hp: str) -> int:
    with get_connection() as conn:
        cursor = conn.execute(
            "INSERT INTO pelanggan (nama, no_hp) VALUES (?, ?)",
            (nama.strip(), no_hp.strip()),
        )
        conn.commit()
        return cursor.lastrowid


def get_all_pelanggan() -> list[dict]:
    query = "SELECT id, nama, no_hp FROM pelanggan ORDER BY id ASC"
    with get_connection() as conn:
        return [dict(row) for row in conn.execute(query).fetchall()]


def get_pelanggan_by_id(pelanggan_id: int) -> dict | None:
    query = "SELECT id, nama, no_hp FROM pelanggan WHERE id = ?"
    with get_connection() as conn:
        row = conn.execute(query, (pelanggan_id,)).fetchone()
        return dict(row) if row else None


def search_pelanggan(keyword: str) -> list[dict]:
    query = "SELECT id, nama, no_hp FROM pelanggan WHERE nama LIKE ? OR no_hp LIKE ? ORDER BY id ASC"
    param = f"%{keyword.strip()}%"
    with get_connection() as conn:
        return [dict(row) for row in conn.execute(query, (param, param)).fetchall()]


def update_pelanggan(pelanggan_id: int, nama: str, no_hp: str) -> bool:
    query = "UPDATE pelanggan SET nama = ?, no_hp = ? WHERE id = ?"
    with get_connection() as conn:
        cursor = conn.execute(query, (nama.strip(), no_hp.strip(), pelanggan_id))
        conn.commit()
        return cursor.rowcount > 0


def delete_pelanggan(pelanggan_id: int) -> bool:
    query = "DELETE FROM pelanggan WHERE id = ?"
    with get_connection() as conn:
        cursor = conn.execute(query, (pelanggan_id,))
        conn.commit()
        return cursor.rowcount > 0


# CRUD Teknisi

def create_teknisi(nama: str, spesialisasi: str) -> int:
    with get_connection() as conn:
        cursor = conn.execute(
            "INSERT INTO teknisi (nama, spesialisasi) VALUES (?, ?)",
            (nama.strip(), spesialisasi.strip()),
        )
        conn.commit()
        return cursor.lastrowid


def get_all_teknisi() -> list[dict]:
    query = "SELECT id, nama, spesialisasi FROM teknisi ORDER BY id ASC"
    with get_connection() as conn:
        return [dict(row) for row in conn.execute(query).fetchall()]


def get_teknisi_by_id(teknisi_id: int) -> dict | None:
    query = "SELECT id, nama, spesialisasi FROM teknisi WHERE id = ?"
    with get_connection() as conn:
        row = conn.execute(query, (teknisi_id,)).fetchone()
        return dict(row) if row else None


def search_teknisi(keyword: str) -> list[dict]:
    query = "SELECT id, nama, spesialisasi FROM teknisi WHERE nama LIKE ? OR spesialisasi LIKE ? ORDER BY id ASC"
    param = f"%{keyword.strip()}%"
    with get_connection() as conn:
        return [dict(row) for row in conn.execute(query, (param, param)).fetchall()]


def update_teknisi(teknisi_id: int, nama: str, spesialisasi: str) -> bool:
    query = "UPDATE teknisi SET nama = ?, spesialisasi = ? WHERE id = ?"
    with get_connection() as conn:
        cursor = conn.execute(query, (nama.strip(), spesialisasi.strip(), teknisi_id))
        conn.commit()
        return cursor.rowcount > 0


def delete_teknisi(teknisi_id: int) -> bool:
    query = "DELETE FROM teknisi WHERE id = ?"
    with get_connection() as conn:
        cursor = conn.execute(query, (teknisi_id,))
        conn.commit()
        return cursor.rowcount > 0


# CRUD Ticket (tiket_servis)

def create_ticket(
    pelanggan_id: int,
    teknisi_id: int | None,
    plat_nomor: str,
    model_mobil: str,
    problem: str,
    status: str = "Antre",
    biaya: int = 0,
    tanggal_masuk: str | None = None,
) -> int:
    if not tanggal_masuk:
        tanggal_masuk = datetime.now().strftime("%Y-%m-%d %H:%M")

    query = """
        INSERT INTO tiket_servis (
            pelanggan_id, teknisi_id, plat_nomor, model_mobil, problem, status, biaya, tanggal_masuk
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """
    with get_connection() as conn:
        cursor = conn.execute(
            query,
            (
                pelanggan_id,
                teknisi_id,
                plat_nomor.strip().upper(),
                model_mobil.strip(),
                problem.strip(),
                status.strip(),
                int(biaya),
                tanggal_masuk,
            ),
        )
        conn.commit()
        return cursor.lastrowid


def get_all_tickets() -> list[dict]:
    query = """
        SELECT
            t.id,
            t.pelanggan_id,
            p.nama AS pelanggan,
            t.teknisi_id,
            COALESCE(k.nama, 'Belum ditentukan') AS teknisi,
            t.plat_nomor,
            t.model_mobil,
            t.problem,
            t.status,
            t.biaya,
            t.tanggal_masuk
        FROM tiket_servis t
        JOIN pelanggan p ON p.id = t.pelanggan_id
        LEFT JOIN teknisi k ON k.id = t.teknisi_id
        ORDER BY t.id ASC
    """
    with get_connection() as conn:
        return [dict(row) for row in conn.execute(query).fetchall()]


def get_ticket_by_id(ticket_id: int) -> dict | None:
    query = """
        SELECT
            t.id,
            t.pelanggan_id,
            p.nama AS pelanggan,
            t.teknisi_id,
            COALESCE(k.nama, 'Belum ditentukan') AS teknisi,
            t.plat_nomor,
            t.model_mobil,
            t.problem,
            t.status,
            t.biaya,
            t.tanggal_masuk
        FROM tiket_servis t
        JOIN pelanggan p ON p.id = t.pelanggan_id
        LEFT JOIN teknisi k ON k.id = t.teknisi_id
        WHERE t.id = ?
    """
    with get_connection() as conn:
        row = conn.execute(query, (ticket_id,)).fetchone()
        return dict(row) if row else None


def search_tickets(keyword: str) -> list[dict]:
    query = """
        SELECT
            t.id,
            p.nama AS pelanggan,
            COALESCE(k.nama, 'Belum ditentukan') AS teknisi,
            t.plat_nomor,
            t.model_mobil,
            t.problem,
            t.status,
            t.biaya,
            t.tanggal_masuk
        FROM tiket_servis t
        JOIN pelanggan p ON p.id = t.pelanggan_id
        LEFT JOIN teknisi k ON k.id = t.teknisi_id
        WHERE t.plat_nomor LIKE ?
           OR t.model_mobil LIKE ?
           OR p.nama LIKE ?
           OR t.status LIKE ?
        ORDER BY t.id ASC
    """
    param = f"%{keyword.strip()}%"
    with get_connection() as conn:
        return [dict(row) for row in conn.execute(query, (param, param, param, param)).fetchall()]


def update_ticket(
    ticket_id: int,
    teknisi_id: int | None,
    plat_nomor: str,
    model_mobil: str,
    problem: str,
    status: str,
    biaya: int,
) -> bool:
    query = """
        UPDATE tiket_servis
        SET teknisi_id = ?,
            plat_nomor = ?,
            model_mobil = ?,
            problem = ?,
            status = ?,
            biaya = ?
        WHERE id = ?
    """
    with get_connection() as conn:
        cursor = conn.execute(
            query,
            (
                teknisi_id,
                plat_nomor.strip().upper(),
                model_mobil.strip(),
                problem.strip(),
                status.strip(),
                int(biaya),
                ticket_id,
            ),
        )
        conn.commit()
        return cursor.rowcount > 0


def delete_ticket(ticket_id: int) -> bool:
    query = "DELETE FROM tiket_servis WHERE id = ?"
    with get_connection() as conn:
        cursor = conn.execute(query, (ticket_id,))
        conn.commit()
        return cursor.rowcount > 0


# 3 Fungsi Laporan (Parameterized Query — Sesuai 03_queries.sql)

def report_active_tickets(status_list: tuple[str, ...] = ("Antre", "Dikerjakan")) -> list[dict]:
    placeholders = ", ".join("?" for _ in status_list)
    query = f"""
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
        WHERE t.status IN ({placeholders})
        ORDER BY t.id ASC
    """
    with get_connection() as conn:
        return [dict(row) for row in conn.execute(query, status_list).fetchall()]


def report_teknisi_performance(spesialisasi: str | None = None) -> list[dict]:
    if spesialisasi and spesialisasi.strip():
        query = """
            SELECT
                k.id,
                k.nama AS teknisi,
                k.spesialisasi,
                COUNT(t.id) AS total_tiket,
                COALESCE(SUM(t.biaya), 0) AS total_pendapatan
            FROM teknisi k
            LEFT JOIN tiket_servis t ON t.teknisi_id = k.id
            WHERE k.spesialisasi LIKE ?
            GROUP BY k.id, k.nama, k.spesialisasi
            ORDER BY total_tiket DESC, total_pendapatan DESC
        """
        params = (f"%{spesialisasi.strip()}%",)
    else:
        query = """
            SELECT
                k.id,
                k.nama AS teknisi,
                k.spesialisasi,
                COUNT(t.id) AS total_tiket,
                COALESCE(SUM(t.biaya), 0) AS total_pendapatan
            FROM teknisi k
            LEFT JOIN tiket_servis t ON t.teknisi_id = k.id
            GROUP BY k.id, k.nama, k.spesialisasi
            ORDER BY total_tiket DESC, total_pendapatan DESC
        """
        params = ()

    with get_connection() as conn:
        return [dict(row) for row in conn.execute(query, params).fetchall()]


def report_status_summary(min_biaya: int = 0) -> list[dict]:
    query = """
        SELECT
            status,
            COUNT(id) AS jumlah_tiket,
            COALESCE(SUM(biaya), 0) AS total_biaya
        FROM tiket_servis
        WHERE biaya >= ?
        GROUP BY status
        ORDER BY jumlah_tiket DESC
    """
    with get_connection() as conn:
        return [dict(row) for row in conn.execute(query, (int(min_biaya),)).fetchall()]

daftar_teknisi = get_all_teknisi
cari_teknisi_by_id = get_teknisi_by_id
tambah_teknisi = create_teknisi
ubah_teknisi = update_teknisi
hapus_teknisi = delete_teknisi