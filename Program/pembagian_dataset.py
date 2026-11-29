
import pandas as pd
from sklearn.model_selection import train_test_split

file_input = "Dataset/fitur_5mer.csv"

file_train = "Dataset/data_train.csv"
file_test = "Dataset/data_test.csv"

# Membaca dataset fitur 5-mer
df = pd.read_csv(file_input)

# Memisahkan fitur dan label
X = df.drop(columns=["spesies"])
y = df["spesies"]

# Membagi dataset dengan perbandingan 80:20
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Menggabungkan kembali fitur dan label
data_train = X_train.copy()
data_train.insert(0, "spesies", y_train)

data_test = X_test.copy()
data_test.insert(0, "spesies", y_test)

# Menyimpan hasil pembagian
data_train.to_csv(file_train, index=False)
data_test.to_csv(file_test, index=False)

print("===== PEMBAGIAN DATASET SELESAI =====")

print("Total data awal :", len(df))
print("Jumlah data latih :", len(data_train))
print("Jumlah data uji :", len(data_test))

print("\nJumlah spesies data latih :", y_train.nunique())
print("Jumlah spesies data uji :", y_test.nunique())

print("\nFile data latih :", file_train)
print("File data uji :", file_test)

print("\n===== VALIDASI PEMBAGIAN =====")
print(
    "Seluruh spesies terdapat pada data latih:",
    set(y_train.unique()) == set(y.unique())
)

print(
    "Seluruh spesies terdapat pada data uji:",
    set(y_test.unique()) == set(y.unique())
)
