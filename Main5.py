# Imput user

# Data yang dimasukkan pasti string
data = input("Masukkan data: ")

print("data = ", data,",type =",type(data))

# Jika kita ingin mengambil int, maka
angka = int(input("masukkan angka: "))
angka = float(input("masukkan angka: "))

print("data = ", angka,",type =",type(angka))

# Boolean
biner = bool(int(input("masukkan nilai boolean"))) # Cast ke int dulu

print("data = ", biner,",type =",type(biner))