# random modülünün 624 çıktısından iç durumunu geri kurar
import random

def sag_geri(y, k):                  # y = x ^ (x >> k) işleminin tersi
    x = y
    for _ in range(32 // k):
        x = y ^ (x >> k)
    return x

def sol_geri(y, k, maske):           # y = x ^ ((x << k) & maske)
    x = y
    for _ in range(32 // k):
        x = y ^ ((x << k) & maske)
    return x

def ic_durum(cikti):                 # son karıştırma adımlarını geri al
    y = sag_geri(cikti, 18)
    y = sol_geri(y, 15, 0xEFC60000)
    y = sol_geri(y, 7, 0x9D2C5680)
    return sag_geri(y, 11)

site = random.Random()               # tohumu işletim sistemi seçti
gorulen = [site.getrandbits(32) for _ in range(624)]

klon = random.Random()               # Elmas'ın kopyası
durum = tuple(ic_durum(x) for x in gorulen) + (624,)
klon.setstate((3, durum, None))

tahmin = [klon.randrange(1, 50) for _ in range(6)]
gercek = [site.randrange(1, 50) for _ in range(6)]
print("sonraki 6 sayi bilindi:", tahmin == gercek)
