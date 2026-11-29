
import pandas as pd
import joblib
import time

from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    balanced_accuracy_score
)

# Membaca data latih dan data uji
data_train = pd.read_csv("Dataset/data_train.csv")
data_test = pd.read_csv("Dataset/data_test.csv")

# Memisahkan fitur dan label
X_train = data_train.drop(columns=["spesies"])
y_train = data_train["spesies"]

X_test = data_test.drop(columns=["spesies"])
y_test = data_test["spesies"]

print("===== PELATIHAN MODEL KNN =====")
print("Jumlah data latih :", len(X_train))
print("Jumlah data uji :", len(X_test))
print("Jumlah fitur :", X_train.shape[1])

# Membuat model KNN
model = KNeighborsClassifier(
    n_neighbors=5,
    metric="cosine",
    weights="distance",
    algorithm="brute",
    n_jobs=-1
)

# Melatih model
waktu_mulai = time.time()

model.fit(X_train, y_train)

waktu_latih = time.time() - waktu_mulai

print("\nPelatihan model selesai.")
print("Waktu pelatihan :", round(waktu_latih, 2), "detik")

# Melakukan prediksi
print("\nMelakukan prediksi data uji...")

waktu_mulai = time.time()

y_pred = model.predict(X_test)

waktu_prediksi = time.time() - waktu_mulai

# Menghitung evaluasi
akurasi = accuracy_score(y_test, y_pred)

presisi = precision_score(
    y_test, y_pred, average="macro", zero_division=0
)

recall = recall_score(
    y_test, y_pred, average="macro", zero_division=0
)

f1 = f1_score(
    y_test, y_pred, average="macro", zero_division=0
)

f1_weighted = f1_score(
    y_test, y_pred, average="weighted", zero_division=0
)

balanced = balanced_accuracy_score(y_test, y_pred)

print("\n===== HASIL EVALUASI KNN =====")
print("Akurasi :", round(akurasi, 4))
print("Presisi Macro :", round(presisi, 4))
print("Recall Macro :", round(recall, 4))
print("F1-Score Macro :", round(f1, 4))
print("F1-Score Weighted :", round(f1_weighted, 4))
print("Balanced Accuracy :", round(balanced, 4))

print("\nWaktu prediksi :", round(waktu_prediksi, 2), "detik")

# Menyimpan model
joblib.dump(model, "Hasil/model_knn_5mer.pkl")

# Menyimpan hasil prediksi
hasil_prediksi = pd.DataFrame({
    "spesies_asli": y_test.values,
    "spesies_prediksi": y_pred
})

hasil_prediksi.to_csv(
    "Hasil/prediksi_knn_5mer.csv",
    index=False
)

print("\nModel tersimpan : Hasil/model_knn_5mer.pkl")
print("Prediksi tersimpan : Hasil/prediksi_knn_5mer.csv")
