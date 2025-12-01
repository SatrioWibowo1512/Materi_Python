data = "ini adalah string"
print(data)
print(type(data))

# 1. CARA MEMBUAT STRING
'''
    1. dengan menggunakan single quote '...'
    2. dengan menggunakan double quote "..."
'''

data = 'Menggunakan single quote'
print(data)

data = "Menggunakan double quote"
print(data)

print('"Halo gais"') # Kutip yang di dalam kutip akan jadi str
print("'Halo gais'") # Kutip yang di dalam kutip akan jadi str


# 2. MENGGUNAKAN TANDA \
# membuat tanda ' menjadi str
print('Hari jum\'at')

# backslash
print("C:\\user\\Adit") # backslash (\) kedua dianggap str

# tab
print("Adit\tDenis") # membuat gap antar kata menjadi jauh

# backspace
print("Adit \bDenis") # membuat gap antar kata menjadi dekat

# newline
print("baris pertama.\nbaris kedua.") # LF -> line feed (membuat baris baru) -> unix, macos, linux
print("baris pertama.\rbaris kedua.") # CR -> carriage return -> commodore, acorn, lisp
print("baris pertama.\r\nbaris kedua.") #CRLF line feed carriage return -> windows


# 3. STRING LITERAL ATAU RAW

# contoh salah
print('C:\new folder') # (\n) dianggap enter

# menggunakan raw string
print(r'C:\new folder') # (r) membuat kita bisa mengetik secara bebas

# multiline literal string
print("""
Nama : Adit
Kelas : King      
""")

# multiline literal string dan raw
print(r"""
Nama : Adit
Kelas : King\Noob
Website : Malas.mandi.com/bauID
""")













