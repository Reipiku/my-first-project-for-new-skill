# mission 13 untuk perkenalan fungsi Pandas dalam Pyhton
Panda merupakan salah satu library atau sintaks yang dikhususkan untuk mempercepat pemorsesan data dalam bentuk angka dalam python, mirip sebagaimana excel sebagai program. hanya saja, Pandas (panel data) berfungsi untuk mengelola data angka dengan tuntutan yang lebih besar, banyak, cepat dan lebih efisien dibandingkan excel.
dalam penggunaannya, panda 'diaktifkan' dengan cara [import pandas as pd].
panda memiliki dua struktur data, ada series yaitu 'nama' dari baris data dan dataframe, yaitu keseluruhan isi daripada baris dan kolom data yang ada (like spreadsheet).
dalam mission 13 ini, saya memiliki misi untuk menggunakan panda agar membaca data dari transaksi.csv
pertama menyiapkan file transaksi.csv, yaitu file comma-separated value yang dimana berisi data angka untuk jumlah dan harga serta nama untuk item. .csv sendiri membentuk isi data mentah yang dipisahkan oleh ',' sebagai garis pemisah antara data mirip tabel ketika di print().
begitu sudah terbentuk, maka akan dipanggil file .csv tersebut ke dalam panda dengan [df = pd.read_csv("transaksi.csv")] sebagai bentuk "panda, baca file bentuk .csv yang ada sebagai transaksi.cvs only yah. emuach"
print(df.head()) kemudian ditulis sebagai bacaan baris data pertama untuk mengecek isi tabel
print(df["harga"]) ditulis sebagai perintah untuk menampilkan baris bernama 'harga' dan isi kolomnya
print("jumlah:", df["jumlah"]) ditulis untuk mengambil kolom data dari baris bernama "jumlah"
print("ukuran:", df.shape) ditulis untuk membentuk tabel data dengan kesesuaian jumlah_kolom dan jumlah_baris
print(len(df)) ditulis untuk menampilkan banyaknya list masing-masing. dalam kasus transaksi.csv yang saya buat, jumlah kolom dan baris data sama-sama berjumlah 3 
print(df.shape[0]) fungsinya sama seperti penjelasan df.shape, tetapi perbedaan [0] berfungsi sebagai perintah yang artinya "cuman mau jumlah_baris aja yah". karena jika df.shape[1] berarti mengambil jumlah_kolom.
print(df[["harga", "item"]]) ditulis untuk menampilkan data frame dari list bernama 'harga' dan 'item' dari file transaksi.csv
print(df[df["harga"] > 10000]) ditulis untuk fungsi filter "jika ada data frame dengan data di list harga lebih besar dari 10000 maka true dan tampilkan