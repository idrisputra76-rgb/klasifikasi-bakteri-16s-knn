
import pandas as pd

# Membaca hasil prediksi
data = pd.read_csv("Hasil/prediksi_final_knn.csv")

# Menghitung jumlah prediksi benar dan salah
total_data = len(data)
prediksi_benar = (data["spesies_asli"] == data["spesies_prediksi"]).sum()
prediksi_salah = total_data - prediksi_benar

print("===== ANALISIS KESALAHAN KLASIFIKASI =====")
print("Total data uji :", total_data)
print("Prediksi benar :", prediksi_benar)
print("Prediksi salah :", prediksi_salah)
print("Persentase benar :", round(prediksi_benar / total_data * 100, 2), "%")
print("Persentase salah :", round(prediksi_salah / total_data * 100, 2), "%")

# Mengambil data yang salah diprediksi
data_salah = data[
    data["spesies_asli"] != data["spesies_prediksi"]
].copy()

# Menghitung pasangan spesies yang paling sering tertukar
pasangan_salah = (
    data_salah
    .groupby(["spesies_asli", "spesies_prediksi"])
    .size()
    .reset_index(name="jumlah")
    .sort_values(by="jumlah", ascending=False)
)

print("\n===== 10 KESALAHAN PREDIKSI TERBANYAK =====")
print(pasangan_salah.head(10).to_string(index=False))

# Membaca laporan klasifikasi setiap spesies
laporan = pd.read_csv("Hasil/laporan_klasifikasi.csv", index_col=0)

# Mengurutkan spesies berdasarkan nilai recall terendah
laporan_spesies = laporan[
    ~laporan.index.isin(["accuracy", "macro avg", "weighted avg"])
].copy()

laporan_spesies = laporan_spesies.sort_values(
    by="recall",
    ascending=True
)

print("\n===== 10 SPESIES DENGAN RECALL TERENDAH =====")
print(
    laporan_spesies[["precision", "recall", "f1-score", "support"]]
    .head(10)
    .to_string()
)

# Menyimpan hasil analisis
pasangan_salah.to_csv(
    "Hasil/analisis_pasangan_kesalahan.csv",
    index=False
)

laporan_spesies.to_csv(
    "Hasil/performa_setiap_spesies.csv"
)

print("\n===== FILE HASIL ANALISIS =====")
print("Hasil pasangan kesalahan : Hasil/analisis_pasangan_kesalahan.csv")
print("Performa setiap spesies : Hasil/performa_setiap_spesies.csv")

print("\nAnalisis kesalahan selesai.")
