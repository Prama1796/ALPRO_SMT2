#jawaban no 1

def penjumlahan(x):
    bilangan = 7
    return x + 7

print(penjumlahan(4))
print(bilangan)  # Error!

#jawaban no 2

bilangan = 2
def perkalian_bilangan(x):
    return x * bilangan

print(perkalian_bilangan(7))

#jawaban no 3

# Contoh 3
def perkalian_bilangan(x):
    bilangan = 7
    return x * bilangan

bilangan = 3
print(perkalian_bilangan(7))  # Output: 49

#jawaban no 4

bilangan = 2
print(bilangan)

def return_bilangan():
    global bilangan
    bilangan = 5
    return bilangan

print(return_bilangan())
print(bilangan)

#jawaban no 5

def hitung_imt(berat, tinggi):
    imt = berat / (tinggi * tinggi)
    return imt

berat = float(input("Masukkan berat badan (kg): "))
tinggi = float(input("Masukkan tinggi badan (m): "))

index_massa_tubuh = hitung_imt(berat, tinggi)
kategori = ["Normal", "Gemuk", "Obesitas"]

if index_massa_tubuh <= 25.0:
    print("Index massa tubuh anda adalah", index_massa_tubuh, "termasuk kategori", kategori[0])
elif index_massa_tubuh <= 27.0:
    print("Index massa tubuh anda adalah", index_massa_tubuh, "termasuk kategori", kategori[1])
else:
    print("Index massa tubuh anda adalah", index_massa_tubuh, "termasuk kategori", kategori[2], ". Anda harus diet!")

#jawaban no 6

def cek_segitiga(a, b, c):
    if a + b <= c:
        return False
    if b + c <= a:
        return False
    if c + a <= b:
        return False
    return True

print(cek_segitiga(1, 1, 1))
print(cek_segitiga(1, 1, 3))

#jawaban no 7

def cek_segitiga(a, b, c):
    if a + b <= c or b + c <= a or c + a <= b:
        return False
    return True

print(cek_segitiga(1, 1, 1))
print(cek_segitiga(1, 1, 3))

#jawaban no 8

def cek_segitiga(a, b, c):
    return a + b > c and b + c > a and c + a > b

print(cek_segitiga(1, 1, 1))
print(cek_segitiga(1, 1, 3))

#jawaban no 9

def faktorial(n):
    if n < 0:
        return None
    if n < 2:
        return 1

    hasil = 1
    for i in range(2, n + 1):
        hasil *= i
    return hasil

n = int(input("Masukkan nilai yang ingin di faktorial: "))
print(n, "! =", faktorial(n))

#jawaban no 10

def fibonacci(n):
    if n < 1:
        return None
    if n < 3:
        return 1

    elem_1 = elem_2 = 1
    hasil_jumlah = 0
    for i in range(2, n):
        hasil_jumlah = elem_1 + elem_2  # Proses jumlah
        elem_1 = elem_2                 # Tukar elemen
        elem_2 = hasil_jumlah
    return hasil_jumlah

for i in range(1, 10):
    print(i, "->", fibonacci(i))

#jawaban no 11

def faktorial(n):
    if n < 0:
        return None
    if n < 2:
        return 1
    return n * faktorial(n - 1)

n = int(input("Masukkan nilai yang ingin di faktorial: "))
print(n, "! =", faktorial(n))

#jawaban no 12

def fibonacci(n):
    if n < 1:
        return None
    if n < 3:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)

for i in range(1, 10):
    print(i, "->", fibonacci(i))



