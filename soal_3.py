#Nama : Usman Hadi Kusuma
#Nim : 22615104
#Prodi : Sistem Dan Teknologi Informasi
#Kelas : C

data = [("Ditra", 80, 90), ("Afgan", 75, 85), ("Vannesa", 90, 88)]
# data uji B: [("Dinda", 100, 90), ("Eko", 60, 70), ("Fani", 85, 75)]

total = 0
print(f"{'Nama':<10}{'Tugas':>8}{'Kuis':>8}{'Akhir':>8}")

for nama, tugas, kuis in data:
    akhir = 0.60 * tugas + 0.40 * kuis
    total += akhir
    print(f"{nama:<10}{tugas:>8.2f}{kuis:>8.2f}{akhir:>8.2f}")

rata = total / len(data)
print(f"{'Rata-rata kelas':<26}{rata:>8.2f}")