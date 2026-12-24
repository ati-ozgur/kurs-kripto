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
  Tek yönlü fonksiyonların gerçekten var olduğu matematiksel olarak kanıtlanmamıştır; bugün kullandıklarımız, uzun süredir kimsenin tersine çeviremediği fonksiyonlardır.
- **Sabit uzunluk:** Girdi ne kadar uzun olursa olsun çıktının uzunluğu değişmez.
  Örneğin MD5 her zaman 128 bitlik (32 onaltılık basamak) bir özet üretir.
- **Belirlenimcilik (determinizm):** Aynı girdi her zaman aynı özeti verir.

### Bir özet fonksiyonunun içi: MD5

MD5'i Ronald Rivest 1991'de tasarladı, 1992'de RFC 1321 ile yayımlandı.
Bugün güvenli değildir, ama yapısı özet fonksiyonlarının nasıl çalıştığını iyi gösterir.

1. **Dolgu:** Mesajın sonuna bir `1` biti ve uzunluk $\equiv 448 \pmod{512}$ olana kadar `0` bitleri eklenir.
   Kalan 64 bite mesajın özgün uzunluğu yazılır.
2. **Başlangıç durumu:** 32 bitlik dört değişken ($A, B, C, D$) sabit değerlerle başlatılır.
3. **Blokların işlenmesi:** Her 512 bitlik blok, dört turda toplam 64 adımdan geçer.
   Adımlarda mantıksal işlemler, modüler toplama ve bit döndürme kullanılır.
4. **Çıktı:** Son durumdaki $A, B, C, D$ değerleri yan yana yazılır ve 128 bitlik özet elde edilir.

SHA-1 ve SHA-2 de aynı genel yapıyı kullanır: dolgu, başlangıç durumu ve blok blok güncelleme.
SHA-3 ise farklı bir yapıya, sünger yapısına dayanır.

### Çığ etkisi

Girdideki tek bir bitlik değişiklik, çıktı bitlerinin **yaklaşık yarısını** öngörülemez biçimde değiştirmelidir.

| Girdi | MD5 özeti |
|---|---|
| `hello` | `5d41402abc4b2a76b9719d911017c592` |
| `Hello` | `8b1a9953c4611296a827abf8c47804d7` |

Bu örnekte girdide tek bit, çıktıda ise 128 bitin 63'ü değişmiştir.
Özetleri kendiniz de hesaplayabilirsiniz:

```bash
echo -n "hello" | md5sum
```

```python
import hashlib
print(hashlib.md5(b"hello").hexdigest())
```

`echo` komutundaki `-n` önemlidir: yazılmazsa satır sonu karakteri de özetlenir ve sonuç değişir.

### Üç güvenlik özelliği

| Özellik | Saldırganın elindeki | Zor olması gereken |
|---|---|---|
| Ön görüntü direnci | Yalnızca özet $h$ | $H(m) = h$ olan bir $m$ bulmak |
| İkinci ön görüntü direnci | $m_1$ ve özeti | Aynı özeti veren farklı bir $m_2$ bulmak |
| Çakışma direnci | Hiçbir şey, iki mesajı da kendisi seçer | $H(m_1) = H(m_2)$ olan herhangi iki farklı mesaj bulmak |

İkinci ön görüntü direncine zayıf çakışma direnci, çakışma direncine güçlü çakışma direnci de denir.

### Çakışmalar neden kaçınılmazdır?

**Güvercin yuvası ilkesi:** $n$ nesne $m$ yuvaya konuyorsa ve $n > m$ ise en az bir yuvada birden fazla nesne vardır.
Bir insanda en fazla yaklaşık 1 milyon saç teli bulunur, Londra'da ise 9 milyondan fazla kişi yaşar.
Öyleyse Londra'da saç teli sayısı aynı olan en az iki kişi vardır.

Özet fonksiyonlarında da olası girdiler sınırsız, çıktılar ise sınırlıdır.
Çakışmalar mutlaka vardır; güvenlik, onları bulmanın pratikte imkânsız olmasına dayanır.

**Doğum günü paradoksu:** Çakışma görmek için bütün yuvaların dolması gerekmez.
$k$ kişilik bir grupta en az iki kişinin doğum gününün aynı olma olasılığı şöyledir:

$$P = 1 - \frac{365 \cdot 364 \cdots (365 - k + 1)}{365^k}$$

| Kişi sayısı | Olasılık |
|---|---|
| 10 | %11,7 |
| 23 | %50,7 |
| 50 | %97,0 |
| 70 | %99,9 |

Olasılık hızla artar, çünkü önemli olan kişi sayısı değil, karşılaştırılan **çiftlerin** sayısıdır: 23 kişide 253 çift vardır.

Aynı nedenle $n$ bitlik bir özette:

- Belirli bir özetin ön görüntüsünü bulmak yaklaşık $2^n$ deneme gerektirir.
- Herhangi bir çakışma bulmak yaklaşık $2^{n/2}$ deneme gerektirir.

Bu yüzden 256 bitlik bir özet fonksiyonu, çakışmalara karşı 128 bitlik güvenlik sağlar.

### Gerçek saldırılar

| Yıl | Olay |
|---|---|
| 2004 | Wang ve arkadaşları MD5 için pratik çakışmalar yayımladı. |
| 2008 | Araştırmacılar MD5 çakışmasıyla, tarayıcıların güvendiği sahte bir CA sertifikası üretti. |
| 2012 | CA/Browser Forum kuralları yürürlüğe girdi: yeni TLS sertifikalarında MD5'e izin verilmiyor. |
| 2012 | Flame zararlı yazılımı, MD5 çakışmasıyla sahte bir Microsoft imzası kullandı. |
| 2017 | SHAttered: SHA-1 için ilk gerçek çakışma, aynı özete sahip iki farklı PDF ile gösterildi. |
| 2020 | "SHA-1 is a Shambles": SHA-1 için ilk seçilmiş önekli çakışma. |

İki tür çakışma saldırısı vardır:

- **Aynı önekli:** İki dosya aynı başlangıcı paylaşır, saldırgan yalnızca sonraki blokları ayarlar.
  SHAttered bu türdendir.
- **Seçilmiş önekli:** İki dosya, saldırganın seçtiği farklı içeriklerle başlayabilir.
  Sahte sertifika üretmeye uygun olduğu için çok daha tehlikelidir.
  2008'deki sahte CA sertifikası bu yöntemle üretildi.

Her iki türde de iki dosyayı saldırgan hazırlar.
Başkasına ait mevcut bir dosyanın eşini üretmek (ikinci ön görüntü) çok daha zordur.
Tehlike, zararsız dosyanın onaylatılması ve onayın aynı özete sahip zararlı dosya için de geçerli olmasıdır.

### Parolalara saldırı ve savunma

Saldırgan, ele geçirdiği parola özetlerini çözmek için zaman ile bellek arasında seçim yapar.

| Yöntem | Zaman | Bellek |
|---|---|---|
| Kaba kuvvet: her adayı o anda özetlemek | Çok yüksek | Neredeyse yok |
| Arama tablosu: özetleri önceden hesaplayıp saklamak | Çok düşük | Çok yüksek |
| Gökkuşağı tablosu | Orta | Orta |

**Sözlük saldırısı**, bütün olasılıklar yerine yaygın parolalardan oluşan bir listeyi dener.

**Gökkuşağı tablosu** (Oechslin, 2003), özetleme ile indirgeme fonksiyonlarını art arda uygulayarak zincirler kurar:

$$P_1 \xrightarrow{H} H_1 \xrightarrow{R_1} P_2 \xrightarrow{H} H_2 \xrightarrow{R_2} \cdots \xrightarrow{H} H_k$$

- **İndirgeme fonksiyonu** özeti tersine çevirmez, yalnızca özeti yeni bir parola adayına eşler.
  Her adımda farklı bir $R_i$ kullanılması zincirlerin birleşmesini azaltır; tablo adını buradan alır.
- **Saklama:** Zincirin yalnızca başı ($P_1$) ve sonu ($H_k$) saklanır, ara değerler silinir.
- **Arama:** Saldırgan, hedef özetten başlayıp zinciri sona kadar ilerletir.
  Ulaştığı değer tablodaki bir zincir sonuyla eşleşirse o zinciri başından yeniden hesaplar ve parolayı bulur.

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
| Argon2id, scrypt, bcrypt | Parola saklama | Büyük dosyaların özetini almak |

MD5 veri tekilleştirmede de hâlâ kullanılır.
Ancak dosyaları güvenilmeyen kişiler yükleyebiliyorsa, aynı özete sahip iki farklı dosya hazırlanabileceği için SHA-256 tercih edilmelidir.

### İleri okuma {#hash-ileri-okuma}

- N. Ferguson, B. Schneier, T. Kohno, *Cryptography Engineering*
- J. Katz, Y. Lindell, *Introduction to Modern Cryptography*
- P. Oechslin (2003), *Making a Faster Cryptanalytic Time-Memory Trade-Off*
- M. Stevens ve ark. (2017), *The First Collision for Full SHA-1*
- G. Leurent, T. Peyrin (2020), [SHA-1 is a Shambles](https://eprint.iacr.org/2020/014)
- RFC 1321 (MD5), NIST FIPS 180-4 (SHA-2), NIST FIPS 202 (SHA-3)
