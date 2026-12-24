# Kafes tabanlı şifrelemenin fikri (LWE). Değerler çok küçük, güvensiz
import secrets

Q, N, M = 97, 4, 12                  # mod, sır uzunluğu, denklem sayısı

def rastgele(k):
    return [secrets.randbelow(Q) for _ in range(k)]

def carpim(x, y):
    return sum(i * j for i, j in zip(x, y)) % Q

# Burak: gizli s, açık (A, b). Her denkleme küçük bir hata ekleniyor
s = rastgele(N)
A = [rastgele(N) for _ in range(M)]
b = [(carpim(satir, s) + secrets.choice([-1, 0, 1])) % Q for satir in A]

def sifrele(bit):                    # Ayşe rastgele satırları toplar
    secilen = [i for i in range(M) if secrets.randbelow(2)]
    u = [sum(A[i][j] for i in secilen) % Q for j in range(N)]
    v = (sum(b[i] for i in secilen) + bit * (Q // 2)) % Q
    return u, v

def coz(u, v):                       # 0'a mı yakın, Q/2'ye mi?
    fark = (v - carpim(u, s)) % Q
    return int(Q // 4 < fark < 3 * Q // 4)

mesaj = [1, 0, 1, 1, 0, 0, 1, 0]
print([coz(*sifrele(bit)) for bit in mesaj] == mesaj)
