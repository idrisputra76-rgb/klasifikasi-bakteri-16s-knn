
from collections import Counter

file_input = "Dataset/dataset_minimal_10.fasta"

panjang_sekuens = []
karakter_dna = Counter()

total_sekuens = 0
sekuens_kosong = 0
sekuens_pendek = 0

sekuens_sekarang = ""

def periksa_sekuens(sekuens):
    global total_sekuens, sekuens_kosong, sekuens_pendek

    if not sekuens:
        sekuens_kosong += 1
        return

    total_sekuens += 1
    panjang_sekuens.append(len(sekuens))
    karakter_dna.update(sekuens)

    if len(sekuens) < 100:
        sekuens_pendek += 1


with open(file_input, "r", encoding="utf-8") as file:
    for baris in file:
        baris = baris.strip()

        if baris.startswith(">"):
            if sekuens_sekarang:
                periksa_sekuens(sekuens_sekarang)

            sekuens_sekarang = ""

        else:
            sekuens_sekarang += baris.upper()

    if sekuens_sekarang:
        periksa_sekuens(sekuens_sekarang)


print("===== HASIL PEMERIKSAAN KUALITAS DNA =====")
print("Total sekuens          :", total_sekuens)
print("Sekuens kosong         :", sekuens_kosong)
print("Sekuens kurang dari 100 basa:", sekuens_pendek)

print("Panjang terpendek      :", min(panjang_sekuens))
print("Panjang terpanjang     :", max(panjang_sekuens))
print("Rata-rata panjang      :", round(
    sum(panjang_sekuens) / len(panjang_sekuens), 2
))

print("\nKarakter DNA yang ditemukan:")
print(sorted(karakter_dna.keys()))

print("\nJumlah setiap karakter:")
for karakter, jumlah in sorted(karakter_dna.items()):
    print(karakter, ":", jumlah)
