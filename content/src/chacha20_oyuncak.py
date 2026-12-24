# Yalnızca eğitim için: gerçek sistemlerde kütüphane kullanın
import secrets
import struct
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms

def dondur(x, n):                    # 32 bitlik sola döndürme
    return ((x << n) | (x >> (32 - n))) & 0xFFFFFFFF

def ceyrek_tur(x, a, b, c, d):       # ARX: topla, döndür, XOR
    for hedef, ek, diger, n in ((a, b, d, 16), (c, d, b, 12),
                                (a, b, d, 8), (c, d, b, 7)):
        x[hedef] = (x[hedef] + x[ek]) & 0xFFFFFFFF
        x[diger] = dondur(x[diger] ^ x[hedef], n)

def blok(anahtar, sayac, nonce):     # 64 baytlık anahtar akışı
    ilk = struct.unpack("<16I", b"expand 32-byte k" + anahtar
                        + struct.pack("<I", sayac) + nonce)
    x = list(ilk)
    for _ in range(10):              # 10 x 2 = 20 tur
        for k in range(4):           # sütunlar
            ceyrek_tur(x, k, 4 + k, 8 + k, 12 + k)
        for k in range(4):           # köşegenler
            ceyrek_tur(x, k, 4 + (k + 1) % 4, 8 + (k + 2) % 4,
                       12 + (k + 3) % 4)
    return struct.pack("<16I", *((a + b) & 0xFFFFFFFF for a, b in zip(x, ilk)))

anahtar, nonce = secrets.token_bytes(32), secrets.token_bytes(12)
bizim = blok(anahtar, 1, nonce) + blok(anahtar, 2, nonce)

# Kütüphaneyle karşılaştır: sıfırları şifrelemek anahtar akışını verir
sayac_nonce = struct.pack("<I", 1) + nonce
kutuphane = Cipher(algorithms.ChaCha20(anahtar, sayac_nonce), mode=None)
print(bizim == kutuphane.encryptor().update(bytes(128)))
