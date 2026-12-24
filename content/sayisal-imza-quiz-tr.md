## Quiz {#imza-quiz}

**Soru 1**

Ayşe bir belgeyi hangi anahtarla imzalar?

A) Ayşe'nin açık anahtarı
B) Ayşe'nin özel anahtarı
C) Burak'ın açık anahtarı
D) Burak'ın özel anahtarı

**Soru 2**

Sayısal imza aşağıdakilerden hangisini sağlamaz?

A) Bütünlük
B) Kimlik doğrulama
C) İnkâr edilemezlik
D) Gizlilik

**Soru 3**

Belgenin kendisi yerine neden özeti imzalanır?

A) Belge gizli kalır
B) Yeni anahtar üretilir
C) Girdi kısalır, sahtecilik zorlaşır
D) Sertifika yenilenir

**Soru 4**

$n = 33$, $d = 7$ ve $h = 5$ ise RSA imzası $\sigma$ kaçtır?

A) 14
B) 16
C) 26
D) 5

**Soru 5**

$H(M_1) = H(M_2)$ olan iki belge bulunursa ne olur?

A) Özel anahtar bulunur
B) $M_1$ için atılan imza $M_2$ için de geçerli olur
C) İmza uzar
D) Sertifika iptal edilir

**Soru 6**

MAC'in sayısal imzadan temel farkı nedir?

A) Bütünlük sağlamaz
B) Daha yavaştır
C) Açık anahtar kullanır
D) İnkâr edilemezlik sağlamaz

**Soru 7**

ECDSA'da aynı $k$ iki imzada kullanılırsa ne olur?

A) Özel anahtar hesaplanabilir
B) İmza geçersiz olur
C) İmza kısalır
D) Hiçbir şey olmaz

**Soru 8**

RSA imzası için hangi dolgu önerilir?

A) OAEP
B) CBC
C) PSS
D) GCM

**Soru 9**

İmzanın ne zaman atıldığını güvenilir biçimde ne kanıtlar?

A) CRL
B) Zaman damgası
C) Bilgisayarın saati
D) PSS dolgusu

**Soru 10**

Hangisi kuantum bilgisayarlara karşı güvenli kabul edilir?

A) Ed25519
B) ECDSA
C) RSA-4096
D) ML-DSA

### Quiz Cevaplar {#imza-quiz-cevaplar}

1. B: İmzayı yalnızca Ayşe atabilmelidir, bu yüzden kendi özel anahtarını kullanır.
2. D: Belge açık gider, gerekirse ayrıca şifrelenir.
3. C: Özet, çarpma ve tersten hesaplama saldırılarını da bozar.
4. A: $5^7 \bmod 33 = 78125 \bmod 33 = 14$.
5. B: Flame, 2012'de MD5 çakışmasını bu şekilde kullandı.
6. D: Ortak anahtar iki tarafta da vardır.
7. A: PlayStation 3'te olduğu gibi, iki imzadan özel anahtar bulunur.
8. C: OAEP şifreleme içindir.
9. B: Zaman damgası otoritesi, özet ile tarihi birlikte imzalar.
10. D: Diğer üçü Shor algoritmasıyla kırılır.
