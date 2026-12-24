# Eğri mertebesi q ve r yerine küçük sayılar: yalnızca eğitim için
q, d, k, r = 101, 33, 7, 17     # d: özel anahtar, k: tekrarlanan sayı
h1, h2 = 20, 55                 # iki belgenin özeti

def s_hesapla(h):
    return pow(k, -1, q) * (h + r * d) % q

s1, s2 = s_hesapla(h1), s_hesapla(h2)

# Saldırgan yalnızca r, h1, h2, s1, s2 değerlerini biliyor
k_bulunan = (h1 - h2) * pow(s1 - s2, -1, q) % q
d_bulunan = (s1 * k_bulunan - h1) * pow(r, -1, q) % q
print(s1, s2, k_bulunan, d_bulunan)
