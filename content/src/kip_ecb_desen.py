# Bir resmi ECB ve CTR ile şifreler (gerekli paket: pillow)
import secrets
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from PIL import Image, ImageDraw

N = 512
resim = Image.new("L", (N, N), 235)                 # açık gri zemin
ciz = ImageDraw.Draw(resim)
ciz.arc((156, 70, 356, 330), 180, 360, 90, 36)      # kilidin halkası
ciz.rectangle((156, 198, 191, 250), 90)
ciz.rectangle((321, 198, 356, 250), 90)
ciz.rounded_rectangle((106, 240, 406, 450), 24, 40)     # gövde
ciz.ellipse((230, 295, 282, 347), 235)              # anahtar deliği
ciz.polygon([(256, 320), (232, 400), (280, 400)], 235)

def sifrele(kip):                    # her piksel 1 bayt
    e = Cipher(algorithms.AES(secrets.token_bytes(16)), kip).encryptor()
    return Image.frombytes("L", (N, N), e.update(resim.tobytes()))

uclu = Image.new("L", (3 * N + 80, N), 255)
kipler = (modes.ECB(), modes.CTR(secrets.token_bytes(16)))
for i, r in enumerate([resim, *map(sifrele, kipler)]):
    uclu.paste(r, (i * (N + 40), 0))
uclu.save("ecb-desen.png")
