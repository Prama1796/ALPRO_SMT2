#jawaban no 1

# 1. Indexing list
buah = ["apel", "jeruk", "mangga", "pisang"]
print(buah[0])
print(buah[2])

#jawaban no 2

# 2. Mengakses isi list
hewan = ["kucing", "anjing", "kelinci"]
for h in hewan:
    print("Hewan:", h)

#jawaban no 3

# 3. Fungsi len()
angka = [10, 20, 30, 40, 50]
print(len(angka))

#jawaban no 4

# 4. Menghapus elemen dari list
warna = ["merah", "biru", "hijau"]
warna.remove("biru")
print(warna)

#jawaban no 5

# 5. Negative index
data = ["A", "B", "C", "D"]
print(data[-1])
print(data[-2])

#jawaban no 6

# 6. Kuis 19
topi_list = [1, 2, 3, 4, 5]
topi_list[len(topi_list)//2] = int(input("Masukkan angka pengganti: "))
topi_list.pop()
print("Panjang list:", len(topi_list))
print(topi_list)

#jawaban no 7

# 7. Contoh 1 append() dan insert()
angka = [1, 2, 3]
angka.append(4)
angka.insert(1, 10)
print(angka)

#jawaban no 8

# 8. Contoh 2 - Code1
data = [5, 7, 9]
data.append(11)
data.insert(2, 100)
print(data)

#jawaban no 9

# 9. Contoh 2 - Code2
buah = ["apel", "mangga", "jeruk"]
buah.append("pisang")
buah.insert(0, "anggur")
print(buah)

#jawaban no 10

# 10. Menggunakan list - Code1
mahasiswa = ["Andi", "Budi", "Citra"]
mahasiswa.append("Dedi")
mahasiswa.insert(1, "Siti")
print("Daftar mahasiswa:")
print(mahasiswa)

#jawaban no 11

# 11. Menggunakan list - Code2
barang = ["Buku", "Pulpen", "Penghapus"]
barang.append("Penggaris")
barang.insert(1, "Pensil")
print("Daftar barang:")
print(barang)

#jawaban no 12

# 12. List in action 2
my_list = []
for i in range(1, 6):
    my_list.append(i)
my_list.insert(2, 100)
print(my_list)

#jawaban no 13

# 13. Kuis 20
exo = []
print("Langkah 1:", exo)

exo.append("Suho")
exo.append("Kai")
exo.append("Chanyeol")
exo.append("Sehun")
print("Langkah 2:", exo)

anggota_baru = ["DO", "Baekhyun", "Kris", "Lay", "Luhan", "Tao", "Chen"]
for anggota in anggota_baru:
    exo.append(anggota)
print("Langkah 3:", exo)

exo.remove("Kris")
exo.remove("Luhan")
exo.remove("Tao")
print("Langkah 4:", exo)

exo.insert(-3, "Xiumin")
print("Langkah 5:", exo)

print("Jumlah anggota exo:", len(exo))

