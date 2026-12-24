## Konu Özeti: Özet Fonksiyonları

Bu bölüm, derste kullanılan "Kriptografik Özet Fonksiyonları" sunumunun özetidir.

### Hangi soruları çözer?

- Bir sunucu, parolanın kendisini saklamadan kullanıcının parolayı bildiğini nasıl doğrular?
- Büyük bir dosyanın değişmediğini, iki kopyayı baştan sona karşılaştırmadan nasıl anlarız?

İki sorunun da cevabı, verinin kendisi yerine kısa ve sabit uzunlukta bir **özet** karşılaştırmaktır.
Özeti hesaplamak için dosyanın tamamı yine okunur, ama karşılaştırılan ve saklanan değer çok kısadır.

### Tek yönlülük ve sabit uzunluk

- **Tek yönlülük:** $f(x) = y$ hesaplamak kolay, $y$ değerinden $x$ değerini bulmak pratikte imkânsızdır.
  Karıştırılmış iki boyayı yeniden ayırmaya benzer.
- **Sabit uzunluk:** Girdi ne kadar uzun olursa olsun çıktının uzunluğu değişmez.
  Örneğin MD5, veriyi 512 bitlik bloklar hâlinde işler ve her zaman 128 bitlik (32 onaltılık basamak) bir özet üretir.

### Çığ etkisi

Girdideki tek bir bitlik değişiklik, çıktı bitlerinin **yaklaşık yarısını** öngörülemez biçimde değiştirmelidir.

| Girdi | MD5 özeti |
|---|---|
| `hello` | `5d41402abc4b2a76b9719d911017c592` |
| `Hello` | `8b1a9953c4611296a827abf8c47804d7` |

Bu örnekte girdide tek bit, çıktıda ise 128 bitin 63'ü değişmiştir.

### Üç güvenlik özelliği

| Özellik | Saldırganın elindeki | Zor olması gereken |
|---|---|---|
| Ön görüntü direnci | Yalnızca özet $h$ | $H(m) = h$ olan bir $m$ bulmak |
| İkinci ön görüntü direnci | $m_1$ ve özeti | Aynı özeti veren farklı bir $m_2$ bulmak |
| Çakışma direnci | Hiçbir şey, iki mesajı da kendisi seçer | $H(m_1) = H(m_2)$ olan herhangi iki farklı mesaj bulmak |

### Çakışmalar neden kaçınılmazdır?

**Güvercin yuvası ilkesi:** $n$ nesne $m$ yuvaya konuyorsa ve $n > m$ ise en az bir yuvada birden fazla nesne vardır.
Bir insanda en fazla yaklaşık 1 milyon saç teli bulunur, Londra'da ise 9 milyondan fazla kişi yaşar.
Öyleyse Londra'da saç teli sayısı aynı olan en az iki kişi vardır.

Özet fonksiyonlarında da olası girdiler sınırsız, çıktılar ise sınırlıdır.
Çakışmalar mutlaka vardır; güvenlik, onları bulmanın pratikte imkânsız olmasına dayanır.

**Doğum günü paradoksu:** 23 kişilik bir grupta iki kişinin doğum gününün aynı olma olasılığı yaklaşık %50'dir.
Aynı nedenle $n$ bitlik bir özette:

- Belirli bir özetin ön görüntüsünü bulmak yaklaşık $2^n$ deneme gerektirir.
- Herhangi bir çakışma bulmak yaklaşık $2^{n/2}$ deneme gerektirir.

Bu yüzden 256 bitlik bir özet fonksiyonu, çakışmalara karşı 128 bitlik güvenlik sağlar.

### Gerçek saldırılar

| Yıl | Olay |
|---|---|
| 2004 | MD5 için pratik çakışmalar bulundu. |
| 2012 | Flame zararlı yazılımı, MD5 çakışmasıyla sahte bir Microsoft imzası kullandı. |
| 2017 | SHAttered: SHA-1 için ilk gerçek çakışma, aynı özete sahip iki farklı PDF ile gösterildi. |

SHAttered'da iki dosyayı da saldırgan hazırlar.
Bu bir çakışma saldırısıdır: başkasına ait mevcut bir dosyanın eşini üretmek (ikinci ön görüntü) çok daha zordur.
Tehlike, zararsız dosyanın onaylatılması ve onayın aynı özete sahip zararlı dosya için de geçerli olmasıdır.

### Parolalara saldırı ve savunma

Saldırgan, ele geçirdiği parola özetlerini çözmek için zaman ile bellek arasında seçim yapar.

| Yöntem | Zaman | Bellek |
|---|---|---|
| Kaba kuvvet: her adayı o anda özetlemek | Çok yüksek | Neredeyse yok |
| Arama tablosu: özetleri önceden hesaplayıp saklamak | Çok düşük | Çok yüksek |
| Gökkuşağı tablosu | Orta | Orta |

**Gökkuşağı tablosu**, özetleme ile bir indirgeme fonksiyonunu ($R$) art arda uygulayarak zincirler kurar.
$R$ özeti tersine çevirmez, yalnızca özeti yeni bir parola adayına eşler.
Zincirin yalnızca başı ve sonu saklanır, aradaki değerler gerektiğinde yeniden hesaplanır.

**Tuzlama (salting):** Her parolaya özetlenmeden önce benzersiz ve rastgele bir değer (tuz) eklenir.
Böylece aynı parolalar farklı özetler üretir ve önceden hesaplanmış tablolar işe yaramaz.

| Tuz | Girdi | SHA-256 özetinin başı |
|---|---|---|
| Yok | `Password123` | `008c70392e3abfbd…` |
| `9f1c27ab` | tuz + `Password123` | `467058cca5090350…` |
| `03e8d45c` | tuz + `Password123` | `afc0a313771af84c…` |

Tuz gizli değildir, özetin yanında saklanır.
Tuz tek başına kaba kuvveti yavaşlatmaz.
MD5 ve SHA-256 gibi hızlı fonksiyonlarla saniyede milyarlarca aday denenebildiği için parolalarda bilerek yavaş tasarlanmış fonksiyonlar kullanılır.

### Hangi algoritma nerede?

| Algoritma | Uygun kullanım | Uygun olmayan kullanım |
|---|---|---|
| MD5, SHA-1 | Güvenlik gerektirmeyen işler: önbellek anahtarı, veritabanı parçalama | Parola, sayısal imza, sertifika, kötü niyetli değişikliğe karşı kontrol |
| SHA-256, SHA-3 | Dosya bütünlüğü, sertifikalar, sayısal imzalar | Tek başına parola saklama |
| Argon2id, bcrypt | Parola saklama | Büyük dosyaların özetini almak |
