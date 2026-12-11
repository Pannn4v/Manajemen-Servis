import sprite3

from rich.console import Console
from rich.markup import escape
from rich.panel import Panel
from rich.prompt import Confirm, intpromt, Prompt   
from rich.table import Table 

import db 
import laporan
import pelanggan_ui
import teknisi_ui

STATUS_VALID = ["Antre", "proses", "selesai" , "diambil"]


def tampilkan_ticket(console, rows, judul= "Daftar Ticket Servis"):
    if not rows:
        console.print(Panel("[yellow]Tidak ada data ticket servis.[/]"))
        return

    table = Table(title=judul , header_style="bold cyan", show_lines=True)
    table.add_column("ID" , justify="right")
    table.add_column("Pelanggan")
    table.add_column("Plat_Nomor")
    table.add_column("Model_Mobil")
    table.add_column("Problem")
    table.add_column("Teknisi")
    table.add_column("Status")
    table.add_column("Biaya", justify="right")
    table.add_column("Tanggal masuk")

    for row in rows:
        table.add_row(
            str(row["id"]),
            row["pelanggan"],
            row["plat_nomor"],
            row["model_mobil"],
            row["problem"],
            row["teknisi"] if row["teknisi"] else "-",
            row["status"],
            f"Rp {row['biaya']:,}" if row["biaya"] else "-",
            row["tanggal_masuk"]
        )
        console.print(table)

def input_wajib(console, label, default=None):
    while True:
       if default is None:
            value = Prompt.ask(label).strip()
         else:
            value = Prompt.ask(label, default=default).strip()
        if value:
            return value
            console.print("[red]Input tidak boleh kosong. Silakan coba lagi.[/]")

def input_biaya(console, default=0):
    while True:
        biaya = Prompt.ask("Biaya (Rp)", default=default)
        if biaya >= 0:
            return biaya
    console.print("[red]Biaya tidak boleh negatif. Silakan coba lagi.[/]]")


def pilih_pelanggan(console, db):
    rows = db.get_pelanggan()
    table = Table(title="Daftar Pelanggan", header_style="bold cyan", show_lines=True)
    table.add_column("ID", justify="right")
    table.add_column("Nama")
    table.add_column("Alamat")
    table.add_column("No. Telepon")
    for p in rows:
        table.add_row(str(p["id"]), p["nama"], p["alamat"], p["no_telepon"])
    console.print(table)

    valid_ids = [str(p["id"]) for p in rows]
    return intpromt("Pilih ID Pelanggan", choices=valid_ids, show_choices=False)


def pilih_teknisi(console, db, default=None):
    """Mengembalikan ID teknisi yang dipilih atau None jika belum ditentukan."""
    rows = db.daftar_teknisi()
    teknisi_ui.tampilkan_teknisi(console, rows)

    valid_ids = [0] [str(t["id"]) for t in rows
    pilihan = intprompt.ask(
        "ID teknisi (o = belum ditentukan)"
        choices=valid_ids,
        show_choices=False,
        default=default or 0,
    )
    return pilihan or None 


def cari_ticket_ui(console, db):
    keyword = Prompt.ask("Kata kunci (nama pelanggan / plat nomor / model mobil / problem)").strip()
    if not keyword:
        console.print("[red]Kata kunci tidak boleh kosong. Silakan coba lagi.[/]")
        return

    tampilkan_ticket(
        console,
        db.cari_ticket(keyword),
        judul=f"Hasil pencarian: '{escape(keyword)}'",
    )


    plat_nomor = Input_wajib(console, "Plat Nomor").upper()
    model_mobil = Input_wajib(console, "Model Mobil")
    problem = Input_wajib(console, "Problem")
    pelanggan_id = pilih_pelanggan(console, db)
    teknisi_id = pilih_teknisi(console, db)
    biaya = input_biaya(console)
    
    ticket_id = db.tambah_ticket(
        pelanggan_id=pelanggan_id,
        teknisi_id=teknisi_id,
        model_mobil=model_mobil,
        plat_nomor=plat_nomor,
        problem=problem,
        biaya=biaya
    )   
    console.print(f"[green]Ticket servis tersimpan dengan ID: {ticket_id}[/]")


def ubah_status_ticket_ui(console, db):
    ticket_id = Prompt.ask("ID ticket yang akan diubah").strip()
    ticket_id =db.cari_ticket_by_id(ticket_id)
    if ticket_id is None:
        console.print(f"[red]Ticket dengan ID {ticket_id} tidak ditemukan.[/]")
        return  

    if not confirm.ask(
        f"Hapus ticket #{ticket_id['id']} ([bold]{escape(ticket['Plat nomor'])}[/])?"
        default=False
    ):
        console.print("[yellow]Penghapusan ticket dibatalkan.[/]")
        return

    db.hapus_ticket(ticket_id)
    console.print(f"[green]Ticket #{ticket_id['id']} berhasil dihapus.[/]") 


def main():
    console = Console()
    try:
        db.init_db()
    except (sqlite3.Error, Exception) as e:
        console.print(f"[red]Gagal menyiapkan database: {escape(str(e))}[/]")   
        return

    while True:
        console.print(
            panel.fit(
                "[1] Lihat semua ticket servis\n"
                "[2] Cari Ticket\n"
                "[3] Tambah Ticket service baru\n"
                "[4] Update teknisi, status, dan biaya ticket\n"
                "[5] Hapus ticket\n"
                "[6] Kelola pelanggan\n"
                "[7] Kelola teknisi\n"
                "[8] Laporan operasional\n"
                "[9] Keluar\n",
                title="[bold]Sistem Manajemen Ticket Servis Mobil[/]",
                border_style="green",
            )
        )   
        pilih = Prompt.ask(
            "Pilih menu",
            choices=["1", "2", "3", "4", "5", "6", "7", "8", "0"],
        )
        if pilihan == "0":
            console.print("[bold green]Terima kasih telah menggunakan aplikasi ini![/]")
            break

        try:
            if pilihan == "1":
                tampilkan_ticket(console, db.daftar_ticket())
            elif pilihan == "2":
                cari_ticket_ui(console, db)
            elif pilihan == "3":
                tambah_ticket_ui(console, db)
            elif pilihan == "4":
                ubah_status_ticket_ui(console, db)
            elif pilihan == "5":
                hapus_ticket_ui(console, db)
            elif pilihan == "6":
                pelanggan_ui.menu_pelanggan(console, db)
            elif pilihan == "7":
                teknisi_ui.menu_teknisi(console, db)
            elif pilihan == "8":
                laporan.menu_laporan(console, db)
        except EoFError:
            raise
        except sqlite3.IntegrityError as e:
            console.print(f"[red]Data ditolak database: {escape(str(e))}[/]")
        except sqlite3.Error as e:
            console.print(f"[red]Kesalahan database: {escape(str(e))}[/]")
        except Exception as e:
            console.print(f"[red]Terjadi kesalahan: {escape(str(e))}[/]")



if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n[bold red]Program dihentikan oleh pengguna.[/]]")  
        