# Yalnızca eğitim için: gerçek sistemlerde AES-GCM kullanın
import secrets
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

anahtar = secrets.token_bytes(16)
tek_blok = Cipher(algorithms.AES(anahtar), modes.ECB()).encryptor()
E = tek_blok.update                  # 16 bayt -> 16 bayt

def xor(a, b):
    return bytes(x ^ y for x, y in zip(a, b))

def bloklar(veri):
    return [veri[i:i + 16] for i in range(0, len(veri), 16)]

def cbc_sifrele(mesaj, iv):          # uzunluk 16'nın katı olmalı
    onceki, c = iv, b""
    for m in bloklar(mesaj):
        onceki = E(xor(m, onceki))
        c += onceki
    return c

def ctr(mesaj, nonce):               # şifreleme ve çözme aynı
    c = b""
    for i, m in enumerate(bloklar(mesaj)):
        c += xor(m, E(nonce + i.to_bytes(4, "big")))
    return c

def kutuphane(mesaj, kip):
    return Cipher(algorithms.AES(anahtar), kip).encryptor().update(mesaj)

mesaj = secrets.token_bytes(64)
iv, nonce = secrets.token_bytes(16), secrets.token_bytes(12)
print(cbc_sifrele(mesaj, iv) == kutuphane(mesaj, modes.CBC(iv)))
print(ctr(mesaj, nonce) == kutuphane(mesaj, modes.CTR(nonce + bytes(4))))
print(ctr(ctr(b"dolgu gerekmez", nonce), nonce))
