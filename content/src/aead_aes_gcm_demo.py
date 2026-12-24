import secrets
from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

sifre = AESGCM(AESGCM.generate_key(bit_length=256))

mesaj = "Burak'a 100 TL gönder".encode()
ek_veri = b"islem-no: 42"            # açık gider ama korunur
nonce = secrets.token_bytes(12)      # her mesajda yeni

c = sifre.encrypt(nonce, mesaj, ek_veri)
print(len(mesaj), len(c))            # 16 baytlık etiket eklenir
print(sifre.decrypt(nonce, c, ek_veri).decode())

def dene(ad, sifreli, ek):
    try:
        sifre.decrypt(nonce, sifreli, ek)
        print(ad, "-> kabul")
    except InvalidTag:
        print(ad, "-> red")

bozuk = bytearray(c)
bozuk[8] ^= ord("1") ^ ord("9")
dene("sifreli metin degisti", bytes(bozuk), ek_veri)
dene("ek veri degisti", c, b"islem-no: 43")

# YANLIŞ KULLANIM: aynı nonce ikinci kez
m1, m2 = b"kapi kodu: 7315", b"toplanti iptal!"
c1, c2 = (sifre.encrypt(nonce, m, None) for m in (m1, m2))
print(bytes(x ^ y ^ z for x, y, z in zip(c1, c2, m2)))
