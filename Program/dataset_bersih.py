
from collections import defaultdict, Counter

file_input = "Dataset/dataset_minimal_10.fasta"
file_output = "Dataset/dataset_bersih.fasta"

data = defaultdict(Counter)

label_sekarang = None
sekuens_sekarang = ""


def simpan_data(label, sekuens):
    if label and sekuens:
        data[sekuens][label] += 1


# Membaca dataset dan mengelompokkan sekuens identik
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


# Menghitung jumlah sekuens UNIK setiap spesies
jumlah_spesies = Counter()

for sekuens, label in data.items():
    if len(label) == 1:
        nama_spesies = next(iter(label))

        # Setiap sekuens unik dihitung satu kali
        jumlah_spesies[nama_spesies] += 1


# Memilih spesies dengan minimal 10 sekuens unik
spesies_terpilih = {
    nama
    for nama, jumlah in jumlah_spesies.items()
    if jumlah >= 10
}


# Membuat dataset bersih
total_sekuens = 0

with open(file_output, "w", encoding="utf-8") as hasil:

    for sekuens, label in data.items():

        # Mengeluarkan sekuens dengan konflik label
        if len(label) != 1:
            continue

        nama_spesies = next(iter(label))

        # Hanya menyimpan spesies dengan minimal 10 sekuens unik
        if nama_spesies not in spesies_terpilih:
            continue

        hasil.write(f">{nama_spesies}\n")
        hasil.write(sekuens + "\n")

        total_sekuens += 1


print("===== DATASET BERSIH SELESAI =====")
print("Jumlah spesies terpilih :", len(spesies_terpilih))
print("Jumlah sekuens unik     :", total_sekuens)
print("File hasil              :", file_output)
