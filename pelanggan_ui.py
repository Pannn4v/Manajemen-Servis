import sqlite3

from rich.markup import escape
from rich.panel import Panel
from rich.prompt import Confirm, Prompt
from rich.table import Table


def validasi_no_hp(no_hp):
    nomor = no_hp.replace("+", "").replace("-", "").replace(" ", "")
    return nomor.isdigit() and 8 <= len(nomor) <= 15


def tampilkan_pelanggan(console, rows):
    if not rows:
        console.print("[yellow]Belum ada data pelanggan.[/]")
        return

    table = Table(
        title="Daftar Pelanggan Bengkel Mobil",
        header_style="bold cyan",
    )

    table.add_column("ID", justify="right")
    table.add_column("Nama Pelanggan")
    table.add_column("No. HP")

    for r in rows:
        table.add_row(
            str(r["id"]),
            escape(str(r["nama"])),
            escape(str(r["no_hp"])),
        )

    console.print(table)


def tambah_pelanggan_ui(console, db):
    nama = Prompt.ask("Nama pelanggan").strip()
    if not nama:
        console.print("[red]Nama pelanggan tidak boleh kosong.[/]")
        return

    no_hp = Prompt.ask("Nomor HP").strip()
    if not no_hp:
        console.print("[red]Nomor HP tidak boleh kosong.[/]")
        return

    if not validasi_no_hp(no_hp):
        console.print("[red]Nomor HP tidak valid (wajib 8-15 digit angka).[/]")
        return

    try:
        pelanggan_id = db.create_pelanggan(nama, no_hp)
        console.print(
            f"[green]Pelanggan berhasil disimpan dengan ID {pelanggan_id}.[/]"
        )
        tampilkan_pelanggan(console, db.get_all_pelanggan())
    except sqlite3.IntegrityError:
        console.print("[red]Gagal: nomor HP sudah terdaftar.[/]")


def cari_pelanggan_ui(console, db):
    keyword = Prompt.ask("Masukkan nama atau nomor HP pelanggan").strip()

    if not keyword:
        console.print("[red]Kata pencarian tidak boleh kosong.[/]")
        return

    rows = db.search_pelanggan(keyword)

    if not rows:
        console.print("[yellow]Pelanggan tidak ditemukan.[/]")
        return

    tampilkan_pelanggan(console, rows)


def ubah_pelanggan_ui(console, db):
    pelanggan_id = Prompt.ask("Masukkan ID pelanggan yang akan diubah").strip()

    if not pelanggan_id.isdigit():
        console.print("[red]ID harus berupa angka.[/]")
        return

    pelanggan_id = int(pelanggan_id)
    pelanggan = db.get_pelanggan_by_id(pelanggan_id)

    if pelanggan is None:
        console.print("[red]Pelanggan tidak ditemukan.[/]")
        return

    nama = Prompt.ask(
        "Nama pelanggan",
        default=pelanggan["nama"],
    ).strip()

    no_hp = Prompt.ask(
        "Nomor HP",
        default=pelanggan["no_hp"],
    ).strip()

    if not nama or not no_hp:
        console.print("[red]Data tidak boleh kosong.[/]")
        return

    if not validasi_no_hp(no_hp):
        console.print("[red]Nomor HP tidak valid (wajib 8-15 digit angka).[/]")
        return

    try:
        berhasil = db.update_pelanggan(pelanggan_id, nama, no_hp)

        if berhasil:
            console.print("[green]Data pelanggan berhasil diubah.[/]")
        else:
            console.print("[red]Data gagal diubah.[/]")
    except sqlite3.IntegrityError:
        console.print("[red]Nomor HP sudah digunakan pelanggan lain.[/]")


def hapus_pelanggan_ui(console, db):
    pelanggan_id = Prompt.ask("Masukkan ID pelanggan yang akan dihapus").strip()

    if not pelanggan_id.isdigit():
        console.print("[red]ID harus berupa angka.[/]")
        return

    pelanggan_id = int(pelanggan_id)
    pelanggan = db.get_pelanggan_by_id(pelanggan_id)

    if pelanggan is None:
        console.print("[red]Pelanggan tidak ditemukan.[/]")
        return

    if not Confirm.ask(
        f"Hapus pelanggan [bold]{escape(str(pelanggan['nama']))}[/]?"
    ):
        console.print("[yellow]Penghapusan dibatalkan.[/]")
        return

    try:
        berhasil = db.delete_pelanggan(pelanggan_id)

        if berhasil:
            console.print("[green]Pelanggan berhasil dihapus.[/]")
        else:
            console.print("[red]Pelanggan gagal dihapus.[/]")
    except sqlite3.IntegrityError:
        console.print(
            "[red]Tidak dapat menghapus pelanggan karena masih memiliki tiket servis.[/]"
        )


def menu_pelanggan(console, db):
    while True:
        console.print(
            Panel.fit(
                "[1] Lihat semua pelanggan\n"
                "[2] Tambah pelanggan\n"
                "[3] Cari pelanggan\n"
                "[4] Ubah data pelanggan\n"
                "[5] Hapus pelanggan\n"
                "[0] Kembali ke menu utama",
                title="[bold]Kelola Pelanggan[/]",
                border_style="cyan",
            )
        )

        pilihan = Prompt.ask(
            "Pilih submenu pelanggan",
            choices=["1", "2", "3", "4", "5", "0"],
        )

        if pilihan == "1":
            tampilkan_pelanggan(console, db.get_all_pelanggan())
        elif pilihan == "2":
            tambah_pelanggan_ui(console, db)
        elif pilihan == "3":
            cari_pelanggan_ui(console, db)
        elif pilihan == "4":
            ubah_pelanggan_ui(console, db)
        elif pilihan == "5":
            hapus_pelanggan_ui(console, db)
        else:
            break