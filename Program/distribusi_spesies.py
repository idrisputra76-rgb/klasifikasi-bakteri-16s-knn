
import gzip
from collections import Counter

file_dataset = "Dataset/silva_nr99_v138.2_toSpecies_trainset.fa.gz"

jumlah_spesies = Counter()

with gzip.open(file_dataset, "rt") as file:
    for baris in file:
        if baris.startswith(">"):
            bagian = [
                x.strip()
                for x in baris[1:].strip().split(";")
                if x.strip()
            ]

            if bagian[0] != "Bacteria":
                continue

            if len(bagian) >= 7:
                genus = bagian[5]
                spesies = bagian[6]

                if genus and spesies:
                    label = genus + " " + spesies
                    jumlah_spesies[label] += 1

print("===== DISTRIBUSI DATA SPESIES =====")
print("Jumlah spesies:", len(jumlah_spesies))
print("Total sekuens berlabel:", sum(jumlah_spesies.values()))

print("\n10 spesies dengan data terbanyak:")
for nama, jumlah in jumlah_spesies.most_common(10):
    print(nama, ":", jumlah)

print("\n10 spesies dengan data paling sedikit:")
for nama, jumlah in jumlah_spesies.most_common()[-10:]:
    print(nama, ":", jumlah)

print("\nJumlah spesies berdasarkan banyak data:")
print("1 sekuens       :", sum(1 for x in jumlah_spesies.values() if x == 1))
print("2-5 sekuens     :", sum(1 for x in jumlah_spesies.values() if 2 <= x <= 5))
print("6-10 sekuens    :", sum(1 for x in jumlah_spesies.values() if 6 <= x <= 10))
print("Lebih dari 10   :", sum(1 for x in jumlah_spesies.values() if x > 10))
