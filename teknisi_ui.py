import sqlite3

from rich.markup import escape
from rich.panel import Panel
from rich.prompt import Confirm, IntPrompt, Prompt
from rich.table import Table

SPESIALISASI_VALID = [
    "Mesin",
    "Kelistrikan",
    "Kaki-Kaki & Rem",
    "AC Mobil",
    "Transmisi",
]


def tampilkan_teknisi(console, rows):
    if not rows:
        console.print("[yellow]Belum ada data teknisi.[/]")
        return

    table = Table(title="Daftar Teknisi Bengkel Mobil", header_style="bold cyan")
    table.add_column("ID", justify="right")
    table.add_column("Nama Teknisi")
    table.add_column("Spesialisasi")

    for r in rows:
        table.add_row(
            str(r["id"]),
            escape(r["nama"]),
            escape(r["spesialisasi"]),
        )
    console.print(table)


def tambah_teknisi_ui(console, db):
    nama = Prompt.ask("Nama teknisi").strip()
    if not nama:
        console.print("[red]Nama teknisi tidak boleh kosong.[/]")
        return

    console.print("[bold]Pilihan spesialisasi:[/]")
    for idx, sp in enumerate(SPESIALISASI_VALID, start=1):
        console.print(f"  {idx}. {sp}")

    pilihan = IntPrompt.ask(
        "Pilih nomor spesialisasi",
        choices=[str(i) for i in range(1, len(SPESIALISASI_VALID) + 1)],
    )
    spesialisasi = SPESIALISASI_VALID[pilihan - 1]

    try:
        teknisi_id = db.tambah_teknisi(nama, spesialisasi)
        console.print(f"[green]Teknisi tersimpan dengan ID {teknisi_id}.[/]")
    except sqlite3.IntegrityError:
        console.print("[red]Gagal: nama teknisi sudah terdaftar.[/]")


def ubah_teknisi_ui(console, db):
    teknisi_id = IntPrompt.ask("ID teknisi yang akan diubah")
    teknisi = db.cari_teknisi_by_id(teknisi_id)
    if teknisi is None:
        console.print("[red]Teknisi tidak ditemukan.[/]")
        return

    nama = Prompt.ask("Nama teknisi", default=teknisi["nama"]).strip()
    if not nama:
        console.print("[red]Nama teknisi tidak boleh kosong.[/]")
        return

    console.print("[bold]Pilihan spesialisasi baru:[/]")
    for idx, sp in enumerate(SPESIALISASI_VALID, start=1):
        console.print(f"  {idx}. {sp}")

    default_idx = (
        SPESIALISASI_VALID.index(teknisi["spesialisasi"]) + 1
        if teknisi["spesialisasi"] in SPESIALISASI_VALID
        else 1
    )
    pilihan = IntPrompt.ask(
        "Pilih nomor spesialisasi",
        choices=[str(i) for i in range(1, len(SPESIALISASI_VALID) + 1)],
        default=default_idx,
    )
    spesialisasi = SPESIALISASI_VALID[pilihan - 1]

    try:
        db.ubah_teknisi(teknisi_id, nama, spesialisasi)
        console.print("[green]Data teknisi berhasil diperbarui.[/]")
    except sqlite3.IntegrityError:
        console.print("[red]Gagal: nama teknisi sudah digunakan teknisi lain.[/]")


def hapus_teknisi_ui(console, db):
    teknisi_id = IntPrompt.ask("ID teknisi yang akan dihapus")
    teknisi = db.cari_teknisi_by_id(teknisi_id)
    if teknisi is None:
        console.print("[red]Teknisi tidak ditemukan.[/]")
        return

    if not Confirm.ask(f"Hapus teknisi [bold]{escape(teknisi['nama'])}[/]?"):
        console.print("[yellow]Penghapusan dibatalkan.[/]")
        return

    try:
        db.hapus_teknisi(teknisi_id)
        console.print("[green]Teknisi berhasil dihapus.[/]")
    except sqlite3.IntegrityError:
        console.print(
            "[red]Tidak dapat menghapus: teknisi masih tercatat pada tiket servis aktif/riwayat.[/]"
        )


def menu_teknisi(console, db):
    while True:
        console.print(
            Panel.fit(
                "[1] Lihat semua teknisi\n"
                "[2] Tambah teknisi\n"
                "[3] Ubah data teknisi\n"
                "[4] Hapus teknisi\n"
                "[0] Kembali ke menu utama",
                title="[bold]Kelola Teknisi[/]",
                border_style="cyan",
            )
        )
        pilihan = Prompt.ask("Pilih submenu teknisi", choices=["1", "2", "3", "4", "0"])

        if pilihan == "1":
            tampilkan_teknisi(console, db.daftar_teknisi())
        elif pilihan == "2":
            tambah_teknisi_ui(console, db)
        elif pilihan == "3":
            ubah_teknisi_ui(console, db)
        elif pilihan == "4":
            hapus_teknisi_ui(console, db)
        else:
            break
