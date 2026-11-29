
import pandas as pd
import joblib
import time

from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    balanced_accuracy_score,
    classification_report,
    confusion_matrix
)

# Membaca data latih dan data uji
data_train = pd.read_csv("Dataset/data_train.csv")
data_test = pd.read_csv("Dataset/data_test.csv")

X_train = data_train.drop(columns=["spesies"])
y_train = data_train["spesies"]

X_test = data_test.drop(columns=["spesies"])
y_test = data_test["spesies"]

# Membuat model dengan parameter terbaik
model = KNeighborsClassifier(
    n_neighbors=3,
    metric="cosine",
    weights="distance",
    algorithm="brute",
    n_jobs=-1
)

print("===== EVALUASI AKHIR MODEL KNN =====")
print("Jumlah data latih :", len(X_train))
print("Jumlah data uji :", len(X_test))
print("Jumlah fitur :", X_train.shape[1])
print("Nilai K :", 3)

# Pelatihan model
waktu_mulai = time.time()
model.fit(X_train, y_train)
waktu_latih = time.time() - waktu_mulai

# Prediksi data uji
waktu_mulai = time.time()
y_pred = model.predict(X_test)
waktu_prediksi = time.time() - waktu_mulai

# Menghitung metrik evaluasi
akurasi = accuracy_score(y_test, y_pred)

presisi = precision_score(
    y_test, y_pred,
    average="macro",
    zero_division=0
)

recall = recall_score(
    y_test, y_pred,
    average="macro",
    zero_division=0
)

f1_macro = f1_score(
    y_test, y_pred,
    average="macro",
    zero_division=0
)

f1_weighted = f1_score(
    y_test, y_pred,
    average="weighted",
    zero_division=0
)

balanced = balanced_accuracy_score(y_test, y_pred)

# Menampilkan hasil evaluasi
print("\n===== HASIL EVALUASI =====")
print("Accuracy :", round(akurasi, 4))
print("Precision Macro :", round(presisi, 4))
print("Recall Macro :", round(recall, 4))
print("F1-Score Macro :", round(f1_macro, 4))
print("F1-Score Weighted :", round(f1_weighted, 4))
print("Balanced Accuracy :", round(balanced, 4))

print("\nWaktu pelatihan :", round(waktu_latih, 2), "detik")
print("Waktu prediksi :", round(waktu_prediksi, 2), "detik")

# Menyimpan laporan evaluasi per spesies
laporan = classification_report(
    y_test,
    y_pred,
    output_dict=True,
    zero_division=0
)

df_laporan = pd.DataFrame(laporan).transpose()
df_laporan.to_csv("Hasil/laporan_klasifikasi.csv")

# Menyimpan confusion matrix
daftar_spesies = sorted(y_train.unique())

cm = confusion_matrix(
    y_test,
    y_pred,
    labels=daftar_spesies
)

df_cm = pd.DataFrame(
    cm,
    index=daftar_spesies,
    columns=daftar_spesies
)

df_cm.to_csv("Hasil/confusion_matrix.csv")

# Menyimpan hasil prediksi
hasil_prediksi = pd.DataFrame({
    "spesies_asli": y_test.values,
    "spesies_prediksi": y_pred
})

hasil_prediksi.to_csv(
    "Hasil/prediksi_final_knn.csv",
    index=False
)

# Menyimpan model final
joblib.dump(
    model,
    "Hasil/model_knn_final.pkl"
)

print("\n===== FILE HASIL =====")
print("Model : Hasil/model_knn_final.pkl")
print("Laporan : Hasil/laporan_klasifikasi.csv")
print("Confusion matrix : Hasil/confusion_matrix.csv")
print("Prediksi : Hasil/prediksi_final_knn.csv")

print("\nEvaluasi akhir selesai.")
