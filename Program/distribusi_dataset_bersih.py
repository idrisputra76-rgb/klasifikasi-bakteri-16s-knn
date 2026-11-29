
from collections import Counter

file_input = "Dataset/dataset_bersih.fasta"

jumlah_spesies = Counter()
label_sekarang = None

with open(file_input, "r", encoding="utf-8") as file:
    for baris in file:
        baris = baris.strip()

        if baris.startswith(">"):
            label_sekarang = baris[1:].strip()
            jumlah_spesies[label_sekarang] += 1

print("===== DISTRIBUSI DATASET BERSIH =====")
print("Jumlah spesies :", len(jumlah_spesies))
print("Jumlah sekuens :", sum(jumlah_spesies.values()))

print("\n10 spesies dengan sekuens terbanyak:")
for spesies, jumlah in jumlah_spesies.most_common(10):
    print(f"{spesies}: {jumlah}")

print("\n10 spesies dengan sekuens paling sedikit:")
for spesies, jumlah in jumlah_spesies.most_common()[-10:]:
    print(f"{spesies}: {jumlah}")

print("\n===== KATEGORI JUMLAH SEKUENS =====")

kategori = {
    "10-20": 0,
    "21-50": 0,
    "51-100": 0,
    "101-500": 0,
    "Lebih dari 500": 0
}

for jumlah in jumlah_spesies.values():
    if 10 <= jumlah <= 20:
        kategori["10-20"] += 1
    elif jumlah <= 50:
        kategori["21-50"] += 1
    elif jumlah <= 100:
        kategori["51-100"] += 1
    elif jumlah <= 500:
        kategori["101-500"] += 1
    else:
        kategori["Lebih dari 500"] += 1

for rentang, jumlah in kategori.items():
    print(f"{rentang}: {jumlah} spesies")
