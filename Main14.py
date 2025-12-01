# OPERATOR DALAM BENTUK METHOD


# 1. Merubah case dari string

# Merubah semua ke upper case

salam = "tot!"
print("Normal = " + salam)
salam = salam.upper()
print("Upper = " + salam)

# merubah semua ke lower case
sigma = "Aq SanGat SIgma"
print("Normal = " + sigma)
sigma = sigma.lower()
print("Lower = " + sigma)


# 2. Pengecekan dengan isX method

# Contoh untuk pengecekan lower/upper case
salam = "meks!"
lowerkah = salam.islower() # hasilnya boolean
print(salam + " is lower = " + str(lowerkah))
upperkah = salam.isupper() # hasilnya boolean
print(salam + " is upper = " + str(upperkah))

# isalpha() <-- untuk mengecek semuanya huruf
huruf = "BokuDakeGaInaiMachi"
alphakah = huruf.isalpha() # hasil boolean
print(huruf + " is alpha = " + str(alphakah))

# isalnum() <-- huruf dan angka
alnum = "Machi2006"
alnumkah = alnum.isalnum() # hasil boolean
print(alnum + " is alnum = " + str(alnumkah))

# isdecimal() <-- angka saja
angka = "372412"
angkakah = angka.isdecimal() # hasil boolean
print(angka + " is decimal = " + str(angkakah))

# isspace() <-- spasi, tab, newline \n
space = "       "
spacekah = space.isspace() # hasil boolean
print(space + " is space = " + str(spacekah))

# istitle() <-- semua kata dimulai dengan huruf kapital
judul = "Boku Dake Ga Inai Machi"
titlekah = judul.istitle() # hasil boolean
print(judul + " is title = " + str(titlekah))


# 3. Cek komponen startswith() endswith()
startkah = "Thorfinn Skhlaveni".startswith("Thorfinn")
print("start = " + str(startkah))
endkah = "Thorfinn Skhlaveni".endswith("Skhlaveni")
print("end = " + str(endkah))


# 4. Penggabungan komponen join() split()
pisah = ['aku', 'sigma', 'banget'] # ini adalah list
gabungan = ','.join(pisah) # contoh gabung pake koma
print(pisah)
print(gabungan)
gabungan = ' '.join(pisah) # contoh gabung pake spasi
print(gabungan)

gabungan = "akujirsigmajirbanget"
print(gabungan.split('jir')) # yang dalem kutip bakal hilang dari gabungan


# 5. alokasi karakter rjust(), ljust(), center()
kanan = "kanan".rjust(10)
print("'"+kanan+"'")

kiri = "kiri".ljust(10)
print("'"+kiri+"'")

tengah = "tengah".center(20,"=") # contoh ditambah karakter
print("'"+tengah+"'")

# kebalikannya strip()
tengah = tengah.strip("=") # menghilangkan karakter
print("'"+tengah+"'")