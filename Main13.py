# OPERASI DAN MANIPULASI STRING


# 1. menyambung string (contatenate)
nama_pertama = "Adit"
nama_tengah = "Sopo"
nama_akhir = "Jarwo"

nama_lengkap = nama_pertama + " " + nama_tengah + " " + nama_akhir
print(nama_lengkap)


# 2. Menghitung panjang dari string
panjang = len(nama_lengkap)
print("panjang dari " + nama_lengkap + " = " + str(panjang))


# 3. Operator string

# mengecek apakah ada komponen char atau str di string

d = "d"
status = d in nama_lengkap
print(d + " ada di " + nama_lengkap + " = " + str(status))

D = "D"
status = D in nama_lengkap
print(D + " ada di " + nama_lengkap + " = " + str(status))

d = "d"
status = d not in nama_lengkap
print(d + " tidak ada di " + nama_lengkap + " = " + str(status))

# mengulang string
print("alok"*5)
print(3*"kelly")

# indexing
print("indek ke-0 : " + nama_lengkap[0]) # ngambil dari awal, dan awal dimulai dari 0
print("indek ke-3 : " + nama_lengkap[3])
print("indek ke-4 : " + nama_lengkap[4])
print("indek ke-14 : " + nama_lengkap[14])
print("indek ke-(-4) : " + nama_lengkap[-4]) #ngambil dari akhir
print("indek ke-[0:3] : " + nama_lengkap[0:4]) # (:) adalah "sampai", dan angka setelah (:) menunjukkan mengambil indeks sebelum angka itu
print("indek ke-[0:2:4:6:8:10] : " + nama_lengkap[0:10:2])
print("indek ke-[0:2:4:6:8:10] : " + nama_lengkap[0:15:4])

# item paling kecil
print("paling kecil : " + min(nama_lengkap))
# item paling besar
print("paling besar : " + max(nama_lengkap))

ascii_code = ord(" ")
print("ASCII code untuk spasi adalah " + str(ascii_code))
data = 117
print("char untuk ASCII 117 adalah " + chr(data))


# 4. Operator dalam bentuk method

data = "Denis Beban Dontol"
jumlah = data.count("n")
print("Jumlah n pada data " + data + " = " + str(jumlah))