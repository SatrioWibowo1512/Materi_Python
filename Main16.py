# WIDTH ABD MULTILINE

# Data
data_nama = "Adit Didit"
data_umur = 99
data_tinggi = 200.1
data_no_sepatu = 50

# String Standar
data_string = f"nama = {data_nama}, umur = {data_umur}, tinggi = {data_tinggi}, sepatu = {data_no_sepatu}"
print(5*"="+"Data String"+5*"=")
print(data_string)

# String Multiline (dengan menggunakan enter, newline, \n)
data_string = f"Nama = {data_nama} \nUmur = {data_umur} \nTinggi = {data_tinggi} \nSepatu = {data_no_sepatu}"
print("\n"+5*"="+"Data String"+5*"=")
print(data_string)

#String Multiline (kutip triplets)
data_string = f"""Nama = {data_nama}
Umur = {data_umur}
Tinggi = {data_tinggi}
Sepatu = {data_no_sepatu}
"""
print("\n"+5*"="+"Data String"+5*"=")
print(data_string)

# Mengatur Lebar
data_nama = "Adit"
data_string = f"""
Nama   = {data_nama:>5}
Umur   = {data_umur:>5}
Tinggi = {data_tinggi:>5}
Sepatu = {data_no_sepatu:>5}
"""
print("\n"+5*"="+"Data String"+5*"=")
print(data_string)