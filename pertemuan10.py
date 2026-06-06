#jawaban no 1

# Contoh list comprehension
pangkat = [x ** 2 for x in range(10)]
print("Pangkat kuadrat 0-9:", pangkat)

dua_pangkat = [2 ** i for i in range(8)]
print("Dua pangkat 0-7:", dua_pangkat)

ganjil = [x for x in pangkat if x % 2 != 0]
print("Bilangan ganjil dari pangkat:", ganjil)

# Baris papan catur dengan list comprehension
pion_putih = "♙"
baris = [pion_putih for i in range(8)]
print("Baris pion putih:", baris)

#jawaban no 2

# Membuat papan catur kosong (array 2 dimensi)
KOSONG = "."
papan_catur = [[KOSONG for i in range(8)] for j in range(8)]

# Menempatkan benteng
Benteng = "♜"
Kuda    = "♞"

papan_catur[0][0] = Benteng
papan_catur[0][7] = Benteng
papan_catur[7][0] = Benteng
papan_catur[7][7] = Benteng

# Menempatkan kuda
papan_catur[4][2] = Kuda

# Tampilkan papan
print("  A B C D E F G H")
for i, baris in enumerate(papan_catur):
    print(8 - i, " ".join(baris))

#jawaban no 3

# List 3 dimensi: hotel dengan 3 gedung, 15 lantai, 20 kamar
kamar = [[[False for k in range(20)] for l in range(15)] for g in range(3)]

# Pengantin baru masuk gedung 2, lantai 10, kamar 14
kamar[1][9][13] = True

# Tamu keluar dari kamar no. 2 di lantai 5 gedung 1
kamar[0][4][1] = False

# Hitung kamar kosong di gedung 3 lantai 15
tersedia = 0
for no_kamar in range(20):
    if not kamar[2][14][no_kamar]:
        tersedia += 1

print("Gedung 2, Lantai 10, Kamar 14 terisi:", kamar[1][9][13])
print("Gedung 1, Lantai 5, Kamar 2 terisi:", kamar[0][4][1])
print("Kamar tersedia di Gedung 3 Lantai 15:", tersedia)

#jawaban no 4

# Fungsi dengan positional argument
def perkenalan(nama_depan, nama_belakang):
    print("Halo, nama saya adalah", nama_depan, nama_belakang)

perkenalan("Baek", "Hyunwoo")
perkenalan("Hong", "Hein")

# Keyword argument passing
perkenalan(nama_depan="Baek", nama_belakang="Hyunwoo")
perkenalan(nama_belakang="Hong", nama_depan="Hein")

# Pre-define argumen (default parameter)
def nama(nama_depan, nama_belakang="Hong"):
    print(nama_depan, nama_belakang)

nama("Hein")
nama("Soobin", "Baek")

# Shadowing
def pesan(angka):
    print("Masukkan sebuah angka:", angka)

angka = 123
pesan(5)
print(angka)  # variabel luar tidak berubah

#jawaban no 5

# List comprehension: bilangan genap dari 1-10, dikali 3
hasil = [x * 3 for x in range(1, 11) if x % 2 == 0]
print(hasil)

#jawaban no 6

# Array 2 dimensi 3x3 berisi angka 1 sampai 9
angka = 1
matrix = []
for i in range(3):
    baris = []
    for j in range(3):
        baris.append(angka)
        angka += 1
    matrix.append(baris)

# Tampilkan isi array
for baris in matrix:
    print(baris)

#jawaban no 7

# Flatten list multidimensi
data = [[2, 4], [6, 8], [10, 12]]

# Menggunakan list comprehension untuk flatten
hasil = [elemen for sublist in data for elemen in sublist]
print(hasil)

#jawaban no 8

# Fungsi menghitung luas persegi panjang
def luas_persegi_panjang(panjang, lebar):
    luas = panjang * lebar
    print("Luas persegi panjang:", luas)

# Memanggil fungsi dengan panjang=8 dan lebar=5
luas_persegi_panjang(8, 5)