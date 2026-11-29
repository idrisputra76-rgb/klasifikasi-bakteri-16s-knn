
import pandas as pd
import numpy as np

file_input = "Dataset/fitur_5mer.csv"

df = pd.read_csv(file_input)

# Memisahkan label dan fitur
label = df["spesies"]
fitur = df.drop(columns=["spesies"])

print("===== VALIDASI FITUR 5-MER =====")

print("Jumlah baris data :", len(df))
print("Jumlah spesies :", label.nunique())
print("Jumlah fitur :", fitur.shape[1])
print("Jumlah kolom :", df.shape[1])

print("\n===== PEMERIKSAAN DATA =====")

print("Data kosong :", df.isnull().sum().sum())
print("Nilai negatif :", (fitur < 0).sum().sum())
print("Nilai tidak valid :", np.isfinite(fitur.to_numpy()).all() == False)

jumlah_fitur = fitur.sum(axis=1)

print("\n===== PEMERIKSAAN FREKUENSI =====")
print("Jumlah baris dengan total fitur mendekati 1 :",
      np.isclose(jumlah_fitur, 1.0, atol=1e-6).sum())

print("Total fitur paling kecil :", jumlah_fitur.min())
print("Total fitur paling besar :", jumlah_fitur.max())

print("\n===== CONTOH DATA =====")
print(df.head(3).iloc[:, :8].to_string(index=False))
