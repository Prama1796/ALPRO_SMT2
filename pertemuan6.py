#jawaban nomer 1
i = 1
while i <= 5:
    print("Perulangan ke-", i)
    i += 1

#jawaban nomer 2
i = 10
while i >= 1:
    print(i)
    i -= 1

#jawaban nomer 3
i = 1
while i <= 10:
    if i % 2 == 0:
        print(i, "adalah angka genap")
    else:
        print(i, "adalah angka ganjil")
    i += 1

#jawaban nomer 4
secret_number = 17

print("""
+======================================+
| Selamat datang di game saya, muggle! |
| masukkan suatu angka dan tebak       |
| angka berapa yang saya pilih         |
| untuk kamu.                          |
| Jadi, berapa angka rahasianya?       |
+======================================+
""")

guess = 0

while guess != secret_number:
    guess = int(input("Masukkan angka tebakanmu: "))
    
    if guess != secret_number:
        print("hahaha! kamu nyangkut deh di Loop saya")
    else:
        print("Selamat, Muggle! kamu bebas sekarang!")

#jawaban nomer 5
a = 5
b = 3
c = 8
d = 2
e = 7

data = [a,b,c,d,e]

for nilai in data:
    print("Nilai:", nilai)

#jawaban nomer 6
hasil = 1

for i in range(5):
    hasil = hasil * 2

print("Hasil =", hasil)

#jawaban nomer 7
for i in range(1,10):

    if i == 5:
        break

    if i % 2 == 0:
        continue

    print(i)

#jawaban nomer 8
secret_number = 17

print("""
+======================================+
| Selamat datang di game saya, muggle! |
| masukkan suatu angka dan tebak       |
| angka berapa yang saya pilih         |
| untuk kamu.                          |
| Jadi, berapa angka rahasianya?       |
+======================================+
""")

while True:
    guess = int(input("Masukkan angka tebakanmu: "))
    
    if guess == secret_number:
        print("Selamat, Muggle! kamu bebas sekarang!")
        break
    else:
        print("hahaha! kamu nyangkut deh di Loop saya")

#jawaban nomer 9
# meminta user memasukkan suatu kata
user_word = input("Masukkan sebuah kata: ")

# mengubah kata menjadi huruf kapital
user_word = user_word.upper()

# melakukan perulangan untuk setiap huruf
for kata in user_word:
    
    # percabangan untuk huruf vokal
    if kata == "A":
        continue
    elif kata == "I":
        continue
    elif kata == "U":
        continue
    elif kata == "E":
        continue
    elif kata == "O":
        continue
    else:
        # menampilkan huruf konsonan yang tidak termakan
        print(kata)

#jawaban nomer 10
i = 1

while i <= 3:
    print(i)
    i += 1
else:
    print("Perulangan selesai")

#jawaban nomer 11
for i in range(3):
    print(i)
else:
    print("Loop selesai")

#jawaban nomer 12
a = 10
b = 5

print(a > b and b < 10)
print(a < b or b < 10)
print(not(a < b))

#jawaban nomer 13
a = 5
b = 3

print(a & b)
print(a | b)
print(a ^ b)

#jawaban nomer 14
a = 8

print(a << 1)
print(a >> 1)

#jawaban nomer 15
x = 4
y = 1

a = x & y
b = x | y
c = ~x
d = x ^ 5
e = x >> 2
f = x << 2

print(a, b, c, d, e, f)