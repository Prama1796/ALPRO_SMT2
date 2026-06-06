#jawaban no 1

# 1. Membuat tuple dan tampilkan
buah = ("apel", "jeruk", "mangga", "pisang")
print("Isi tuple:", buah)

#jawaban no 2

# 2. Menggunakan tuple
hewan = ("kucing", "anjing", "kelinci")
print("Hewan pertama:", hewan[0])
print("Hewan kedua:", hewan[1])
print("Hewan ketiga:", hewan[2])

#jawaban no 3

# 3. Memodifikasi tuple
data = ("A", "B", "C")
data_list = list(data)
data_list[1] = "D"
data = tuple(data_list)
print("Tuple baru:", data)

#jawaban no 4

# 4. Menggunakan tuple dengan len(), +, *, in dan not in
tuple1 = (1, 2, 3)
tuple2 = (4, 5)
print("Jumlah elemen:", len(tuple1))
gabung = tuple1 + tuple2
print("Gabungan tuple:", gabung)
ulang = tuple1 * 2
print("Perkalian tuple:", ulang)
print("Apakah 2 ada?", 2 in tuple1)
print("Apakah 6 tidak ada?", 6 not in tuple1)

#jawaban no 5

# 5. Penugasan simultan pada tuple
a, b = 10, 20
print("Sebelum tukar:")
print("a =", a)
print("b =", b)
a, b = b, a
print("Sesudah tukar:")
print("a =", a)
print("b =", b)

#jawaban no 6

# 6. Membuat dictionary dan tampilkan
mahasiswa = {
    "nama": "Budi",
    "umur": 20,
    "jurusan": "Informatika"
}
print("Data mahasiswa:", mahasiswa)

#jawaban no 7

# 7. Mengakses isi dictionary
mahasiswa = {
    "nama": "Andi",
    "umur": 21,
    "jurusan": "Teknik"
}
print("Nama:", mahasiswa["nama"])
print("Umur:", mahasiswa["umur"])

#jawaban no 8

# 8. Method keys()
data = {
    "nama": "Ani",
    "umur": 22,
    "kota": "Bandung"
}
print("Keys:", data.keys())

#jawaban no 9

# 9. Method values()
data = {
    "nama": "Ani",
    "umur": 22,
    "kota": "Bandung"
}
print("Values:", data.values())

#jawaban no 10

# 10. Method items()
data = {
    "nama": "Budi",
    "umur": 23
}
print("Items:", data.items())

#jawaban no 11

# 11. Method update()
data = {
    "nama": "Budi",
    "umur": 23
}
data.update({"kota": "Jakarta"})
print(data)

#jawaban no 12

# 12. Method popitem()
data = {
    "nama": "Budi",
    "umur": 23,
    "kota": "Jakarta"
}
data.popitem()
print(data)

#jawaban no 13

# 13. Modifikasi dictionary
data = {
    "nama": "Budi",
    "umur": 23
}
data["umur"] = 25
data["kota"] = "Surabaya"
print(data)

#jawaban no 14

# 14. Menangani exception
try:
    angka = int(input("Masukkan angka: "))
    print("Angka:", angka)
except:
    print("Terjadi kesalahan input!")

#jawaban no 15

# 15. Menangani multiple exception
try:
    a = int(input("Masukkan angka pertama: "))
    b = int(input("Masukkan angka kedua: "))
    hasil = a / b
    print("Hasil:", hasil)
except ValueError:
    print("Input harus angka!")
except ZeroDivisionError:
    print("Tidak boleh membagi dengan nol!")
except:
    print("Terjadi kesalahan lain!")
