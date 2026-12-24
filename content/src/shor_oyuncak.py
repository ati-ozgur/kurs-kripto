# Shor algoritmasının fikri: periyot bulunursa RSA kırılır
from math import gcd

def periyot(a, n):           # kuantum bilgisayarın hızlandırdığı adım
    r, x = 1, a % n
    while x != 1:                    # burada tek tek deniyoruz
        r, x = r + 1, x * a % n
    return r

def carpanla(n):
    for a in range(2, n):
        if gcd(a, n) != 1:
            continue
        r = periyot(a, n)
        yari = pow(a, r // 2, n)
        if r % 2 == 0 and yari != n - 1:
            p = gcd(yari - 1, n)
            return a, r, p, n // p

print("15 =", carpanla(15))

# RSA bölümündeki örnek: Elmas yalnızca e, n ve c değerlerini görüyor
e, n, c = 17, 3233, 2790
a, r, p, q = carpanla(n)
print(f"a={a}, periyot={r}, p={p}, q={q}")
d = pow(e, -1, (p - 1) * (q - 1))    # artık özel anahtar hesaplanabilir
print("ozel anahtar:", d, " mesaj:", pow(c, d, n))
