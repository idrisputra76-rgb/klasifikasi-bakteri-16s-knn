
from collections import Counter

file_input = "Dataset/dataset_minimal_10.fasta"

jumlah_spesies = Counter()
total_sekuens = 0
label_sekarang = None

with open(file_input, "r", encoding="utf-8") as file:
    for baris in file:
        baris = baris.strip()

        if baris.startswith(">"):
            total_sekuens += 1

            bagian = [
                x.strip()
                for x in baris[1:].split(";")
                if x.strip()
            ]

            if len(bagian) >= 7:
                label_sekarang = f"{bagian[5]} {bagian[6]}"
                jumlah_spesies[label_sekarang] += 1

print("===== VALIDASI DATASET =====")
print("Total sekuens :", total_sekuens)
print("Jumlah spesies:", len(jumlah_spesies))

print("\nJumlah sekuens paling sedikit:",
      min(jumlah_spesies.values()))

print("Jumlah sekuens paling banyak:",
      max(jumlah_spesies.values()))

print("\n10 spesies pertama:")
for spesies, jumlah in list(jumlah_spesies.items())[:10]:
    print(spesies, ":", jumlah)

print("\nSpesies dengan kurang dari 10 sekuens:",
      sum(1 for jumlah in jumlah_spesies.values() if jumlah < 10))
