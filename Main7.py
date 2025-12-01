# Latihan konversi satuan temperatur

# program konversi celcius ke satuan lain

print("\nPROGRAM  KONVERSI TEMPERATUR\n")

celcius = float(input("Masukkan Suhu dalam Celcius: "))
print("Suhu Adalah", celcius, "Celcius")

# raemur (4/5)*C
reamur = (4/5) * celcius
print("Suhu dalam reamur a1dalah", reamur, "Reamur")

# fahrenheit (9/5)*C+32
fahrenheit = (9/5) * celcius + 32
print("Suhu dalam fahrenheit adalah", fahrenheit, "Fahrenheit")

# kelvin C+273
kelvin = celcius + 273
print("Suhu dalam kelvin adalah", kelvin, "Kelvin")

# latihan jir

# Fahrenheit ke kelvin
# pertama kita konversi dulu fahrenheit ke celcius
fahrenheit = float(input("Masukkan Suhu dalam Fahrenheit: "))
celcius = (5/9) * (fahrenheit - 32)
kelvin = celcius + 237
print("Suhu dalam kelvin adalah", kelvin, "Kelvin")

# Kelvin ke fahrenheit
kelvin = float(input("Masukkan Suhu dalam Kelvin: "))
celcius = kelvin - 237
fahrenheit = (9/5) * celcius +32
print("Suhu dalam fahrenheit adalah", fahrenheit, "Fahrenheit")

# Cara 2 lebih akurat
# Fahrenheit ke kelvin
fahrenheit = float(input("Masukkan Suhu dalam Fahrenheit: "))
kelvin = (5/9) * (fahrenheit - 32) + 237
print("Suhu dalam kelvin adalah", kelvin, "Kelvin")

# Kelvin ke fahrenheit
kelvin = float(input("Masukkan Suhu dalam Kelvin: "))
fahrenheit = (9/5) * (kelvin - 273) + 32
print("Suhu dalam fahrenheit adalah", fahrenheit, "Fahrenheit")