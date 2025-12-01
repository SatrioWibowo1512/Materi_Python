# Operasi Aritmatika

a = 10
b = 3

# operasi tambah
hasil = a + b
print(a,'+',b,'=', hasil)

# operasi pengurangan -
hasil = a - b
print(a,'-',b,'=', hasil)

# operasi perkalian *
hasil = a * b
print(a,'*',b,'=', hasil)

# operasi pembagian /
hasil = a / b
print(a,'/',b,'=', hasil)

# operasi eksponen (pangkat) **
hasil = a ** b
print(a,'**',b,'=', hasil)

# operasi modulus (sisa bagi) %
hasil = a % b
print(a,'%',b,'=', hasil)

# operasi floor division (kebalikan modulus) //
hasil = a // b
print(a,'//',b,'=', hasil)

# Prioritas operasi, operational precedence
'''
    1. ()
    2.Exponen **
    3. Perkalian *, pembagian /, modulus %, floor div //
    4. Penjumlahan +, pengurangan -
'''

x = 3
y = 2
z = 4

hasil = x ** y * z + x / y - y % z // x
print(x,'**',y,'*',z,'+',x,'/',y,'-',y,'%',z,'//',x,'=',hasil)

hasil = x + y * z
print(x,'+',y,'*',z, '=', hasil)
# kurung sangat op
hasil = (x + y) * z
print('(',x,'+',y,') *',z,'=', hasil)