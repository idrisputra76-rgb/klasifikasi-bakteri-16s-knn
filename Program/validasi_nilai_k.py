
import pandas as pd
import time

from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import StratifiedKFold, GridSearchCV

# Membaca DATA LATIH saja
data_train = pd.read_csv("Dataset/data_train.csv")

X_train = data_train.drop(columns=["spesies"])
y_train = data_train["spesies"]

print("===== VALIDASI NILAI K DENGAN 5-FOLD CROSS-VALIDATION =====")
print("Jumlah data latih :", len(X_train))
print("Jumlah spesies :", y_train.nunique())
print("Jumlah fitur :", X_train.shape[1])
print("Jumlah data minimum per spesies :", y_train.value_counts().min())

# Membuat pembagian 5 fold
cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

# Model KNN
model = KNeighborsClassifier(
    metric="cosine",
    weights="distance",
    algorithm="brute",
    n_jobs=-1
)

# Nilai K yang diuji
parameter = {
    "n_neighbors": [3, 5, 7, 9, 11]
}

# Grid Search dengan F1-Score Macro
grid = GridSearchCV(
    estimator=model,
    param_grid=parameter,
    scoring="f1_macro",
    cv=cv,
    n_jobs=1,
    return_train_score=False
)

print("\nMemulai pengujian 5-fold...")
waktu_mulai = time.time()

grid.fit(X_train, y_train)

waktu_total = time.time() - waktu_mulai

# Mengambil hasil pengujian
hasil = pd.DataFrame(grid.cv_results_)

hasil_akhir = pd.DataFrame({
    "Nilai K": hasil["param_n_neighbors"].astype(int),
    "F1-Score Macro Rata-rata": hasil["mean_test_score"],
    "Standar Deviasi": hasil["std_test_score"]
})

hasil_akhir = hasil_akhir.sort_values(
    by="F1-Score Macro Rata-rata",
    ascending=False
)

# Menyimpan hasil
hasil_akhir.to_csv(
    "Hasil/hasil_cross_validation.csv",
    index=False
)

print("\n===== HASIL CROSS-VALIDATION =====")
print(hasil_akhir.to_string(index=False))

print("\nNilai K terbaik :", grid.best_params_["n_neighbors"])
print("F1-Score Macro rata-rata terbaik :",
      round(grid.best_score_, 4))

print("Waktu pengujian :", round(waktu_total, 2), "detik")

print("\nFile hasil : Hasil/hasil_cross_validation.csv")
