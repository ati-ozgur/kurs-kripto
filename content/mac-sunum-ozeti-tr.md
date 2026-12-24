## Konu Özeti: İleti Kimlik Doğrulama Kodları

Bu bölüm, derste kullanılan "İleti Kimlik Doğrulama Kodları (MAC)" sunumunun özetidir.

### Anahtarsız kontroller neden yetmez?

Ağlarda uzun süredir kullanılan bütünlük kontrolleri güvenlik için tasarlanmamıştır.

| Yöntem | Amacı | Saldırgan geçerli değer üretebilir mi? |
|---|---|---|
| CRC32 (Ethernet, 32 bit) | Rastgele iletim hatalarını yakalamak | Evet, algoritma herkese açık ve anahtarsız |
| Sağlama toplamı (TCP, 16 bit) | Rastgele iletim hatalarını yakalamak | Evet |
| Özet (SHA-256) | Verinin parmak izini çıkarmak | Evet, değiştirdiği mesajın özetini yeniden hesaplar |
| MAC | Kötü niyetli değişiklikleri yakalamak | Hayır, gizli anahtar gerekir |

Örneğin Elmas, "Ayşe'ye 100 TL gönder" mesajını "Elmas'a 1000 TL gönder" olarak değiştirip yeni özeti de kendisi hesaplayabilir.
Burak'ın kontrolü başarılı olur, çünkü özet değiştirilmiş mesajla eşleşir.
MAC kullanıldığında ise Elmas $K$ anahtarını bilmediği için geçerli bir etiket üretemez ve mesaj reddedilir.

### Biçimsel tanım

Bir MAC sistemi iki algoritmadan oluşur:

- **Etiket üretme:** $S(k, m) \to t$
- **Doğrulama:** $V(k, m, t) \to \{\text{kabul}, \text{ret}\}$

Doğru üretilen her etiket kabul edilmelidir.
Yani bütün $k$ anahtarları ve $m$ mesajları için:

$$V(k, m, S(k, m)) = \text{kabul}$$

Güvenlik ise ayrı bir koşuldur: $k$ anahtarını bilmeyen biri, daha önce görmediği bir mesaj için geçerli bir etiket üretememelidir.

### MAC neyi garanti eder?

| Güvence | MAC sağlar mı? | Açıklama |
|---|---|---|
| Bütünlük | Evet | Mesaj yolda değiştirilmedi. |
| Kimlik doğrulama | Evet | Mesajı, gizli anahtarı bilen biri üretti. |
| Gizlilik | Hayır | MAC mesajı şifrelemez, mesaj okunabilir. |
| İnkâr edilemezlik | Hayır | Anahtar iki tarafta da vardır, kodu hangisinin ürettiği kanıtlanamaz. |
| Yeniden oynatmaya karşı koruma | Tek başına hayır | Elmas, geçerli bir mesajı etiketiyle birlikte yeniden gönderebilir. |

MAC, sayısal imzaya göre çok daha hızlıdır.
Karşılığında tarafların anahtarı önceden güvenli biçimde paylaşması gerekir ve taraf sayısı arttıkça anahtar yönetimi zorlaşır.

### NIST onaylı MAC algoritmaları

| Algoritma | Temeli | Standart |
|---|---|---|
| HMAC | Özet fonksiyonu (ör. SHA-256, SHA-3) | FIPS 198-1 |
| CMAC | Blok şifre (ör. AES) | SP 800-38B (2005) |
| KMAC | Keccak / SHA-3, KMAC128 ve KMAC256 | SP 800-185 (2016) |

NIST, HMAC tanımını SP 800-224 belgesine taşımayı ve FIPS 198-1'i geri çekmeyi planlıyor.
Aralık 2026'da SP 800-224 NIST sitesinde hâlâ taslak olarak görünüyordu.

Kimlik doğrulamalı bir şifreleme kipi olan GCM, veri şifrelenmeden yalnızca MAC olarak da kullanılabilir.
Bu kullanıma **GMAC** denir.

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

### Blok şifreden MAC: CBC-MAC, ECBC ve CMAC

**Ham CBC-MAC**, mesajı CBC kipinde işler ve son bloğun çıktısını etiket olarak kullanır.
Mesaj uzunluğu değişebiliyorsa bu yapı güvenli değildir:

1. Elmas, tek blokluk $a_1$ mesajının etiketini görür: $t = F(k, a_1)$.
2. İkinci bloğu $a_2 = a_1 \oplus t$ olarak seçer.
3. İki blokluk $(a_1, a_2)$ mesajının etiketi yine $t$ olur:

$$F(k, t \oplus a_2) = F(k, t \oplus a_1 \oplus t) = F(k, a_1) = t$$

Elmas, anahtarı bilmeden yeni bir mesaj için geçerli bir etiket üretmiş olur.

| Yapı | Çözümü |
|---|---|
| ECBC | CBC çıktısını ikinci bir anahtarla bir kez daha şifreler. Bankacılıkta kullanılmıştır. |
| CMAC | Tek anahtardan alt anahtarlar türetir ve son bloğu bunlardan biriyle maskeler. |

### Paralel çalışan MAC: PMAC

ECBC, CMAC ve HMAC **sıralı** çalışır: bir blok bitmeden sonrakine geçilemez.

**PMAC** her bloğu konumuna bağlı bir değerle maskeleyip ayrı ayrı işler, sonra sonuçları birleştirir.

- **Paralel:** Bloklar aynı anda işlenebilir.
- **Artımlı:** Uzun bir mesajın tek bloğu değişirse yeni etiket, mesajın tamamı işlenmeden eski etiketten hesaplanabilir.

### Şifreleme ve MAC birlikte nasıl kullanılır?

Hem gizlilik hem bütünlük gerekiyorsa işlemlerin sırası önemlidir.

| Yöntem | Sıra | Değerlendirme |
|---|---|---|
| MAC-then-Encrypt (iç hata kodu) | Önce MAC, sonra ikisini birlikte şifrele | Eski SSL/TLS sürümlerinde kullanıldı, dolgu kâhini (padding oracle) saldırılarına yol açtı. |
| Encrypt-and-MAC | Mesajı şifrele, MAC'i açık mesajdan hesapla | Etiket açık mesaj hakkında bilgi sızdırabilir. |
| Encrypt-then-MAC (dış hata kodu) | Önce şifrele, sonra şifreli metnin MAC'ini hesapla | Önerilen sıra. Hatalı paket, şifre çözülmeden reddedilir. |

Günümüzde bu iki işi tek yapıda birleştiren kimlik doğrulamalı şifreleme (AEAD) algoritmaları tercih edilir, örneğin AES-GCM.
Bir sonraki bölümün konusu budur.

### Sık yapılan uygulama hataları

- **Aynı anahtarı kullanmak:** Şifreleme ve MAC için birbirinden bağımsız iki anahtar kullanılmalıdır.
- **Eksik kapsam:** Encrypt-then-MAC'te etiket, başlangıç vektörü (IV) dahil şifreli metnin tamamından hesaplanmalıdır.
- **Yeniden oynatmayı unutmak:** Mesaja sayaç veya nonce eklenmeli ve bu değer de MAC'e katılmalıdır.
- **Zayıf algoritma seçmek:** Yeni sistemlerde MD5 veya SHA-1 yerine SHA-256 gibi güncel bir özet fonksiyonu kullanılmalıdır.

### Uygulama alanları

- **Ağ protokolleri:** TLS ve IPsec paketlerin yolda değiştirilmesini MAC veya AEAD ile engeller.
- **Web ve API:** İmzalı çerezler, JWT'ler ve API istekleri HMAC kullanabilir.
  Kullanıcı `admin=true` yazarak çerezi değiştirirse etiket doğrulanmaz.
- **Finansal işlemler:** Bankalar arası ve ATM ile sunucu arası mesajlarda blok şifre tabanlı MAC'ler kullanılır.
- **Depolama:** Diskteki verinin veya uygulama kodunun yetkisiz değiştirildiği anlaşılır.
- **Araç anahtarları:** Kumanda, komutun yetkili anahtardan geldiğini MAC ile kanıtlar.
  Kaydedilen komutun yeniden oynatılması sayaçla önlenir.

### Tartışma soruları

1. Elmas, SHA-256 özetini yeniden hesaplayabildiği hâlde HMAC etiketini neden taklit edemez?
2. Encrypt-then-MAC'te alıcının önce etiketi doğrulaması performansı ve güvenliği nasıl etkiler?
3. Büyük bir dosyada tek bir blok değiştiğinde CMAC yerine PMAC kullanmanın yararı nedir?

::: {.callout-tip collapse="true"}
## Cevaplar

1. SHA-256 anahtarsızdır, herkes hesaplayabilir.
   HMAC için gizli anahtar gerekir ve Elmas bu anahtarı bilmez.
2. Hatalı paketler şifre çözülmeden atıldığı için zaman kazanılır.
   Değiştirilmiş şifreli metin hiç çözülmediği için dolgu kâhini gibi saldırılar da önlenir.
3. CMAC'te değişen bloktan sonraki bütün zincir yeniden hesaplanır.
   PMAC'te yeni etiket, eski etiket ve yalnızca değişen blok kullanılarak bulunur.
:::
