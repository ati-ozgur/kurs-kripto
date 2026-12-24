from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric import ed25519

ozel = ed25519.Ed25519PrivateKey.generate()
acik = ozel.public_key()

belge = "Emir: Birlik 08:00'de toplanacak.".encode()
imza = ozel.sign(belge)         # ÖZEL anahtar ile imzala
print(len(imza), "bayt")

acik.verify(imza, belge)        # AÇIK anahtar ile doğrula
print("İmza geçerli.")

sahte = "Emir: Birlik 10:00'da toplanacak.".encode()
try:
    acik.verify(imza, sahte)
except InvalidSignature:
    print("İMZA GEÇERSİZ!")
