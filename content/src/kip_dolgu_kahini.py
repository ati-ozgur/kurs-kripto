import secrets
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.padding import PKCS7

ANAHTAR = secrets.token_bytes(16)    # Elmas bunu bilmiyor

def sifrele(mesaj):                  # Ayşe
    p, iv = PKCS7(128).padder(), secrets.token_bytes(16)
    e = Cipher(algorithms.AES(ANAHTAR), modes.CBC(iv)).encryptor()
    return iv + e.update(p.update(mesaj) + p.finalize())

def dolgu_dogru_mu(iv, blok):        # sunucunun sızdırdığı tek bilgi
    d = Cipher(algorithms.AES(ANAHTAR), modes.CBC(iv)).decryptor()
    son = d.update(blok)
    n = son[-1]
    return 1 <= n <= 16 and son.endswith(bytes([n]) * n)

def blogu_coz(onceki, blok):         # Elmas
    ara = bytearray(16)              # D(K, blok) değeri
    for yer in range(15, -1, -1):    # son bayttan başa doğru
        dolgu = 16 - yer
        deneme = bytearray(16)
        for j in range(yer + 1, 16):
            deneme[j] = ara[j] ^ dolgu
        for g in range(256):
            deneme[yer] = g
            if not dolgu_dogru_mu(bytes(deneme), blok):
                continue
            if yer == 15:            # rastlantı mı? (ör. 02 02)
                deneme[14] ^= 1
                if not dolgu_dogru_mu(bytes(deneme), blok):
                    deneme[14] ^= 1
                    continue
            ara[yer] = g ^ dolgu
            break
    return bytes(a ^ b for a, b in zip(ara, onceki))

c = sifrele("Toplantı saat 14.30'da, kapı kodu 7315".encode())
b = [c[i:i + 16] for i in range(0, len(c), 16)]
acik = b"".join(blogu_coz(x, y) for x, y in zip(b, b[1:]))
print(acik[:-acik[-1]].decode())
