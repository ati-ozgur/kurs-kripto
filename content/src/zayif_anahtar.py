from cryptography.hazmat.primitives.asymmetric import ec

egri = ec.SECP384R1()           # P-384: 384 bitlik eğri

def acik_anahtar(d):            # Q = d · G
    ozel = ec.derive_private_key(d, egri)
    return ozel.public_key().public_numbers()

# CA'nın sertifikada herkese gösterdiği açık anahtar
Q = acik_anahtar(4)
print("Q.x =", hex(Q.x)[:22] + "...")

# Saldırgan yalnızca Q'yu biliyor: 1, 2, 3, ... dener
for d in range(1, 256):
    if acik_anahtar(d) == Q:
        print("Özel anahtar bulundu: d =", d)
        break
