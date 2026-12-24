"""Gerçek RSA: cryptography kütüphanesi ile şifreleme ve sayısal imza.
Kurulum: pip install cryptography
"""
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.exceptions import InvalidSignature

# 1) Anahtar çifti üret (2048 bit, e = 65537)
ozel = rsa.generate_private_key(public_exponent=65537, key_size=2048)
acik = ozel.public_key()

pem = acik.public_bytes(serialization.Encoding.PEM,
                        serialization.PublicFormat.SubjectPublicKeyInfo)
print(pem.decode()[:120], "...")

# 2) Şifreleme: OAEP dolgusu ile
#    (rastgele -> aynı mesaj her seferinde farklı çıktı)
oaep = padding.OAEP(mgf=padding.MGF1(hashes.SHA256()),
                    algorithm=hashes.SHA256(), label=None)
mesaj = b"Toplanti saat 14:00'te"
c1 = acik.encrypt(mesaj, oaep)
c2 = acik.encrypt(mesaj, oaep)
print("Şifreli metin uzunluğu:", len(c1), "bayt")
print("Aynı mesaj, aynı şifreli metin mi?", c1 == c2)      # False
print("Çözülen:", ozel.decrypt(c1, oaep).decode())

# 3) Sayısal imza: özel anahtarla imzala, açık anahtarla doğrula (PSS dolgusu)
pss = padding.PSS(mgf=padding.MGF1(hashes.SHA256()),
                  salt_length=padding.PSS.MAX_LENGTH)
belge = b"Emir: Birlik 08:00'de toplanacak."
imza = ozel.sign(belge, pss, hashes.SHA256())

acik.verify(imza, belge, pss, hashes.SHA256())          # hata yoksa geçerli
print("İmza geçerli.")

sahte = b"Emir: Birlik 10:00'da toplanacak."
try:
    acik.verify(imza, sahte, pss, hashes.SHA256())
except InvalidSignature:
    print("Değiştirilmiş belge -> İMZA GEÇERSİZ!")
