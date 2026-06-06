#jawaban no 1
my_list = [8, 10, 6, 2, 4]
swapped = True

while swapped:
    swapped = False
    for i in range(len(my_list) - 1):
        if my_list[i] > my_list[i + 1]:
            swapped = True
            my_list[i], my_list[i + 1] = my_list[i + 1], my_list[i]

print(my_list)

#jawaban no 2
my_list = []
swapped = True
num = int(input("Masukkan panjang elemen list yang akan diurutkan: "))

for i in range(num):
    val = float(input("Masukkan elemen list: "))
    my_list.append(val)

while swapped:
    swapped = False
    for i in range(len(my_list) - 1):
        if my_list[i] > my_list[i + 1]:
            swapped = True
            my_list[i], my_list[i + 1] = my_list[i + 1], my_list[i]

print("\nSorted:")
print(my_list)

#jawaban no 3
my_list = [8, 10, 6, 2, 4]
my_list.sort()
print(my_list)

#jawaban no 4
lst = [5, 3, 1, 2, 4]
lst.reverse()
print(lst)

#jawaban no 5
list_1 = [1]
list_2 = list_1
list_1[0] = 2
print(list_2)

#jawaban no 6
my_list = [10, 8, 6, 4, 2]
new_list = my_list[1:3]
print(new_list)

#jawaban no 7
my_list = [10, 8, 6, 4, 2]
new_list = my_list[1:-1]
print(new_list)

#jawaban no 8
my_list = [10, 8, 6, 4, 2]
new_list = my_list[-1:1]
print(new_list)

#jawaban no 9
my_list = [10, 8, 6, 4, 2]
new_list = my_list[:3]
print(new_list)

#jawaban no 10
my_list = [10, 8, 6, 4, 2]
new_list = my_list[3:]
print(new_list)

#jawaban no 11
list_1 = [1]
list_2 = list_1[:]
list_1[0] = 2
print(list_2)

#jawaban no 12
my_list = [10, 8, 6, 4, 2]
del my_list[1:3]
print(my_list)

#jawaban no 13
my_list = [10, 8, 6, 4, 2]
del my_list[:]
print(my_list)

#jawaban no 14
my_list = [10, 8, 6, 4, 2]
del my_list
print(my_list)  # NameError

#jawaban no 15
my_list = [0, 3, 12, 8, 2]
print(5 in my_list)
print(12 in my_list)

#jawaban no 16
my_list = [0, 3, 12, 8, 2]
print(5 not in my_list)
print(12 not in my_list)

#jawaban no 17
my_list = [17, 3, 11, 5, 1, 9, 7, 15, 13]
largest = my_list[0]

for i in range(1, len(my_list)):
    if my_list[i] > largest:
        largest = my_list[i]

print(largest)

#jawaban no 18
my_list = [17, 3, 11, 5, 1, 9, 7, 15, 13]
largest = my_list[0]

for i in my_list:
    if i > largest:
        largest = i

print(largest)

#jawaban no 19
my_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
to_find = 5
found = False

for i in range(len(my_list)):
    found = my_list[i] == to_find
    if found:
        break

if found:
    print("Elemen ditemukan pada index ke-", i)
else:
    print("Tidak ada di dalam list")

    #jawaban no 20
    my_tebakan = [3, 7, 11, 42, 34, 49]
hasil_undian = [5, 9, 11, 42, 3, 49]
benar = 0

for angka in my_tebakan:
    if angka in hasil_undian:
        benar += 1

print("Jumlah tebakan benar:", benar)

#jawaban no 21
my_list = [1, 2, 4, 4, 1, 4, 2, 6, 2, 9]
unique_list = []

for angka in my_list:
    if angka not in unique_list:
        unique_list.append(angka)

print(unique_list)