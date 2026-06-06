#jawaban no 1

def selamat_ulang_tahun(harapan=True):
    print("Tiga...")
    print("Dua...")
    print("Satu...")
    if not harapan:
        return
    print("Selamat Ulang Tahun")

selamat_ulang_tahun()

#jawaban no 2

def selamat_ulang_tahun(harapan=False):
    print("Tiga...")
    print("Dua...")
    print("Satu...")
    if not harapan:
        return
    print("Selamat Ulang Tahun")

selamat_ulang_tahun(False)

#jawaban no 3

def fungsi_malas():
    return 123

x = fungsi_malas()
print("Hasil dari fungsi malas adalah ", x)

#jawaban no 4

def fungsi_malas():
    print("aku lagi mode malas")
    return 123

print("Mata kuliah ini seru banget!")
fungsi_malas()
print("Mata kuliah ini boring banget...")

#jawaban no 5

def fungsi_aneh(n):
    if(n % 2 == 0):
        return True

print(fungsi_aneh(12))
print(fungsi_aneh(13))

#jawaban no 6

def penjumlahan_list(lst):
    s = 0
    for elemen in lst:
        s += elemen
    return s

print(penjumlahan_list([10, 13, 15]))

#jawaban no 7

def penjumlahan_list(lst):
    s = 0
    for elemen in lst:
        s += elemen
    return s

print(penjumlahan_list(7))

#jawaban no 8

def fungsi_list_aneh(n):
    list_aneh = []
    for i in range(0, n):
        list_aneh.insert(0, i)
    return list_aneh

print(fungsi_list_aneh(5))

#jawaban no 9

def tahun_kabisat(tahun):
    if (tahun % 4 == 0 and tahun % 100 != 0) or (tahun % 400 == 0):
        return True
    else:
        return False

data_uji = [1900, 2000, 2016, 1987]
data_hasil = [False, True, True, False]

for i in range(len(data_uji)):
    th = data_uji[i]
    print(th, "->", end="")
    hasil = tahun_kabisat(th)
    if hasil == data_hasil[i]:
        print("Ok")
    else:
        print("Gagal")

#jawaban no 10

def tahun_kabisat(tahun):
    if (tahun % 4 == 0 and tahun % 100 != 0) or (tahun % 400 == 0):
        return True
    else:
        return False

def hari_didalam_bulan(tahun, bulan):
    if bulan in [1,3,5,7,8,10,12]:
        return 31
    elif bulan in [4,6,9,11]:
        return 30
    elif bulan == 2:
        if tahun_kabisat(tahun):
            return 29
        else:
            return 28

data_uji = [1900, 2000, 2016, 1987]
data_bulan = [2, 2, 1, 11]
data_hasil = [28, 29, 31, 30]

for i in range(len(data_uji)):
    thn = data_uji[i]
    bln = data_bulan[i]
    print(thn, bln, "->", end="")
    hasil = hari_didalam_bulan(thn, bln)
    if hasil == data_hasil[i]:
        print("Ok")
    else:
        print("Gagal")

#jawaban no 11

def tahun_kabisat(tahun):
    if (tahun % 4 == 0 and tahun % 100 != 0) or (tahun % 400 == 0):
        return True
    else:
        return False

def hari_didalam_bulan(tahun, bulan):
    if bulan in [1,3,5,7,8,10,12]:
        return 31
    elif bulan in [4,6,9,11]:
        return 30
    elif bulan == 2:
        if tahun_kabisat(tahun):
            return 29
        else:
            return 28

def hari_pada_tahun(tahun, bulan, hari):
    # Validasi bulan
    if bulan < 1 or bulan > 12:
        return None
    # Validasi hari
    max_hari = hari_didalam_bulan(tahun, bulan)
    if hari < 1 or hari > max_hari:
        return None
    # Hitung total hari dalam tahun
    total = 0
    for b in range(1, bulan):
        total += hari_didalam_bulan(tahun, b)
    total += hari
    return total

print(hari_pada_tahun(2000, 12, 31))

#jawaban no 12

def cek_prima(bilangan):
    if bilangan < 2:
        return False
    for i in range(2, int(bilangan**0.5)+1):
        if bilangan % i == 0:
            return False
    return True

for i in range(1, 20):
    if cek_prima(i + 1):
        print(i + 1, end=" ")
print()

#jawaban no 13

def cek_prima(bilangan):
    if bilangan < 2:
        return False
    for i in range(2, int(bilangan**0.5)+1):
        if bilangan % i == 0:
            return False
    return True

for i in range(1, 20):
    if cek_prima(i + 1):
        print(i + 1, end=" ")
print()

#jawaban no 14

def Liter100km_ke_mpg(liter):
    mil = 100 * 1000 / 1609.344
    galon = liter / 3.785411784
    return mil / galon

def mpg_ke_Liter100km(mpg):
    km100 = 100
    liter = (km100 * 1000 / 1609.344) / mpg
    liter_per_100km = liter * 3.785411784
    return liter_per_100km

print(Liter100km_ke_mpg(3.9))
print(Liter100km_ke_mpg(7.5))
print(Liter100km_ke_mpg(10.))
print(mpg_ke_Liter100km(60.3))
print(mpg_ke_Liter100km(31.4))
print(mpg_ke_Liter100km(23.5))
