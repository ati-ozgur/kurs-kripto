from hashlib import shake_256

def anahtar_akisi(anahtar, nonce, uzunluk):   # oyuncak üreteç
    return shake_256(anahtar + nonce).digest(uzunluk)

def xor(a, b):
    return bytes(x ^ y for x, y in zip(a, b))

anahtar = b"gizli anahtar"
m1 = b"Toplanti saat 14:00, A kapisi"
m2 = b"Parola degisti: mavi kartal 7"

# HATA: iki mesajda aynı anahtar ve aynı nonce
akis = anahtar_akisi(anahtar, b"nonce-1", len(m1))
c1, c2 = xor(m1, akis), xor(m2, akis)
print(xor(c1, c2) == xor(m1, m2))

# Elmas m1'i biliyor ya da tahmin ediyor: anahtar gerekmez
print(xor(xor(c1, c2), m1).decode())

# DOĞRU: her mesajda yeni nonce
c2 = xor(m2, anahtar_akisi(anahtar, b"nonce-2", len(m2)))
print(xor(c1, c2) == xor(m1, m2))
