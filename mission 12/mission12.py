#Budget planner otomatis 
#mission = Eksplorasi: 
# tambah kategori pengeluaran baru, bikin peringatan 
# otomatis kalau sisa budget di bawah 10% dari pemasukan 
# Lolos:budget terhitung benar, peringatan otomatis berfungsi

pemasukan = 10000000
pengeluaran = {
    "sewa": 2000000, "gaji": 4000000,
    "operasional": 1500000, 
    "uang makan" : 1000000,
    "parkir" : 500000
    }
total_pengeluaran = sum(pengeluaran.values())
sisa = pemasukan - total_pengeluaran
print(f"Sisa budget: Rp{sisa}")
def peringatan_budget(sisa, pemasukan):
    if sisa < (pemasukan * 0.2):
        print("peringatan: sisa budget di bawah 20% dari pemasukan!")
    else:
        print("sisa budget masih aman.")
peringatan_budget(sisa, pemasukan)