import secrets

def xor(a, b):
    return bytes(x ^ y for x, y in zip(a, b))

mesaj = b"Burak'a 100 TL gonder"
akis = secrets.token_bytes(len(mesaj))       # Elmas bunu bilmiyor
sifreli = xor(mesaj, akis)

# Elmas mesajın biçimini biliyor: tutar 8 numaralı baytta başlıyor
delta = bytearray(len(mesaj))
delta[8] = ord("1") ^ ord("9")
degisen = xor(sifreli, delta)

print(xor(degisen, akis).decode())           # Burak'ın çözdüğü mesaj
