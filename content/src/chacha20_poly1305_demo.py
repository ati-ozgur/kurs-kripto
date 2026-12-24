import secrets
from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import ChaCha20Poly1305

anahtar = ChaCha20Poly1305.generate_key()    # 32 bayt
sifre = ChaCha20Poly1305(anahtar)

mesaj = "Burak'a 100 TL gönder".encode()
baslik = b"islem-no: 42"                     # gizli değil ama korunuyor
nonce = secrets.token_bytes(12)              # her mesajda yeni

sifreli = sifre.encrypt(nonce, mesaj, baslik)
print(len(mesaj), len(sifreli))              # 16 baytlık etiket eklenir
print(sifre.decrypt(nonce, sifreli, baslik).decode())

bozuk = bytearray(sifreli)
bozuk[8] ^= ord("1") ^ ord("9")              # bit değiştirme saldırısı
try:
    sifre.decrypt(nonce, bytes(bozuk), baslik)
except InvalidTag:
    print("Mesaj değiştirilmiş, reddedildi.")
