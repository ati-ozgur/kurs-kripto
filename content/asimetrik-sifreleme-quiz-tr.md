## Quiz {#asimetrik-quiz}

**Soru 1**

Ayşe, Burak'a gizli mesaj göndermek için hangi anahtarı kullanır?

A) Ayşe'nin özel anahtarı
B) Ayşe'nin açık anahtarı
C) Burak'ın açık anahtarı
D) Burak'ın özel anahtarı

**Soru 2**

RSA'nın güvenliği hangi problemin zorluğuna dayanır?

A) Ayrık logaritma
B) Çarpanlara ayırma
C) Sırt çantası
D) Özet çakışması

**Soru 3**

$p = 3$ ve $q = 11$ ise $\varphi(n)$ kaçtır?

A) 33
B) 30
C) 20
D) 14

**Soru 4**

Sayısal imza doğrulanırken hangi anahtar kullanılır?

A) İmzalayanın açık anahtarı
B) İmzalayanın özel anahtarı
C) Alıcının özel anahtarı
D) CA'nın özel anahtarı

**Soru 5**

Kuantum bilgisayarlara karşı hangisi güvenli kabul edilir?

A) RSA-4096
B) ECDSA
C) Diffie-Hellman
D) ML-KEM

**Soru 6**

Simetrik şifrelemenin asimetrik şifrelemeye göre temel avantajı nedir?

A) Anahtar dağıtımı kolaydır
B) Sayısal imza sağlar
C) Çok daha hızlıdır
D) Anahtar çifti kullanır

**Soru 7**

$e = 7$ ve $\varphi(n) = 40$ ise özel üs $d$ kaçtır?

A) 13
B) 33
C) 7
D) 23

**Soru 8**

Ders kitabı (dolgusuz) RSA'sının temel zayıflığı nedir?

A) Aynı mesaj hep aynı şifreli metni verir
B) Çözme işlemi yanlış sonuç verir
C) Anahtarı çok kısadır
D) Açık anahtarı gizlidir

**Soru 9**

Diffie-Hellman anahtar değişimi ne sağlar?

A) Mesajı doğrudan şifreler
B) Sayısal imza üretir
C) Güvensiz kanalda ortak bir gizli anahtar oluşturur
D) Sertifika üretir

**Soru 10**

Ortadaki adam saldırısına karşı, açık anahtarın sahibini ne doğrular?

A) Daha uzun bir RSA anahtarı
B) CA tarafından imzalanmış bir sertifika
C) AES-256
D) OAEP dolgusu

### Quiz Cevaplar {#asimetrik-quiz-cevaplar}

1. C: Şifreleme alıcının açık anahtarıyla yapılır.
2. B: Ayrık logaritma ise Diffie-Hellman ve ECC'nin temelidir.
3. C: $\varphi(33) = (3-1)(11-1) = 20$.
4. A: İmza özel anahtarla atılır, açık anahtarla doğrulanır.
5. D: Diğer üçü Shor algoritmasıyla kırılır, anahtarı büyütmek bunu çözmez.
6. C: Bu yüzden veri AES ile şifrelenir (hibrit yapı).
7. D: $7 \cdot 23 = 161 = 4 \cdot 40 + 1$.
8. A: OAEP dolgusu rastgelelik ekleyerek bunu çözer.
9. C: DH mesaj şifrelemez, yalnızca ortak bir sır üretir.
10. B: Sertifika, açık anahtarı bir kimliğe bağlar.
