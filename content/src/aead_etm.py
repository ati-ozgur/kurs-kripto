# Yalnızca eğitim için: gerçek sistemlerde AES-GCM kullanın
import hmac
import secrets
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

K_SIFRE = secrets.token_bytes(32)    # iki iş, iki ayrı anahtar
K_MAC = secrets.token_bytes(32)

def ctr(nonce, veri):
    kip = modes.CTR(nonce + bytes(4))
    return Cipher(algorithms.AES(K_SIFRE), kip).encryptor().update(veri)

def etiket(nonce, ek, c):            # ek verinin uzunluğu da katılır
    girdi = len(ek).to_bytes(8, "big") + ek + nonce + c
    return hmac.digest(K_MAC, girdi, "sha256")

def sifrele(mesaj, ek):
    nonce = secrets.token_bytes(12)
    c = ctr(nonce, mesaj)
    return nonce, c, etiket(nonce, ek, c)

def coz(nonce, c, t, ek):
    if not hmac.compare_digest(t, etiket(nonce, ek, c)):
        raise ValueError("etiket uymuyor")      # hiçbir şey çözülmedi
    return ctr(nonce, c)

ek = b"islem-no: 42"
nonce, c, t = sifrele(b"Burak'a 100 TL gonder", ek)
print(coz(nonce, c, t, ek).decode())

bozuk = bytearray(c)
bozuk[8] ^= ord("1") ^ ord("9")
print(ctr(nonce, bytes(bozuk)).decode())        # yalnızca CTR olsaydı
try:
    coz(nonce, bytes(bozuk), t, ek)
except ValueError as hata:
    print("Reddedildi:", hata)
