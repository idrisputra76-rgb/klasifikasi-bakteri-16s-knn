
from collections import Counter, defaultdict

file_input = "Dataset/dataset_minimal_10.fasta"

jumlah_sekuens = 0
frekuensi_sekuens = Counter()
spesies_per_sekuens = defaultdict(set)

label_sekarang = None
sekuens_sekarang = ""


def simpan_sekuens(label, sekuens):
    global jumlah_sekuens

    if sekuens and label:
        jumlah_sekuens += 1
        frekuensi_sekuens[sekuens] += 1
        spesies_per_sekuens[sekuens].add(label)


with open(file_input, "r", encoding="utf-8") as file:
    for baris in file:
        baris = baris.strip()

        if baris.startswith(">"):
            if sekuens_sekarang:
                simpan_sekuens(label_sekarang, sekuens_sekarang)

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
        simpan_sekuens(label_sekarang, sekuens_sekarang)


duplikat = {
    seq: jumlah
    for seq, jumlah in frekuensi_sekuens.items()
    if jumlah > 1
}

lintas_spesies = {
    seq: label
    for seq, label in spesies_per_sekuens.items()
    if len(label) > 1
}

print("===== HASIL PEMERIKSAAN DUPLIKASI =====")
print("Total sekuens             :", jumlah_sekuens)
print("Sekuens unik              :", len(frekuensi_sekuens))
print("Sekuens duplikat          :", sum(duplikat.values()))
print("Jenis sekuens berulang    :", len(duplikat))
print("Sekuens sama lintas spesies:", len(lintas_spesies))

print("\nContoh sekuens duplikat:")
for seq, jumlah in list(duplikat.items())[:5]:
    print("Jumlah kemunculan:", jumlah)
    print("Panjang sekuens   :", len(seq))
    print("Label spesies     :", sorted(spesies_per_sekuens[seq]))
    print()
