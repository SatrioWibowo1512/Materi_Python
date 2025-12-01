# OPERATOR ASSIGMENT
# Operasi yang dapat dilakukan dengan penyingkatan
# Operasi ditambah dengan assigment

a = 5 # ini adalah assigment
print("Nilai a =", a)

a += 1 # artinya adalah a = a + 1
print("Jika a += 1, maka nilai a =", a)

a -= 2 # artinya adalah a = a - 2
print("Jika a -= 2, maka nilai a =", a)

a *= 5 # artinya adalah a = a * 5
print("Jika a *= 5, maka nilai a =", a)

a /= 2 # artinya adalah a = a / 5
print("Jika a /= 2, maka nilai a =", a)


# modulus dan floor division
b = 10
print("\nNilai b =", b)

b %= 3
print("Jika b %= 3, maka nilai b =", b)

b = 10
print("\nNilai b =", b)

b //= 3
print("Jika b //= 3, maka nilai b =", b)


# pangkat/eksponen
a = 5
print("\nNilai a =", a)
a **= 3
print("Jika a **= 3, maka nilai a =", a)


# operasi bitwise
c = True
print("\nNilai c =", c)
c |= False
print("Jika c |= False, maka nilai c =", c)
c = False
print("Nilai c =", c)
c |= False
print("Jika c |= False, maka nilai c =", c)


# AND
c = True
print("\nNilai c =", c)
c &= False
print("Jika c &= False, maka nilai c =", c)
c = True
print("Nilai c =", c)
c &= True
print("Jika c &= True, maka nilai c =", c)


# XOR
c = True
print("\nNilai c =", c)
c ^= False
print("Jika c ^= False, maka nilai c =", c)
c = True
print("Nilai c =", c)
c ^= True
print("Jika c ^= True, maka nilai c =", c)


# shift left dan right
d=0b0100
print("\nNilai d =",format(d, '04b'))
d >>= 2
print("Jika d >>= 2, maka nilai d =", format(d, '04b'))
d <<= 1
print("Jika d <<= 1, maka nilai d =", format(d, '04b'))