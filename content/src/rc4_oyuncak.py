# Yalnızca eğitim için: RC4 güvensizdir, gerçek sistemlerde kullanmayın
import random

def ksa(anahtar):                    # 1. aşama: S dizisini karıştır
    S = list(range(256))
    j = 0
    for i in range(256):
        j = (j + S[i] + anahtar[i % len(anahtar)]) % 256
        S[i], S[j] = S[j], S[i]
    return S

def prga(S, uzunluk):                # 2. aşama: anahtar akışını üret
    i = j = 0
    akis = []
    for _ in range(uzunluk):
        i = (i + 1) % 256
        j = (j + S[i]) % 256
        S[i], S[j] = S[j], S[i]
        akis.append(S[(S[i] + S[j]) % 256])
    return bytes(akis)

def rc4(anahtar, veri):              # şifreleme ve çözme aynı işlem
    akis = prga(ksa(anahtar), len(veri))
    return bytes(a ^ b for a, b in zip(veri, akis))

sifreli = rc4(b"Key", b"Plaintext")
print(sifreli.hex(), rc4(b"Key", sifreli).decode())

# Sapma: ikinci bayt ne sıklıkla 0 oluyor?
random.seed(1)
deneme = 20_000
sifir = sum(prga(ksa(random.randbytes(16)), 2)[1] == 0 for _ in range(deneme))
print(f"beklenen: {deneme / 256:.0f}, ölçülen: {sifir}")
