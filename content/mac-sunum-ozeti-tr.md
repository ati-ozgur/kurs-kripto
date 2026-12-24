## Konu Özeti: İleti Kimlik Doğrulama Kodları

Bu bölüm, derste kullanılan "İleti Kimlik Doğrulama Kodları (MAC)" sunumunun özetidir.

### MAC neyi garanti eder?

| Güvence | MAC sağlar mı? | Açıklama |
|---|---|---|
| Bütünlük | Evet | Mesaj yolda değiştirilmedi. |
| Kimlik doğrulama | Evet | Mesajı, gizli anahtarı bilen biri üretti. |
| Gizlilik | Hayır | MAC mesajı şifrelemez, mesaj okunabilir. |
| İnkâr edilemezlik | Hayır | Anahtar iki tarafta da vardır, kodu hangisinin ürettiği kanıtlanamaz. |
| Yeniden oynatmaya karşı koruma | Tek başına hayır | Elmas, geçerli bir mesajı etiketiyle birlikte yeniden gönderebilir. |

### Özet neden yetmez, anahtar neyi değiştirir?

1. **Yalnızca özet:** Elmas mesajı değiştirir ve yeni özeti kendisi hesaplar.
   Burak'ın kontrolü başarılı olur, çünkü özet değiştirilmiş mesajla eşleşir.
   Burak kandırılmıştır.
2. **MAC:** Elmas mesajı değiştirebilir, ama $K$ anahtarını bilmediği için geçerli bir etiket üretemez.
   Burak'ın hesapladığı etiket gelen etiketle eşleşmez ve mesaj reddedilir.

### NIST onaylı MAC algoritmaları

| Algoritma | Temeli | Standart | Tipik kullanım |
|---|---|---|---|
| HMAC | Özet fonksiyonu (ör. SHA-256) | FIPS 198-1 | İnternet protokolleri ve genel yazılım |
| CMAC | Blok şifre (ör. AES) | SP 800-38B | AES donanımı olan kısıtlı cihazlar |
| KMAC | Sünger yapısı (Keccak / SHA-3) | SP 800-185 | SHA-3 kullanan yeni sistemler |

### HMAC neden iki aşamalıdır?

Akla gelen ilk çözüm, anahtarı mesajın başına ekleyip özetlemektir: $H(K \| M)$.
SHA-256 gibi fonksiyonlarda bu yapı **uzunluk genişletme saldırısına** açıktır.
Elmas, $K$ anahtarını bilmeden mesajın sonuna veri ekleyip yeni mesaj için geçerli bir etiket hesaplayabilir.

HMAC, anahtarı iki farklı sabitle maskeler ve iki kez özetler:

$$\text{HMAC}(K, M) = H\big((K' \oplus opad) \,\|\, H((K' \oplus ipad) \,\|\, M)\big)$$

- $K'$: Özet fonksiyonunun blok uzunluğuna getirilmiş anahtar.
- **İç katman:** Maskelenmiş anahtar ile mesajı özetler.
- **Dış katman:** İç katmandan çıkan özeti, farklı biçimde maskelenmiş anahtarla **yeniden özetler**.

HMAC'in hiçbir adımında şifreleme yoktur.

### Şifreleme ve MAC birlikte nasıl kullanılır?

Hem gizlilik hem bütünlük gerekiyorsa işlemlerin sırası önemlidir.

| Yöntem | Sıra | Değerlendirme |
|---|---|---|
| MAC-then-Encrypt | Önce MAC, sonra ikisini birlikte şifrele | Eski SSL/TLS sürümlerinde kullanıldı, dolgu kâhini (padding oracle) saldırılarına yol açtı. |
| Encrypt-and-MAC | Mesajı şifrele, MAC'i açık mesajdan hesapla | Etiket açık mesaj hakkında bilgi sızdırabilir. |
| Encrypt-then-MAC | Önce şifrele, sonra şifreli metnin MAC'ini hesapla | Önerilen sıra. |

Alıcı, şifreyi çözmeden **önce** etiketi doğrulamalıdır.
Günümüzde bu iki işi tek yapıda birleştiren kimlik doğrulamalı şifreleme (AEAD) algoritmaları tercih edilir, örneğin AES-GCM.

### Gerçek dünyadan örnekler

- **Web ve API:** İmzalı çerezler ve JWT'ler HMAC kullanabilir.
  Kullanıcı `admin=true` yazarak çerezi değiştirirse etiket doğrulanmaz.
- **TLS:** Ağdaki paketlerin yolda değiştirilmesini engeller.
- **Finansal ağlar:** Bankalar arası ve ATM ile sunucu arası mesajlarda blok şifre tabanlı MAC'ler kullanılır.
- **Araç anahtarları:** Kumanda, komutun yetkili anahtardan geldiğini MAC ile kanıtlar.
  Kaydedilen komutun yeniden oynatılmasını önlemek için MAC'e her seferinde değişen bir sayaç veya nonce da katılmalıdır.

### Akılda kalacaklar

1. Şifreleme tek başına mesajın değiştirilmesini engellemez.
2. Özet, mesajın kimden geldiğini göstermez; kimlik doğrulamayı sağlayan gizli anahtardır.
3. Kendi yapınızı tasarlamayın: HMAC, CMAC veya KMAC kullanın, şifrelemeyle birlikte ise AEAD tercih edin.
