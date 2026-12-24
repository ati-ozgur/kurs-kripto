# Yalnızca eğitim için: 16 bitlik bloklu oyuncak Feistel şifresi
def F(yarim, anahtar):               # tersi olması gerekmez
    return (yarim * yarim + anahtar) % 256

def feistel(blok, tur_anahtarlari):
    sol, sag = blok >> 8, blok & 0xFF
    for k in tur_anahtarlari:
        sol, sag = sag, sol ^ F(sag, k)
    return (sag << 8) | sol          # son turda yarılar yer değiştirir

anahtarlar = [23, 202, 77, 99]
mesaj = int.from_bytes(b"OK", "big")

sifreli = feistel(mesaj, anahtarlar)
cozulmus = feistel(sifreli, anahtarlar[::-1])   # yalnızca sıra ters

print(f"{mesaj:04x} -> {sifreli:04x}")
print(cozulmus.to_bytes(2, "big"))

# F tersinir değil: iki farklı girdi aynı sonucu veriyor
print(F(3, 23), F(253, 23))
