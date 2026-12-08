#Nama : Usman Hadi Kusuma
#Nim : 22615104
#Prodi : Sistem Dan Teknologi Informasi
#Kelas : C

produk = ("Paket Kabel", 25000)
jumlah = 5

nama, harga = produk
subtotal = harga * jumlah

if subtotal >= 150000:
    diskon = 0.10 * subtotal
else:
    diskon = 0

bayar = subtotal - diskon

print(f"{'Nama paket':<10} : {nama}")
print(f"{'Jumlah':<10} : {jumlah:>12}")
print(f"{'Harga':<10} : {harga:>12.2f}")
print(f"{'Subtotal':<10} : {subtotal:>12.2f}")
print(f"{'Diskon':<10} : {diskon:>12.2f}")
print(f"{'Bayar':<10} : {bayar:>12.2f}")