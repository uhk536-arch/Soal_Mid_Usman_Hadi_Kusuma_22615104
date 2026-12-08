#Nama : Usman Hadi Kusuma
#Nim : 22615104
#Prodi : Sistem Dan Teknologi Informasi
#Kelas : C

nama_awal = ["Ditra", "Afgan", "Vannesa"]
nama_tambahan = "Dinda"

with open("peserta_praktikum.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(nama_awal) + "\n")

with open("peserta_praktikum.txt", "a", encoding="utf-8") as f:
    f.write(nama_tambahan + "\n")

with open("peserta_praktikum.txt", "r", encoding="utf-8") as f:
    isi = f.read()

print(isi)