# OPERATOR BITWISE (operasi biner/binary)

a = 9
b = 5


# bitwise OR (|)
c = a | b
print('\n=====OR=====')
print('Nilai :', a ,', binary :', format(a,'08b'))
print('Nilai :', b ,', binary :', format(b,'08b'))
print('-----------------------(|)')
print('Nilai :', c ,', binary :', format(c,'08b'))


# bitwise AND (&)
c = a & b
print('\n=====AND=====')
print('Nilai :', a ,', binary :', format(a,'08b'))
print('Nilai :', b ,', binary :', format(b,'08b'))
print('-----------------------(&)')
print('Nilai :', c ,', binary :', format(c,'08b'))


# bitwise XOR (^)
c = a ^ b
print('\n=====XOR=====')
print('Nilai :', a ,', binary :', format(a,'08b'))
print('Nilai :', b ,', binary :', format(b,'08b'))
print('-----------------------(^)')
print('Nilai :', c ,', binary :', format(c,'08b'))


# bitwise NOT (~)
c = ~a
print('\n=====NOT=====')
print('Nilai :', a ,', binary :', format(a,'08b'))
print('-----------------------(~)')
print('Nilai :', c ,', binary :', format(c,'08b'))
print('-----------------------(^)')
d = 0b0000001001
e = 0b1111111111
print('nilai :', e ^ d, ', binary :', format(e ^ d, '08b'))


# shifting

# shift right (>>)
c = a >> 1
print('\n=====SHIFT RIGHT=====')
print('Nilai :', a ,', binary :', format(a,'08b'))
print('-----------------------(>>)')
print('Nilai :', c ,', binary :', format(c,'08b'))

# shift left (<<)
c = a << 1
print('\n=====SHIFT LEFT=====')
print('Nilai :', a ,', binary :', format(a,'08b'))
print('-----------------------(>>)')
print('Nilai :', c ,', binary :', format(c,'08b'))

