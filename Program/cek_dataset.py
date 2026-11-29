
import gzip

file_dataset = "Dataset/silva_nr99_v138.2_toSpecies_trainset.fa.gz"

total_sekuens = 0
total_bakteri = 0
bakteri_berlabel = 0

daftar_spesies = set()
karakter_ditemukan = set()

header = None
sekuens = []

def proses_data(header, sekuens):
    global total_sekuens, total_bakteri
    global bakteri_berlabel, daftar_spesies
    global karakter_ditemukan

    if header is None:
        return

    total_sekuens += 1

    bagian = [
        x.strip()
        for x in header.split(";")
        if x.strip()
    ]

    urutan = "".join(sekuens).upper()
    karakter_ditemukan.update(urutan)

    if bagian[0] == "Bacteria":
        total_bakteri += 1

        # Mengambil genus dan spesies
        if len(bagian) >= 7:
            genus = bagian[5]
            spesies = bagian[6]

            if genus and spesies:
                bakteri_berlabel += 1
                daftar_spesies.add(
                    genus + " " + spesies
                )

with gzip.open(file_dataset, "rt") as file:
    for baris in file:
        baris = baris.strip()

        if baris.startswith(">"):
            proses_data(header, sekuens)

            header = baris[1:]
            sekuens = []
        elif baris:
            sekuens.append(baris)

    proses_data(header, sekuens)

print("===== HASIL PEMERIKSAAN DATASET =====")
print("Total seluruh sekuens :", total_sekuens)
print("Total sekuens Bacteria:", total_bakteri)
print("Bacteria berlabel spesies:", bakteri_berlabel)
print("Jumlah spesies unik   :", len(daftar_spesies))
print("Karakter nukleotida   :", sorted(karakter_ditemukan))

print("\n===== CONTOH LABEL SPESIES =====")
for nama in sorted(daftar_spesies)[:10]:
    print(nama)
