
from collections import defaultdict, Counter
import csv

file_input = "Dataset/dataset_minimal_10.fasta"
file_output = "Dataset/laporan_sekuens_lintas_spesies.csv"

data = defaultdict(Counter)

label_sekarang = None
sekuens_sekarang = ""


def simpan_data(label, sekuens):
    if label and sekuens:
        data[sekuens][label] += 1


with open(file_input, "r", encoding="utf-8") as file:
    for baris in file:
        baris = baris.strip()

        if baris.startswith(">"):
            if sekuens_sekarang:
                simpan_data(label_sekarang, sekuens_sekarang)

            bagian = [
                x.strip()
                for x in baris[1:].split(";")
                if x.strip()
            ]

            if len(bagian) >= 7:
                label_sekarang = f"{bagian[5]} {bagian[6]}"
            else:
                label_sekarang = None

            sekuens_sekarang = ""

        else:
            sekuens_sekarang += baris.upper()

    if sekuens_sekarang:
        simpan_data(label_sekarang, sekuens_sekarang)


# Mengambil sekuens yang memiliki lebih dari satu label spesies
konflik = {
    seq: jumlah
    for seq, jumlah in data.items()
    if len(jumlah) > 1
}

total_record_konflik = sum(
    sum(jumlah.values()) for jumlah in konflik.values()
)

# Menyimpan laporan ke CSV
with open(file_output, "w", newline="", encoding="utf-8-sig") as file:
    writer = csv.writer(file)

    writer.writerow([
        "Panjang Sekuens",
        "Total Kemunculan",
        "Jumlah Label",
        "Nama Spesies dan Jumlah"
    ])

    for seq, jumlah in konflik.items():
        daftar_label = "; ".join(
            f"{label} ({frekuensi})"
            for label, frekuensi in jumlah.items()
        )

        writer.writerow([
            len(seq),
            sum(jumlah.values()),
            len(jumlah),
            daftar_label
        ])


print("===== ANALISIS SEKUENS LINTAS SPESIES =====")
print("Jumlah kelompok sekuens lintas spesies:", len(konflik))
print("Total rekaman dalam kelompok tersebut:", total_record_konflik)

print("\n10 contoh pertama:")

for i, (seq, jumlah) in enumerate(list(konflik.items())[:10], start=1):
    print(f"\n{i}. Panjang sekuens: {len(seq)}")
    print("   Total kemunculan:", sum(jumlah.values()))
    print("   Label spesies:")

    for label, frekuensi in jumlah.items():
        print(f"   - {label}: {frekuensi}")

print("\nLaporan disimpan di:", file_output)
