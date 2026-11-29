
from collections import Counter

file_input = "Dataset/dataset_bersih.fasta"

karakter = Counter()
jumlah_sekuens = 0
total_panjang = 0

with open(file_input, "r", encoding="utf-8") as file:
    for baris in file:
        baris = baris.strip().upper()

        if baris.startswith(">"):
            continue

        karakter.update(baris)
        jumlah_sekuens += 1
        total_panjang += len(baris)

total_basa = sum(karakter.values())

print("===== ANALISIS KARAKTER DNA =====")
print("Jumlah sekuens :", jumlah_sekuens)
print("Total basa DNA :", total_basa)
print("Rata-rata panjang sekuens :", round(total_panjang / jumlah_sekuens, 2))

print("\nJumlah setiap karakter:")
for huruf, jumlah in sorted(karakter.items()):
    persentase = (jumlah / total_basa) * 100
    print(f"{huruf}: {jumlah} ({persentase:.4f}%)")

karakter_iupac = set("ACGTNRYKMSWBDHV")
karakter_ditemukan = set(karakter.keys())

karakter_tidak_valid = karakter_ditemukan - karakter_iupac

print("\nKarakter tidak valid:", karakter_tidak_valid if karakter_tidak_valid else "Tidak ada")
