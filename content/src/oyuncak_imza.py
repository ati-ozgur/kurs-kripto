from hashlib import sha256
n, e, d = 3233, 17, 2753        # p = 61, q = 53

def ozet(belge):
    h = sha256(belge.encode()).digest()
    return int.from_bytes(h, "big") % n

def imzala(belge):              # ÖZEL anahtar (d, n)
    return pow(ozet(belge), d, n)

def dogrula(belge, imza):       # AÇIK anahtar (e, n)
    return pow(imza, e, n) == ozet(belge)

belge = "Birlik 08:00'de toplanacak"
sahte = "Birlik 10:00'da toplanacak"
imza = imzala(belge)
print(ozet(belge), imza)
print(dogrula(belge, imza), dogrula(sahte, imza))
