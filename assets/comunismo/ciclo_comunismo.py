"""Il ciclo del comunismo - versione italiana MagnaVirtute (1440x1800)."""
import math, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, 'scripts')
from meme_lib import nf, draw_text, strip_acc, RED

W, H = 1440, 1800
BG = (246, 242, 234)
INK = (14, 14, 18)

c = Image.new('RGB', (W, H), BG)
# grana leggera
rng = np.random.default_rng(3)
g = rng.normal(0, 5, (H, W, 1))
c = Image.fromarray(np.clip(np.array(c).astype(float) + g, 0, 255).astype('uint8'))
d = ImageDraw.Draw(c)

# cornice rossa sottile
d.rectangle([22, 22, W - 23, H - 23], outline=RED, width=6)

# ---- titolo
draw_text(c, 'IL CICLO DEL [COMUNISMO]', (70, 70, W - 70, 220), 138, color=INK, valign='middle')
draw_text(c, 'SPOILER: FINISCE SEMPRE ALLO STESSO MODO', (70, 228, W - 70, 285), 44, color=(90, 90, 90), valign='middle')

# ---- Marx (dal disegno originale, ripulito e ingrandito x4)
m = np.array(Image.open('out/marx/up.png').convert('L')).astype(float)
m[200:300, :85] = 255          # resti di testo a sinistra
m[640:830, 690:] = 255         # resti di testo a destra
m = m[:850]
ink = np.clip((200 - m) / 140, 0, 1)        # 1 = inchiostro
alpha = Image.fromarray((ink * 255).astype('uint8'))
marx = Image.new('RGBA', alpha.size, INK + (255,))
marx.putalpha(alpha)
marx = marx.crop(marx.getbbox())
mh = 590
marx = marx.resize((int(marx.width * mh / marx.height), mh), Image.LANCZOS)

CX, CY = W // 2, 1000
RX, RY = 500, 520

# alone rosso tenue dietro Marx
halo = Image.new('L', (W, H), 0)
ImageDraw.Draw(halo).ellipse([CX - 330, CY - 330, CX + 330, CY + 330], fill=255)
halo = halo.filter(ImageFilter.GaussianBlur(60))
tint = Image.new('RGB', (W, H), (232, 205, 198))
c = Image.composite(tint, c, halo.point(lambda v: int(v * 0.75)))
d = ImageDraw.Draw(c)

c = c.convert('RGBA')
c.alpha_composite(marx, (CX - marx.width // 2 + 10, CY - marx.height // 2 + 10))
d = ImageDraw.Draw(c)

# ---- tappe (senso orario dall'alto)
steps = [
    ((720, 470), 600, 'CREA UNA NUOVA [UTOPIA] COMUNISTA'),
    ((1170, 700), 370, 'DERUBA O [UCCIDI] CHI HA SUCCESSO'),
    ((1170, 1240), 370, 'COSTRINGI GLI ALTRI A LAVORARE [GRATIS]'),
    ((720, 1500), 600, 'RESTA SENZA [CIBO]'),
    ((270, 1240), 370, 'MUORI DI [FAME]'),
    ((270, 700), 370, "DI' CHE NON ERA IL [VERO COMUNISMO]"),
]
for i, ((x, y), bw, t) in enumerate(steps):
    f = nf(52)
    from meme_lib import wrap
    n = len(wrap(t, f, bw)); th = n * 52 * 1.08
    top = y - th / 2
    r = 30; by = top - 44
    d.ellipse([x - r, by - r, x + r, by + r], fill=RED)
    d.text((x, by + 2), str(i + 1), font=nf(40), fill=(255, 255, 255), anchor='mm')
    draw_text(c, t, (x - bw / 2, top, x + bw / 2, top + th + 5), 52, color=INK, lh=1.08)


def arrow(p0, p1, ctrl, width=13):
    pts = []
    for k in range(41):
        s_ = k / 40
        pts.append(((1 - s_) ** 2 * p0[0] + 2 * (1 - s_) * s_ * ctrl[0] + s_ ** 2 * p1[0],
                    (1 - s_) ** 2 * p0[1] + 2 * (1 - s_) * s_ * ctrl[1] + s_ ** 2 * p1[1]))
    d.line(pts[:-4], fill=RED, width=width, joint='curve')
    (x1, y1), (x2, y2) = pts[-6], pts[-1]
    ang = math.atan2(y2 - y1, x2 - x1)
    L, Wd = 48, 27
    b = (x2 - math.cos(ang) * L, y2 - math.sin(ang) * L)
    p1_ = (b[0] + math.cos(ang + math.pi / 2) * Wd, b[1] + math.sin(ang + math.pi / 2) * Wd)
    p2_ = (b[0] - math.cos(ang + math.pi / 2) * Wd, b[1] - math.sin(ang + math.pi / 2) * Wd)
    d.polygon([(x2, y2), p1_, p2_], fill=RED)


arrow((1010, 445), (1150, 585), (1120, 450))
arrow((1310, 800), (1310, 1110), (1390, 955))
arrow((1150, 1370), (1000, 1490), (1140, 1480))
arrow((440, 1490), (290, 1370), (300, 1480))
arrow((130, 1110), (130, 800), (50, 955))
arrow((290, 585), (430, 445), (320, 450))

# ---- fascia finale
d.rectangle([22, H - 200, W - 23, H - 23], fill=(10, 10, 10))
draw_text(c, '...[E SI RICOMINCIA.] OGNI. SINGOLA. VOLTA.', (70, H - 190, W - 230, H - 95), 62, color=(255, 255, 255), valign='middle', align='left')
d.text((72, H - 72), 'IG: @MAGNAVIRTUTEITALIA', font=nf(30), fill=(165, 165, 165), anchor='lm')
d.text((W - 230, H - 72), 'IDEA ORIGINALE: SWADESHI BEING INDIAN', font=nf(20), fill=(110, 110, 110), anchor='rm')
logo = Image.open('work/logo_nuovo.png').convert('RGBA').resize((150, 150), Image.LANCZOS)
c.alpha_composite(logo, (W - 200, H - 187))

out = c.convert('RGB')
out.save('out/ciclo_comunismo.jpg', quality=95)
out.save('/mnt/user-data/outputs/ciclo_comunismo.jpg', quality=95)
print('ok')
