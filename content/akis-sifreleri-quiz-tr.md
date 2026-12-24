## Quiz {#akis-quiz}

**Soru 1**

Bir akış şifreleme yöntemi (stream cipher) kusursuz gizliliğe sahip olabilir mi?

A) Evet, eğer PRG gerçekten "güvenliyse"
B) Hayır, kusursuz gizliliğe sahip şifreleme yöntemleri yoktur
C) Evet, her şifreleme yöntemi kusursuz gizliliğe sahiptir
D) Hayır, çünkü anahtar mesajdan daha kısadır

**Soru 2**

İki mesaj aynı anahtar akışıyla şifrelenirse $C_1 \oplus C_2$ neye eşittir?

A) Anahtar akışına
B) $M_1 \oplus M_2$ değerine
C) Sıfıra
D) Rastgele bir değere

**Soru 3**

Nonce için hangisi doğrudur?

A) Gizli tutulmalıdır
B) Her mesajda aynı olmalıdır
C) Aynı anahtarla tekrar kullanılmamalıdır
D) Mesajla aynı uzunlukta olmalıdır

**Soru 4**

Elmas, akış şifresiyle şifrelenmiş bir metnin 5. bitini çevirirse ne olur?

A) Açık metnin yalnızca 5. biti değişir
B) Açık metnin tamamı bozulur
C) Şifre çözme hata verir
D) Hiçbir şey değişmez

**Soru 5**

Bir akış şifresinde $M = 1010$ ve $C = 0110$ ise anahtar akışı nedir?

A) 0010
B) 1110
C) 0011
D) 1100

**Soru 6**

RC4'te KSA aşamasının görevi nedir?

A) Mesajı bloklara ayırmak
B) $S$ dizisini anahtara göre karıştırmak
C) Doğrulama etiketi üretmek
D) Nonce üretmek

**Soru 7**

Aşağıdakilerden hangisi WEP'in çökme nedenlerinden biri **değildir**?

A) IV değerinin yalnızca 24 bit olması
B) IV değerinin doğrudan anahtarın önüne eklenmesi
C) Bütünlük için CRC32 kullanılması
D) AES anahtarının çok kısa olması

**Soru 8**

Tek başına bir LFSR neden güvenli bir üreteç değildir?

A) Donanımda çok yavaştır
B) Doğrusal olduğu için az sayıda çıktı bitinden çözülebilir
C) Yalnızca 0 üretir
D) Anahtar kullanamaz

**Soru 9**

ChaCha20'nin temel işlemleri hangileridir?

A) Toplama, döndürme ve XOR
B) Çarpanlara ayırma ve üs alma
C) $S$ dizisinde takas
D) Eliptik eğri üzerinde toplama

**Soru 10**

Yeni bir uygulamada mesajları şifrelemek için hangisi seçilmelidir?

A) RC4
B) Yalnızca ChaCha20
C) ChaCha20-Poly1305
D) Tek bir LFSR

### Quiz Cevaplar {#akis-quiz-cevaplar}

1. D: Shannon'a göre anahtar en az mesaj kadar uzun olmalıdır.
2. B: Anahtar akışı kendisiyle XOR'lanınca sıfırlanır.
3. C: Nonce gizli değildir, ama aynı anahtarla tekrarlanırsa anahtar akışı da tekrarlanır.
4. A: Bu yüzden akış şifresinin yanında MAC gerekir.
5. D: $1010 \oplus 0110 = 1100$.
6. B: Anahtar akışını ise ikinci aşama olan PRGA üretir.
7. D: WEP, AES değil RC4 kullanıyordu.
8. B: $n$ bitlik bir LFSR için ardışık $2n$ çıktı biti yeterlidir.
9. A: Bu yapıya ARX denir.
10. C: Yalnızca ChaCha20 kullanılırsa mesaj fark edilmeden değiştirilebilir.
