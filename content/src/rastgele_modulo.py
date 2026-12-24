import secrets
from collections import Counter

# 256 olası baytın her biri % 100 ile hangi sayıya gidiyor?
sayim = Counter(bayt % 100 for bayt in range(256))
print("0-55 arasi :", {sayim[i] for i in range(56)}, "bayt")
print("56-99 arasi:", {sayim[i] for i in range(56, 100)}, "bayt")

def adil():                          # 200 ve üstünü at, yeniden dene
    while (bayt := secrets.token_bytes(1)[0]) >= 200:
        pass
    return bayt % 100

n = 100_000
hatali = sum(b % 100 < 56 for b in secrets.token_bytes(n)) / n
duzgun = sum(adil() < 56 for _ in range(n)) / n
hazir = sum(secrets.randbelow(100) < 56 for _ in range(n)) / n
print(f"0-55 orani: hatali {hatali:.2f}, "
      f"adil {duzgun:.2f}, randbelow {hazir:.2f}")
