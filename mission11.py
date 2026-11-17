
item_invoice = [
    {"nama": "Jasa Desain", "qty": 1, "harga": 500000},
    {"nama" : "jasa konsultasi", "qty" : 2, "harga" : 300000}
]
def cetak_invoice(items, persen_pajak, persen_diskon):
    total = 0
    for i in items:
        subtotal = i["qty"] * i["harga"]
        total += subtotal
        print(f"{i['nama']} x{i['qty']} = Rp{subtotal}")
    pajak = (total * persen_pajak) / 100
    diskon = (total * persen_diskon) / 100
    print(f"Total: Rp{total}")
    print(f"Pajak ({persen_pajak}%): Rp{pajak}")
    print(f"Diskon ({persen_diskon}%): Rp{diskon}")
    print(f"Total Akhir: Rp{total + pajak - diskon}")
cetak_invoice(item_invoice, 10, 5)
