#Nama : Usman Hadi Kusuma
#Nim : 22615104
#Prodi : Sistem Dan Teknologi Informasi
#Kelas : C

antrean = ["Ditra", "Afgan", "Vannesa"]
nama_baru = "Dinda"
nama_prioritas = "Eko"

antrean.append(nama_baru)
antrean.insert(0, nama_prioritas)
dilayani = antrean.pop(0)

print("Dilayani        :", dilayani)
print("Sisa antrean    :", antrean)
print("Jumlah tersisa  :", len(antrean))
print("Dua terdepan    :", antrean[:2])