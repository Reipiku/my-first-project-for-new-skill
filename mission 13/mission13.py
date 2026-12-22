import pandas as pd
df = pd.read_csv("transaksi.csv")
print(df.head())
print(df["harga"])
print("jumlah:", df["jumlah"])
print("ukuran:", df.shape)

print(len(df)) 
print(df.shape[0])
print(df[["harga", "item"]])
print(df[df["harga"] > 10000])

 