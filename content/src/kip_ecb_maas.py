from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

anahtar = bytes(range(16))           # çıktı hep aynı olsun diye sabit
ecb = Cipher(algorithms.AES(anahtar), modes.ECB()).encryptor()

maaslar = {"Ayse": 62000, "Burak": 48000, "Can": 62000, "Deniz": 55000}
for isim, maas in maaslar.items():
    blok = f"maas: {maas} TL".ljust(16).encode()    # tam 16 bayt
    print(f"{isim:6} {ecb.update(blok).hex()}")
