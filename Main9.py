# Latihan Logika dan Komparasi

# Membuat gabungan area rentang dari angka

# ++++++3------10++++++

inputuser = float(input("Masukkan angka yang bernilai \nkurang dari 3 \natau \nlebih besar dari 10\n:"))

# +++++3-----
# memeriksan angka kurang dari 3
isKurangDari = (inputuser < 3)
print("Kurang dari 3 =", isKurangDari)

#-----10+++++
# memeriksa angka lebih dari 10
isLebihDari = (inputuser > 10)
print("Lebih dari 10 =", isLebihDari)

isCorrect = isKurangDari or isLebihDari
print("Angka yang lo masukkan :", isCorrect)


print("\n")
# -----3+++++10-----
# Kasus irisan
inputuser = float(input("Masukkan angka yang bernilai \nlebih dari 3 \ndan \nkurang dari 10\n:"))

#-----3+++++
# lebih dari 3
isLebihDari = (inputuser > 3)
print("Lebih dari 3 =", isLebihDari)

#+++++10-----
# kurang dari 10
isKurangDari = (inputuser < 10)
print("Kurang dari 10 =", isKurangDari)

isCorrect = isLebihDari and isKurangDari
print("Angka yang lo masukkan :", isCorrect)

print("\n")

# LATIHANNNN
# NOMOR 1
inputuser = float(input("Masukkan angka yang bernilai \nlebih dari 0 dan kurang dari 5 \natau \nlebih dari 8 dan kurang dari 11 \n:"))
LebihDari0 = (inputuser > 0)
print("Lebih dari 0 =", LebihDari0)

KurangDari5 = (inputuser < 5)
print("Kurang dari 5 ", KurangDari5)

LebihDari8 = (inputuser > 8)
print("Lebih dari 8 =", LebihDari8)

KurangDari11 = (inputuser < 11)
print("Kurang dari 11 ", KurangDari11)

isCorrect = ((LebihDari0 and KurangDari5) or (LebihDari8 and KurangDari11))
print("Angka yang lo masukkan :", isCorrect)

print("\n")

# NOMOR 2
inputuser = float(input("Masukkan angka yang bernilai \nkurang dari 0 \natau \nlebih dari 5 dan kurang dari 8 \natau \nlebih dari 11 \n:"))
KurangDari0 = (inputuser < 0)
print("Kurang dari 0 =", KurangDari0)

LebihDari5 = (inputuser > 5)
print("Lebih dari 5 ", LebihDari5)

KurangDari8 = (inputuser < 8)
print("Kurang dari 8 =", KurangDari8)

LebihDari11 = (inputuser > 11)
print("Lebih dari 11 ", LebihDari11)

isCorrect = (KurangDari0 or (LebihDari5 and KurangDari8) or LebihDari11)
print("Angka yang lo masukkan :", isCorrect)