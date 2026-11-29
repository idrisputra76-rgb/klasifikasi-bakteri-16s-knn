
import gzip
from collections import Counter

# Lokasi dataset asli
file_input = "Dataset/silva_nr99_v138.2_toSpecies_trainset.fa.gz"

# Lokasi dataset hasil seleksi
file_output = "Dataset/dataset_minimal_10.fasta"

MINIMAL_SEKUENS = 10


def ambil_label_spesies(header):
    bagian = [
        x.strip()
        for x in header.split(";")
        if x.strip()
    ]

    if len(bagian) < 7:
        return None

    if bagian[0] != "Bacteria":
        return None

    genus = bagian[5]
    spesies = bagian[6]

    return f"{genus} {spesies}"


# Tahap pertama: menghitung jumlah sekuens setiap spesies
jumlah_spesies = Counter()

with gzip.open(file_input, "rt", encoding="utf-8") as file:
    for baris in file:
        if baris.startswith(">"):
            label = ambil_label_spesies(baris[1:].strip())

            if label:
                jumlah_spesies[label] += 1


# Memilih spesies dengan minimal 10 sekuens
spesies_terpilih = {
    label
    for label, jumlah in jumlah_spesies.items()
    if jumlah >= MINIMAL_SEKUENS
}


# Tahap kedua: menyimpan sekuens spesies terpilih
total_sekuens = 0

with gzip.open(file_input, "rt", encoding="utf-8") as file_input_data:
    with open(file_output, "w", encoding="utf-8") as file_hasil:

        simpan = False

        for baris in file_input_data:
            if baris.startswith(">"):
                label = ambil_label_spesies(baris[1:].strip())

                simpan = label in spesies_terpilih if label else False

            if simpan:
                file_hasil.write(baris)
                if baris.startswith(">"):
                    total_sekuens += 1


print("SELEKSI DATASET SELESAI")
print("Minimal sekuens per spesies :", MINIMAL_SEKUENS)
print("Jumlah spesies terpilih     :", len(spesies_terpilih))
print("Jumlah sekuens tersimpan    :", total_sekuens)
print("File hasil                  :", file_output)
