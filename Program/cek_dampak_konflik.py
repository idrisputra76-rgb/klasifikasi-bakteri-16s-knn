
from collections import defaultdict, Counter

file_input = "Dataset/dataset_minimal_10.fasta"

data = defaultdict(Counter)

label_sekarang = None
sekuens_sekarang = ""


def simpan_data(label, sekuens):
    if label and sekuens:
        data[sekuens][label] += 1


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


# Menghitung jumlah data sebelum konflik dikeluarkan
jumlah_awal = Counter()

for jumlah_label in data.values():
    jumlah_awal.update(jumlah_label)


# Menghitung jumlah data setelah sekuens konflik dikeluarkan
jumlah_bersih = Counter()

for sekuens, jumlah_label in data.items():
    if len(jumlah_label) == 1:
        label = next(iter(jumlah_label))
        jumlah_bersih[label] += jumlah_label[label]


# Menghitung dampak seleksi
spesies_awal = set(jumlah_awal)
spesies_bersih = set(jumlah_bersih)

spesies_di_bawah_10 = {
    label: jumlah
    for label, jumlah in jumlah_bersih.items()
    if jumlah < 10
}

print("===== DAMPAK PENGHAPUSAN SEKUENS KONFLIK =====")

print("Total sekuens awal:",
      sum(jumlah_awal.values()))

print("Total sekuens setelah konflik dikeluarkan:",
      sum(jumlah_bersih.values()))

print("Jumlah sekuens yang dikeluarkan:",
      sum(jumlah_awal.values()) - sum(jumlah_bersih.values()))

print("\nJumlah spesies awal:", len(spesies_awal))
print("Jumlah spesies tersisa:", len(spesies_bersih))

print("\nSpesies dengan kurang dari 10 sekuens:",
      len(spesies_di_bawah_10))

print("\nDaftar spesies yang tersisa di bawah 10 sekuens:")

for label, jumlah in sorted(spesies_di_bawah_10.items()):
    print(f"{label}: {jumlah}")

print("\nJumlah spesies yang masih memiliki minimal 10 sekuens:",
      sum(1 for jumlah in jumlah_bersih.values() if jumlah >= 10))
