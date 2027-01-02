import pandas as pd
jan = pd.read_csv("mission 15/transaksi_jan.csv")
feb = pd.read_csv("mission 15/transaksi_feb.csv")
gabungan = pd.concat([jan, feb], ignore_index=True)
print(gabungan.shape)
print(gabungan.head())
print(gabungan.tail())
print(gabungan.describe())
print(pd.merge(jan, feb, on='item'))
print(pd.concat([jan, feb], axis=1))

#Eksplorasi: coba merge() dua tabel beda pakai kolom kunci yang sama, cari beda concat dan merge
#Lolos: data tergabung benar, bisa jelasin kapan pakai concat vs merge