
from collections import Counter
from itertools import product
import csv

file_input = "Dataset/dataset_bersih.fasta"
file_output = "Dataset/fitur_5mer.csv"

k = 5

# Membuat seluruh kemungkinan kombinasi 5-mer
daftar_kmer = [
    "".join(kmer)
    for kmer in product("ACGT", repeat=k)
]

data_fitur = []

label_sekarang = None
sekuens_sekarang = ""


def ekstraksi_5mer(label, sekuens):
    frekuensi = Counter()

    for i in range(len(sekuens) - k + 1):
        potongan = sekuens[i:i + k]

        # Hanya menghitung 5-mer yang terdiri dari A, C, G, T
        if all(basa in "ACGT" for basa in potongan):
            frekuensi[potongan] += 1

    total = sum(frekuensi.values())

    # Menghitung frekuensi relatif setiap 5-mer
    if total > 0:
        fitur = [
            frekuensi[kmer] / total
            for kmer in daftar_kmer
        ]
    else:
        fitur = [0.0] * len(daftar_kmer)

    return [label] + fitur


# Membaca dataset FASTA
with open(file_input, "r", encoding="utf-8") as file:
    for baris in file:
        baris = baris.strip()

        if baris.startswith(">"):
            if label_sekarang is not None and sekuens_sekarang:
                data_fitur.append(
                    ekstraksi_5mer(label_sekarang, sekuens_sekarang)
                )

            label_sekarang = baris[1:].strip()
            sekuens_sekarang = ""

        else:
            sekuens_sekarang += baris.upper()

    # Menyimpan sekuens terakhir
    if label_sekarang is not None and sekuens_sekarang:
        data_fitur.append(
            ekstraksi_5mer(label_sekarang, sekuens_sekarang)
        )


# Menulis hasil ke CSV
header = ["spesies"] + daftar_kmer

with open(file_output, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(header)
    writer.writerows(data_fitur)


print("===== EKSTRAKSI FITUR 5-MER SELESAI =====")
print("Jumlah data :", len(data_fitur))
print("Jumlah spesies :", len(set(row[0] for row in data_fitur)))
print("Jumlah fitur 5-mer :", len(daftar_kmer))
print("Total kolom :", len(header))
print("File hasil :", file_output)
