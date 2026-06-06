#jawaban no 1

# 1. Comparison Operator
a = 10
b = 5
print(a == b)
print(a != b)
print(a > b)
print(a < b)
print(a >= b)
print(a <= b)

#jawaban no 2

# 2. Kuis 11
n = int(input("Masukkan nilai n: "))
if n < 100:
    print(False)
elif n > 100:
    print(True)

#jawaban no 3

# 3. Conditional statement: if tunggal
nilai = 80
if nilai >= 75:
    print("Anda Lulus")

#jawaban no 4

# 4. Conditional statement: Rangkaian if
nilai = 85
if nilai >= 90:
    print("Nilai A")
if nilai >= 80:
    print("Nilai B")
if nilai >= 70:
    print("Nilai C")

#jawaban no 5

# 5. Conditional statement: if-else
nilai = 60
if nilai >= 75:
    print("Lulus")
else:
    print("Tidak Lulus")

#jawaban no 6

# 6. Conditional statement: if-elif-else
nilai = 85
if nilai >= 90:
    print("Grade A")
elif nilai >= 80:
    print("Grade B")
elif nilai >= 70:
    print("Grade C")
else:
    print("Grade D")

#jawaban no 7

# 7. Membandingkan 2 angka input
a = int(input("Masukkan angka pertama: "))
b = int(input("Masukkan angka kedua: "))
if a > b:
    print("Angka pertama lebih besar")
elif a < b:
    print("Angka kedua lebih besar")
else:
    print("Kedua angka sama")

#jawaban no 8

# 8. Kuis 12
angka1 = int(input("Masukkan angka pertama: "))
angka2 = int(input("Masukkan angka kedua: "))
angka3 = int(input("Masukkan angka ketiga: "))
if angka1 >= angka2 and angka1 >= angka3:
    terbesar = angka1
elif angka2 >= angka1 and angka2 >= angka3:
    terbesar = angka2
else:
    terbesar = angka3
print("Angka terbesar adalah:", terbesar)

#jawaban no 9

# 9. Fungsi max()
a = 10
b = 25
c = 15
print(max(a, b, c))

#jawaban no 10

# 10. Kuis 13
pendapatan = float(input("Masukkan pendapatan bulanan Anda: "))
pajak = 0
pendapatan_tahun = pendapatan * 12
if pendapatan_tahun <= 60000000:
    pajak = pendapatan_tahun * 0.05
elif pendapatan_tahun <= 250000000:
    pajak = pendapatan_tahun * 0.15
elif pendapatan_tahun <= 500000000:
    pajak = pendapatan_tahun * 0.25
else:
    pajak = pendapatan_tahun * 0.30
print("Pajak penghasilan yang harus anda bayar adalah", pajak, "rupiah")