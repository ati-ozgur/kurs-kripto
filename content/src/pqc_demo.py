"""Kuantum sonrası kriptografi demosu: ML-KEM, hibrit anahtar değişimi ve ML-DSA.

Kurulum : pip install kyber-py dilithium-py cryptography
Kullanım: python pqc_demo.py kem | hibrit | imza | boyut

kyber-py ve dilithium-py eğitim amaçlı saf Python kütüphaneleridir.
Gerçek sistemlerde OpenSSL 3.5+ veya liboqs kullanın.
"""
import sys

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from dilithium_py.ml_dsa import ML_DSA_44, ML_DSA_65, ML_DSA_87
from kyber_py.ml_kem import ML_KEM_512, ML_KEM_768, ML_KEM_1024


def kem():
    """ML-KEM-768: iki taraf aynı 32 baytlık sırra ulaşır."""
    ek, dk = ML_KEM_768.keygen()        # Ayşe: ek açık, dk gizli
    K_burak, c = ML_KEM_768.encaps(ek)  # Burak: ortak sır ve kapsül
    K_ayse = ML_KEM_768.decaps(dk, c)   # Ayşe kapsülü açar
    print("Ortak sır:", K_ayse.hex())
    print("Sırlar aynı mı?", K_ayse == K_burak)

    # Elmas kapsülün tek bir bitini değiştirirse hata oluşmaz, farklı bir sır çıkar
    bozuk = bytes([c[0] ^ 1]) + c[1:]
    print("Bozuk kapsül:", ML_KEM_768.decaps(dk, bozuk) == K_burak)


def oturum_anahtari(sir_mlkem, sir_x25519):
    """İki sırrı HKDF ile tek bir AES-256 anahtarına dönüştürür."""
    hkdf = HKDF(algorithm=hashes.SHA256(), length=32, salt=None,
                info=b"pqc_demo hibrit")
    return hkdf.derive(sir_mlkem + sir_x25519)


def hibrit():
    """X25519 + ML-KEM-768: anahtarı bulmak için ikisi de kırılmalı."""
    # Ayşe iki açık anahtar gönderir
    x_ayse = X25519PrivateKey.generate()
    ek, dk = ML_KEM_768.keygen()

    # Burak kendi X25519 açık anahtarını ve ML-KEM kapsülünü gönderir
    x_burak = X25519PrivateKey.generate()
    pq_burak, c = ML_KEM_768.encaps(ek)
    k_burak = oturum_anahtari(pq_burak, x_burak.exchange(x_ayse.public_key()))

    # Ayşe aynı iki sırrı hesaplar
    pq_ayse = ML_KEM_768.decaps(dk, c)
    k_ayse = oturum_anahtari(pq_ayse, x_ayse.exchange(x_burak.public_key()))

    print("Oturum anahtarı:", k_ayse.hex())
    print("Anahtarlar aynı mı?", k_ayse == k_burak)


def imza():
    """ML-DSA-65: değiştirilmiş mesajın imzası reddedilir."""
    acik, ozel = ML_DSA_65.keygen()
    mesaj = "Güncelleme 2.1".encode()
    sahte = "Güncelleme 6.6".encode()
    sigma = ML_DSA_65.sign(ozel, mesaj)
    print("İmza uzunluğu:", len(sigma), "bayt")
    print("Mesaj doğrulandı mı?", ML_DSA_65.verify(acik, mesaj, sigma))
    print("Değiştirilmiş mesaj doğrulandı mı?", ML_DSA_65.verify(acik, sahte, sigma))


def boyut():
    """Anahtar, şifreli metin ve imza boyutlarını üreterek ölçer (bayt)."""
    print(f"{'Anahtar değişimi':<18}{'açık anahtar':>14}{'şifreli metin':>15}")
    x = len(X25519PrivateKey.generate().public_key().public_bytes_raw())
    print(f"{'X25519':<18}{x:>14}{x:>15}")    # karşı taraf da açık anahtar gönderir
    for ad, alg in [("ML-KEM-512", ML_KEM_512), ("ML-KEM-768", ML_KEM_768),
                    ("ML-KEM-1024", ML_KEM_1024)]:
        ek, _ = alg.keygen()
        _, c = alg.encaps(ek)
        print(f"{ad:<18}{len(ek):>14}{len(c):>15}")

    print(f"\n{'İmza':<18}{'açık anahtar':>14}{'imza':>15}")
    ozel = Ed25519PrivateKey.generate()
    acik = ozel.public_key().public_bytes_raw()
    print(f"{'Ed25519':<18}{len(acik):>14}{len(ozel.sign(b'test')):>15}")
    for ad, alg in [("ML-DSA-44", ML_DSA_44), ("ML-DSA-65", ML_DSA_65),
                    ("ML-DSA-87", ML_DSA_87)]:
        acik, ozel = alg.keygen()
        print(f"{ad:<18}{len(acik):>14}{len(alg.sign(ozel, b'test')):>15}")


if __name__ == "__main__":
    komutlar = {"kem": kem, "hibrit": hibrit, "imza": imza, "boyut": boyut}
    if len(sys.argv) != 2 or sys.argv[1] not in komutlar:
        sys.exit("Kullanım: python pqc_demo.py " + " | ".join(komutlar))
    komutlar[sys.argv[1]]()
