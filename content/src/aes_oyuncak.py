# Yalnızca eğitim için: gerçek sistemlerde kütüphane kullanın
def carp(a, b):                      # GF(2^8) içinde çarpma
    sonuc = 0
    while b:
        if b & 1:
            sonuc ^= a
        a <<= 1
        if a & 0x100:                # 8 biti aşarsa indirge
            a ^= 0x11B
        b >>= 1
    return sonuc

def sbox_degeri(x):                  # ters eleman + bit karıştırma
    ters = next((y for y in range(256) if carp(x, y) == 1), 0)
    s = 0x63
    for i in range(5):               # 0-4 bit sola döndürüp XOR'la
        s ^= ((ters << i) | (ters >> (8 - i))) & 0xFF
    return s

SBOX = [sbox_degeri(x) for x in range(256)]

def xor(a, b):
    return bytes(x ^ y for x, y in zip(a, b))

def tur_anahtarlari(anahtar):        # 16 bayt -> 11 tur anahtarı
    w, sabit = [anahtar[i:i + 4] for i in range(0, 16, 4)], 1
    for i in range(4, 44):
        t = w[i - 1]
        if i % 4 == 0:
            t = bytes(SBOX[b] for b in t[1:] + t[:1])
            t = bytes([t[0] ^ sabit]) + t[1:]
            sabit = carp(sabit, 2)
        w.append(xor(w[i - 4], t))
    return [b"".join(w[i:i + 4]) for i in range(0, 44, 4)]

def sub_bytes(d):
    return bytes(SBOX[b] for b in d)

def shift_rows(d):                   # d[satır + 4 * sütun]
    return bytes(d[(i + 4 * (i % 4)) % 16] for i in range(16))

def mix_columns(d):
    yeni = []
    for s in range(0, 16, 4):
        for i in range(4):
            a, b, c, e = (d[s + (i + j) % 4] for j in range(4))
            yeni.append(carp(a, 2) ^ carp(b, 3) ^ c ^ e)
    return bytes(yeni)

def aes128(blok, anahtar):           # her turun sonundaki durumu verir
    k = tur_anahtarlari(anahtar)
    d = xor(blok, k[0])
    durumlar = [d]
    for tur in range(1, 11):
        d = shift_rows(sub_bytes(d))
        if tur < 10:                 # son turda MixColumns yok
            d = mix_columns(d)
        d = xor(d, k[tur])
        durumlar.append(d)
    return durumlar

if __name__ == "__main__":
    import secrets
    from cryptography.hazmat.primitives.ciphers import (
        Cipher, algorithms, modes)

    # NIST FIPS 197 belgesindeki örnek
    anahtar = bytes(range(16))
    blok = bytes.fromhex("00112233445566778899aabbccddeeff")
    print(aes128(blok, anahtar)[-1].hex())

    # Rastgele bir blokta kütüphaneyle karşılaştır
    anahtar, blok = secrets.token_bytes(16), secrets.token_bytes(16)
    kutuphane = Cipher(algorithms.AES(anahtar), modes.ECB()).encryptor()
    print(aes128(blok, anahtar)[-1] == kutuphane.update(blok))
