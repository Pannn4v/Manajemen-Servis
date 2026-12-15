import sqlite3

from rich import box
from rich.console import Console
from rich.markup import escape
from rich.panel import Panel
from rich.prompt import Confirm, Prompt
from rich.table import Table
from rich.text import Text

import db
import laporan
import pelanggan_ui
import teknisi_ui

STATUS_VALID = ["Antre", "Dikerjakan", "Selesai", "Diambil"]
STATUS_WARNA = {
    "Antre": "bold yellow",
    "Dikerjakan": "bold cyan",
    "Proses": "bold cyan",
    "Selesai": "bold green",
    "Diambil": "dim white",
}


def format_rp(biaya):
    if not biaya:
        return "-"
    return f"Rp {int(biaya):,}".replace(",", ".")


def minta_teks(console, label, default=None):
    default_str = str(default) if default is not None else None
    while True:
        hasil = Prompt.ask(label, default=default_str)
        teks = (hasil or "").strip()
        if teks:
            return teks
        console.print("[red]Input tidak boleh kosong.[/]")


def minta_angka(console, label, default=0):
    while True:
        hasil = Prompt.ask(label, default=str(default))
        mentah = (hasil or "").strip()
        if mentah.isdigit() and int(mentah) >= 0:
            return int(mentah)
        console.print("[red]Masukkan angka bulat >= 0.[/]")


def tampilkan_tiket(console, rows, judul="Daftar Tiket Servis"):
    if not rows:
        console.print(Panel("[yellow]Tidak ada data tiket servis.[/]", border_style="yellow", box=box.ROUNDED))
        return

    tabel = Table(
        title=judul,
        caption=f"Total baris ditampilkan: {len(rows)}",
        header_style="bold bright_cyan",
        box=box.ROUNDED,
        show_lines=True,
    )
    tabel.add_column("ID", justify="right", style="bold")
    tabel.add_column("Pelanggan")
    tabel.add_column("Plat")
    tabel.add_column("Mobil")
    tabel.add_column("Problem")
    tabel.add_column("Teknisi")
    tabel.add_column("Status")
    tabel.add_column("Biaya", justify="right")
    tabel.add_column("Masuk")

    for r in rows:
        status = str(r["status"])
        warna = STATUS_WARNA.get(status, "white")
        tabel.add_row(
            str(r["id"]),
            escape(str(r["pelanggan"])),
            escape(str(r["plat_nomor"])),
            escape(str(r["model_mobil"])),
            escape(str(r["problem"])),
            escape(str(r["teknisi"])),
            Text(status, style=warna),
            format_rp(r["biaya"]),
            escape(str(r["tanggal_masuk"])),
        )

    console.print(tabel)


def cari_tiket_ui(console, db):
    kata = minta_teks(console, "[cyan]Cari[/] (nama / plat / mobil / status)")
    hasil = db.search_tickets(kata)
    tampilkan_tiket(console, hasil, judul=f"Hasil Pencarian: {escape(kata)}")


def pilih_pelanggan_ui(console, db):
    while True:
        daftar = db.get_all_pelanggan()
        if daftar:
            tabel = Table(title="Daftar Pelanggan", header_style="bold cyan", box=box.ROUNDED)
            tabel.add_column("ID", justify="right")
            tabel.add_column("Nama")
            tabel.add_column("No. HP")
            for p in daftar:
                tabel.add_row(str(p["id"]), escape(str(p["nama"])), escape(str(p["no_hp"])))
            console.print(tabel)
        else:
            console.print("[yellow]Belum ada data pelanggan.[/]")

        pilihan_valid = ["0"] + [str(p["id"]) for p in daftar]
        pilih = Prompt.ask("Pilih ID pelanggan [dim](0 = pelanggan baru)[/]", choices=pilihan_valid, show_choices=False)
        if pilih != "0":
            return int(pilih)

        console.print(Panel("Registrasi Pelanggan Baru", border_style="green", box=box.ROUNDED))
        nama = minta_teks(console, "Nama pelanggan baru")
        no_hp = minta_teks(console, "No. HP pelanggan baru")
        if not pelanggan_ui.validasi_no_hp(no_hp):
            console.print("[red]No. HP harus 8-15 digit angka.[/]")
            continue

        try:
            id_baru = db.create_pelanggan(nama, no_hp)
            console.print(f"[green]Pelanggan baru tersimpan dengan ID {id_baru}.[/]")
            return id_baru
        except sqlite3.IntegrityError:
            console.print("[red]No. HP sudah terdaftar.[/]")


def pilih_teknisi_ui(db, default=None):
    daftar = db.get_all_teknisi()
    pilihan_valid = ["0"] + [str(t["id"]) for t in daftar]
    default_str = str(default) if default is not None else "0"
    pilih = Prompt.ask("ID teknisi [dim](0 = belum ditentukan)[/]", choices=pilihan_valid, default=default_str, show_choices=False)
    if pilih == "0":
        return None
    return int(pilih)


def tambah_tiket_ui(console, db):
    pelanggan_id = pilih_pelanggan_ui(console, db)
    pelanggan = db.get_pelanggan_by_id(pelanggan_id)
    if pelanggan:
        console.print(
            Panel(
                f"Pelanggan: [bold]{escape(str(pelanggan['nama']))}[/] ({escape(str(pelanggan['no_hp']))})",
                title="Input Tiket Servis",
                border_style="cyan",
                box=box.ROUNDED,
            )
        )

    plat = minta_teks(console, "Plat nomor").upper()
    mobil = minta_teks(console, "Model mobil")
    problem = minta_teks(console, "Problem")
    teknisi_id = pilih_teknisi_ui(db)
    biaya = minta_angka(console, "Biaya (Rp)", default=0)

    tiket_id = db.create_ticket(
        pelanggan_id=pelanggan_id,
        teknisi_id=teknisi_id,
        plat_nomor=plat,
        model_mobil=mobil,
        problem=problem,
        biaya=biaya,
    )
    console.print(f"[green]Tiket servis berhasil dibuat dengan ID {tiket_id}.[/]")


def ambil_tiket_by_id(console, db):
    tampilkan_tiket(console, db.get_all_tickets())
    raw_id = minta_teks(console, "Masukkan ID tiket [dim](atau 'batal')[/]")
    if raw_id.lower() == "batal":
        return None
    if not raw_id.isdigit():
        console.print("[red]ID tiket harus berupa angka.[/]")
        return None

    tiket = db.get_ticket_by_id(int(raw_id))
    if not tiket:
        console.print("[yellow]Tiket tidak ditemukan.[/]")
        return None
    return tiket


def ubah_tiket_ui(console, db):
    tiket = ambil_tiket_by_id(console, db)
    if not tiket:
        return

    tiket_id = int(tiket["id"])
    plat = minta_teks(console, "Plat nomor", default=tiket["plat_nomor"]).upper()
    mobil = minta_teks(console, "Model mobil", default=tiket["model_mobil"])
    problem = minta_teks(console, "Problem", default=tiket["problem"])
    status_default = tiket["status"] if tiket["status"] in STATUS_VALID else "Antre"
    status = Prompt.ask("Status", choices=STATUS_VALID, default=status_default)
    teknisi_id = pilih_teknisi_ui(db, default=tiket["teknisi_id"])
    biaya = minta_angka(console, "Biaya (Rp)", default=tiket["biaya"] or 0)

    db.update_ticket(tiket_id, teknisi_id, plat, mobil, problem, status, biaya)
    console.print(f"[green]Tiket #{tiket_id} berhasil diperbarui.[/]")


def hapus_tiket_ui(console, db):
    tiket = ambil_tiket_by_id(console, db)
    if not tiket:
        return

    tiket_id = int(tiket["id"])
    console.print(
        Panel(
            f"Tiket [bold]#{tiket_id}[/] — [bold]{escape(str(tiket['plat_nomor']))}[/] "
            f"({escape(str(tiket['model_mobil']))}) | Status: {escape(str(tiket['status']))}",
            title="Konfirmasi Hapus",
            border_style="red",
            box=box.ROUNDED,
        )
    )
    if Confirm.ask("Yakin ingin menghapus tiket ini?", default=False):
        db.delete_ticket(tiket_id)
        console.print(f"[green]Tiket #{tiket_id} berhasil dihapus.[/]")
    else:
        console.print("[yellow]Penghapusan dibatalkan.[/]")


def ubah_spesialisasi_teknisi_ui(console, db):
    daftar = db.get_all_teknisi()
    if not daftar:
        console.print("[yellow]Belum ada data teknisi.[/]")
        return

    tabel = Table(title="Spesialisasi Teknisi", header_style="bold cyan", box=box.ROUNDED)
    tabel.add_column("ID", justify="right")
    tabel.add_column("Nama")
    tabel.add_column("Spesialisasi")
    for t in daftar:
        tabel.add_row(str(t["id"]), escape(str(t["nama"])), escape(str(t["spesialisasi"])))
    console.print(tabel)

    pilihan_id = [str(t["id"]) for t in daftar]
    dipilih = Prompt.ask("Pilih ID teknisi", choices=pilihan_id, show_choices=False)
    tek = next(t for t in daftar if str(t["id"]) == dipilih)

    opsi_spes = teknisi_ui.SPESIALISASI_VALID
    for idx, sp in enumerate(opsi_spes, start=1):
        console.print(f"  [bold cyan]{idx}.[/] {sp}")
    no_spes = Prompt.ask("Pilih nomor spesialisasi", choices=[str(i) for i in range(1, len(opsi_spes) + 1)])
    spes_baru = opsi_spes[int(no_spes) - 1]

    db.update_teknisi(int(tek["id"]), tek["nama"], spes_baru)
    console.print(f"[green]Spesialisasi {tek['nama']} diubah menjadi {spes_baru}.[/]")


def tampilkan_menu(console, db):
    tiket = db.get_all_tickets()
    total_biaya = sum(int(t["biaya"] or 0) for t in tiket)
    teks_biaya = format_rp(total_biaya) if total_biaya else "Rp 0"
    info = f"[dim]Tiket:[/] [bold cyan]{len(tiket)}[/]  |  [dim]Biaya:[/] [bold green]{teks_biaya}[/]\n[dim]{'─' * 42}[/]"
    isi = (
        f"{info}\n"
        "[bold cyan][1][/] Lihat semua tiket servis\n"
        "[bold cyan][2][/] Cari tiket servis\n"
        "[bold cyan][3][/] Tambah tiket servis baru\n"
        "[bold cyan][4][/] Ubah tiket (status / teknisi / biaya)\n"
        "[bold cyan][5][/] Hapus tiket servis\n"
        "[bold yellow][6][/] Kelola pelanggan\n"
        "[bold yellow][7][/] Kelola teknisi\n"
        "[bold yellow][8][/] Ubah spesialisasi teknisi\n"
        "[bold yellow][9][/] Laporan operasional\n"
        "[bold red][0][/] Keluar"
    )
    console.print(Panel.fit(isi, title="[bold]Sistem Manajemen Servis Mobil[/]", border_style="bright_cyan", box=box.DOUBLE))


def main():
    console = Console()
    db.init_db()
    while True:
        tampilkan_menu(console, db)
        pilih = Prompt.ask("Pilih menu", choices=["1", "2", "3", "4", "5", "6", "7", "8", "9", "0"])
        if pilih == "0":
            console.print("[green]Program selesai.[/]")
            break
        elif pilih == "1":
            tampilkan_tiket(console, db.get_all_tickets())
        elif pilih == "2":
            cari_tiket_ui(console, db)
        elif pilih == "3":
            tambah_tiket_ui(console, db)
        elif pilih == "4":
            ubah_tiket_ui(console, db)
        elif pilih == "5":
            hapus_tiket_ui(console, db)
        elif pilih == "6":
            pelanggan_ui.menu_pelanggan(console, db)
        elif pilih == "7":
            teknisi_ui.menu_teknisi(console, db)
        elif pilih == "8":
            ubah_spesialisasi_teknisi_ui(console, db)
        elif pilih == "9":
            laporan.menu_laporan(console, db)


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        Console().print("\n[yellow]Program dihentikan oleh pengguna.[/]")