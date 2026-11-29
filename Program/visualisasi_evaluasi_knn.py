
import os
import pandas as pd
import matplotlib.pyplot as plt

# Membuat folder penyimpanan visualisasi
folder_hasil = "Hasil/Visualisasi"
os.makedirs(folder_hasil, exist_ok=True)

# ==========================================
# 1. VISUALISASI METRIK EVALUASI MODEL
# ==========================================

nama_metrik = [
    "Accuracy",
    "Precision Macro",
    "Recall Macro",
    "F1-Score Macro",
    "F1-Score Weighted",
    "Balanced Accuracy"
]

nilai_metrik = [
    0.8657,
    0.8615,
    0.8567,
    0.8488,
    0.8577,
    0.8567
]

plt.figure(figsize=(10, 6))

batang = plt.bar(nama_metrik, nilai_metrik)

plt.title("Hasil Evaluasi Model KNN")
plt.xlabel("Metrik Evaluasi")
plt.ylabel("Nilai")
plt.ylim(0, 1)
plt.xticks(rotation=20, ha="right")
plt.grid(axis="y", linestyle="--", alpha=0.5)

for bar, nilai in zip(batang, nilai_metrik):
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 0.01,
        f"{nilai:.4f}",
        ha="center"
    )

plt.tight_layout()
plt.savefig(
    f"{folder_hasil}/grafik_metrik_evaluasi.png",
    dpi=300
)
plt.close()


# ==========================================
# 2. VISUALISASI 10 KESALAHAN TERBANYAK
# ==========================================

data_kesalahan = pd.read_csv(
    "Hasil/analisis_pasangan_kesalahan.csv"
)

data_kesalahan = data_kesalahan.sort_values(
    by="jumlah",
    ascending=False
).head(10)

data_kesalahan["pasangan"] = (
    data_kesalahan["spesies_asli"]
    + " → "
    + data_kesalahan["spesies_prediksi"]
)

plt.figure(figsize=(12, 7))

plt.barh(
    data_kesalahan["pasangan"],
    data_kesalahan["jumlah"]
)

plt.title("10 Kesalahan Klasifikasi Terbanyak")
plt.xlabel("Jumlah Kesalahan")
plt.ylabel("Spesies Sebenarnya → Spesies Prediksi")
plt.gca().invert_yaxis()
plt.grid(axis="x", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.savefig(
    f"{folder_hasil}/grafik_kesalahan_klasifikasi.png",
    dpi=300
)
plt.close()


# ==========================================
# 3. VISUALISASI DISTRIBUSI F1-SCORE SPESIES
# ==========================================

data_performa = pd.read_csv(
    "Hasil/performa_setiap_spesies.csv"
)

# Memastikan kolom F1-score tersedia
if "f1-score" not in data_performa.columns:
    raise ValueError(
        "Kolom f1-score tidak ditemukan pada file performa spesies."
    )

# Mengambil nilai F1-score spesies
nilai_f1 = pd.to_numeric(
    data_performa["f1-score"],
    errors="coerce"
).dropna()

# Menghilangkan baris rata-rata keseluruhan jika ada
if "spesies" in data_performa.columns:
    nama = data_performa["spesies"].astype(str)
    mask = ~nama.str.lower().isin(
        ["accuracy", "macro avg", "weighted avg"]
    )
    nilai_f1 = pd.to_numeric(
        data_performa.loc[mask, "f1-score"],
        errors="coerce"
    ).dropna()

plt.figure(figsize=(10, 6))

plt.hist(nilai_f1, bins=20)

plt.title("Distribusi F1-Score Setiap Spesies")
plt.xlabel("Nilai F1-Score")
plt.ylabel("Jumlah Spesies")
plt.xlim(0, 1)
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.savefig(
    f"{folder_hasil}/grafik_distribusi_f1_spesies.png",
    dpi=300
)
plt.close()


# ==========================================
# SELESAI
# ==========================================

print("===== VISUALISASI EVALUASI KNN SELESAI =====")
print("Jumlah spesies yang divisualisasikan :", len(nilai_f1))
print("\nFile visualisasi berhasil disimpan:")

print(
    f"{folder_hasil}/grafik_metrik_evaluasi.png"
)
print(
    f"{folder_hasil}/grafik_kesalahan_klasifikasi.png"
)
print(
    f"{folder_hasil}/grafik_distribusi_f1_spesies.png"
)
