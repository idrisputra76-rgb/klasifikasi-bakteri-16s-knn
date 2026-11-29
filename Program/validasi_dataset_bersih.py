
from collections import Counter

file_input = "Dataset/dataset_bersih.fasta"

jumlah_spesies = Counter()
total_sekuens = 0

with open(file_input, "r", encoding="utf-8") as file:
    for baris in file:
        baris = baris.strip()

        if baris.startswith(">"):
            nama_spesies = baris[1:].strip()
            jumlah_spesies[nama_spesies] += 1
            total_sekuens += 1

print("===== VALIDASI DATASET BERSIH =====")

print("Total sekuens unik :", total_sekuens)
print("Jumlah spesies     :", len(jumlah_spesies))

print("\nJumlah sekuens paling sedikit:",
      min(jumlah_spesies.values()))

print("Jumlah sekuens paling banyak:",
      max(jumlah_spesies.values()))

print("\nSpesies dengan kurang dari 10 sekuens:")

spesies_kurang = {
    nama: jumlah
    for nama, jumlah in jumlah_spesies.items()
    if jumlah < 10
}

if spesies_kurang:
    for nama, jumlah in sorted(spesies_kurang.items()):
        print(f"{nama}: {jumlah}")
else:
    print("Tidak ada")

print("\nJumlah spesies yang memenuhi minimal 10 sekuens:",
      sum(1 for jumlah in jumlah_spesies.values() if jumlah >= 10))
