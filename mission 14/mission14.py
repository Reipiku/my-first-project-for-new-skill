import pandas as pd
df = pd.read_csv('./transaksi.csv')
df["total"] = df["harga"] * df["jumlah"]
print(df.sort_values("total", ascending=False))
print(df["total"].sum())
print("Transaksi total tertinggi:", df["total"].max())
print("Transaksi total terendah:", df["total"].min())
print("Median transaksi total:", df["total"].median())
print("Standar deviasi transaksi total:", df["total"].std())

#Eksplorasi: cari transaksi total tertinggi dan terendah, cari fungsi median dan standar deviasi sendiri
#Lolos: kolom baru berhasil dibuat, bisa urutkan dan agregasi data sendiri