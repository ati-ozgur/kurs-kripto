"""Oyuncak Diffie-Hellman - küçük sayılarla anahtar değişimi (eğitim amaçlı)."""
p, g = 23, 5            # herkese açık: asal modül ve üreteç

a = 6                   # Ayşe'nin gizli sayısı
b = 15                  # Burak'ın gizli sayısı

A = pow(g, a, p)        # Ayşe gönderir: 5^6  mod 23 = 8
B = pow(g, b, p)        # Burak gönderir: 5^15 mod 23 = 19

s_ayse = pow(B, a, p)   # 19^6 mod 23
s_burak = pow(A, b, p)  # 8^15 mod 23
print("Açık kanalda görülen:", A, B)
print("Ortak sır:", s_ayse, s_burak)   # ikisi de 2
