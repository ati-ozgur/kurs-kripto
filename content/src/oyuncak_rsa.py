"""Oyuncak RSA - sadece eğitim amaçlıdır, gerçek sistemlerde KULLANMAYIN."""
from math import gcd

def anahtar_uret(p, q, e=17):
    n = p * q                      # modül (açık)
    phi = (p - 1) * (q - 1)        # Euler phi (gizli)
    assert gcd(e, phi) == 1, "e ile phi aralarında asal olmalı"
    d = pow(e, -1, phi)            # e'nin mod phi'ye göre tersi
    return (e, n), (d, n)          # (açık anahtar), (özel anahtar)

def sifrele(m, acik):
    e, n = acik
    return pow(m, e, n)            # c = m^e mod n

def coz(c, ozel):
    d, n = ozel
    return pow(c, d, n)            # m = c^d mod n

if __name__ == "__main__":
    acik, ozel = anahtar_uret(61, 53)
    print("Açık anahtar :", acik)   # (17, 3233)
    print("Özel anahtar :", ozel)   # (2753, 3233)

    m = 65
    c = sifrele(m, acik)
    print(f"Mesaj {m} -> şifreli {c} -> çözülmüş {coz(c, ozel)}")

    # Metin: her harfi ayrı şifrele (neden güvensiz? -> aynı harf, aynı çıktı!)
    metin = "KHO"
    sifreli = [sifrele(ord(h), acik) for h in metin]
    print("Şifreli metin:", sifreli)
    print("Çözülmüş metin:", "".join(chr(coz(x, ozel)) for x in sifreli))
