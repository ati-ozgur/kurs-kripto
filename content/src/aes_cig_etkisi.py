from aes_oyuncak import aes128

anahtar = bytes(range(16))
m1 = b"100 TL gonderin."
m2 = b"000 TL gonderin."             # tek bit farklı: '1' ve '0'

ciftler = zip(aes128(m1, anahtar), aes128(m2, anahtar))
print("tur  farkli bayt  farkli bit")
for tur, (a, b) in enumerate(ciftler):
    bayt = sum(x != y for x, y in zip(a, b))
    bit = sum((x ^ y).bit_count() for x, y in zip(a, b))
    print(f"{tur:3} {bayt:12} {bit:11}")
