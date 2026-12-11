
from rich.panel import Panel
from rich.prompt import Prompt
from rich.table import Table


def format_rupiah(nominal):
    return f"Rp{nominal:,.0f}".replace(",", ".")


# 1. Laporan tiket servis aktif
def laporan_tiket_aktif(console, db):
    rows = db.report_active_tickets()

    if not rows:
        console.print("[yellow]Tidak ada tiket servis aktif.[/]")
        return

    table = Table(
        title="Laporan Tiket Servis Aktif",
        header_style="bold cyan"
    )

    table.add_column("ID", justify="right")
    table.add_column("Pelanggan")
    table.add_column("Plat Nomor")
    table.add_column("Model Mobil")
    table.add_column("Teknisi")
    table.add_column("Status")
    table.add_column("Tanggal Masuk")

    for r in rows:
        table.add_row(
            str(r["id"]),
            str(r["pelanggan"]),
            str(r["plat_nomor"]),
            str(r["model_mobil"]),
            str(r["teknisi"]),
            str(r["status"]),
            str(r["tanggal_masuk"]),
        )

    console.print(table)


# 2. Laporan kinerja teknisi
def laporan_kinerja_teknisi(console, db):
    spesialisasi = Prompt.ask(
        "Filter spesialisasi teknisi (kosongkan untuk semua)",
        default=""
    ).strip()

    rows = db.report_teknisi_performance(
        spesialisasi if spesialisasi else None
    )

    if not rows:
        console.print("[yellow]Data kinerja teknisi tidak ditemukan.[/]")
        return

    table = Table(
        title="Laporan Kinerja Teknisi",
        header_style="bold cyan"
    )

    table.add_column("ID", justify="right")
    table.add_column("Nama Teknisi")
    table.add_column("Spesialisasi")
    table.add_column("Total Tiket", justify="right")
    table.add_column("Total Pendapatan", justify="right")

    for r in rows:
        table.add_row(
            str(r["id"]),
            str(r["teknisi"]),
            str(r["spesialisasi"]),
            str(r["total_tiket"]),
            format_rupiah(r["total_pendapatan"]),
        )

    console.print(table)


# 3. Ringkasan status tiket
def laporan_ringkasan_status(console, db):
    rows = db.report_status_summary()

    if not rows:
        console.print("[yellow]Belum ada data laporan status tiket.[/]")
        return

    table = Table(
        title="Ringkasan Status Tiket Servis",
        header_style="bold cyan"
    )

    table.add_column("Status")
    table.add_column("Jumlah Tiket", justify="right")
    table.add_column("Total Biaya", justify="right")

    total_tiket = 0
    total_biaya = 0

    for r in rows:
        table.add_row(
            str(r["status"]),
            str(r["jumlah_tiket"]),
            format_rupiah(r["total_biaya"]),
        )

        total_tiket += r["jumlah_tiket"]
        total_biaya += r["total_biaya"]

    table.add_section()
    table.add_row(
        "[bold]TOTAL[/]",
        f"[bold]{total_tiket}[/]",
        f"[bold]{format_rupiah(total_biaya)}[/]"
    )

    console.print(table)


# Menu utama laporan
def menu_laporan(console, db):
    while True:
        console.print(
            Panel.fit(
                "[1] Laporan tiket servis aktif\n"
                "[2] Laporan kinerja teknisi\n"
                "[3] Ringkasan status tiket\n"
                "[0] Kembali ke menu utama",
                title="[bold]Menu Laporan Bengkel[/]",
                border_style="cyan",
            )
        )

        pilihan = Prompt.ask(
            "Pilih menu laporan",
            choices=["1", "2", "3", "0"]
        )

        if pilihan == "1":
            laporan_tiket_aktif(console, db)

        elif pilihan == "2":
            laporan_kinerja_teknisi(console, db)

        elif pilihan == "3":
            laporan_ringkasan_status(console, db)

        else:
            break
