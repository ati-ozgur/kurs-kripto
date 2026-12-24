# Parola sıfırlama kodu üreten hatalı bir site ve Elmas'ın saldırısı
import random
import secrets
import string

HARFLER = string.ascii_letters + string.digits      # 62 karakter

def kod_uret(tohum):                 # HATALI: tohum olarak saat
    uretec = random.Random(tohum)
    return "".join(uretec.choice(HARFLER) for _ in range(20))

SIMDI = 1_798_106_400                # saniye cinsinden bir an
an = SIMDI - secrets.randbelow(3600)     # son bir saatte bir an
burak_kodu = kod_uret(an)

# Elmas anı tam bilmiyor, son bir saatin her saniyesini deniyor
adaylar = [kod_uret(SIMDI - i) for i in range(3600)]
print("kodun uzunlugu:", len(burak_kodu))
print("aday sayisi  :", len(adaylar))
print("kod bulundu  :", burak_kodu in adaylar)
