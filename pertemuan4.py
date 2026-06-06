#jawaban no 1

nama = input("Masukkan nama Anda: ")
print("Nama Anda adalah:", nama)

#jawaban no 2

umur = input("Masukkan umur Anda: ")
print("Umur Anda adalah", umur, "tahun")

#jawanan no 3

umur = input("Masukkan umur Anda: ")
print(umur)
print(type(umur))

#jawaban no 4

angka = float(input("Masukkan angka desimal: "))
print(angka)
print(type(angka))

#jawaban no 5

a = float(input("Masukkan sisi a: "))
b = float(input("Masukkan sisi b: "))

hypo = (a**2 + b**2) ** 0.5
print("Sisi miring adalah:", hypo)

#jawaban no 6

a = float(input("Masukkan sisi a: "))
b = float(input("Masukkan sisi b: "))

print("Sisi miring adalah:", (a**2 + b**2) ** 0.5)

#jawaban no 7

nama_depan = "Prama"
nama_belakang = "Muzakki"

print(nama_depan + " " + nama_belakang)

#jawaban no 8

print("Python " * 3)

#jawaban no 9

angka = 100
print("Nilai saya adalah " + str(angka))

#jawaban no 10

x = 10
y = 10.5
z = "Python"

print(type(x))
print(type(y))
print(type(z))

#jawaban no 11

# Membuat 2 input untuk menerima nilai dari user
a = float(input("Masukkan nilai a: "))
b = float(input("Masukkan nilai b: "))

# Operasi perhitungan
penjumlahan = a + b
pengurangan = a - b
pembagian = a / b
perkalian = a * b

# Menampilkan hasil
print("Hasil penjumlahan:", penjumlahan)
print("Hasil pengurangan:", pengurangan)
print("Hasil pembagian:", pembagian)
print("Hasil perkalian:", perkalian)

# Menampilkan kalimat penutup
print("Selamat kamu sudah pintar matematika")

#jawaban no 12

# Input nilai x
x = float(input("Masukkan nilai x: "))

# Menghitung persamaan
y = 1.0 / (x + 1.0 / (x + 1.0 / (x + 1.0 / x)))

# Menampilkan hasil
print("Nilai y =", y)

#jawaban no 13

jam = int(input("Waktu mulai (jam): "))
menit = int(input("Waktu mulai (menit): "))
durasi = int(input("Durasi Acara (menit): "))

# Tambahkan durasi ke menit
menit += durasi

# Hitung tambahan jam dari menit yang melebihi 60
jam += menit // 60

# Sisa menit setelah dikonversi ke jam
menit = menit % 60

# Jika jam melebihi 24, kembali ke 0 (format 24 jam)
jam = jam % 24

print(f"Acara berakhir pukul {jam:02d}:{menit:02d}")
