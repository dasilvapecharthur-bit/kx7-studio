"""Cartoon 'thought' stickers drawn procedurally (2x supersampled), with white sticker rim and shadow."""
import math, random
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S2 = 1024                      # draw size (downsampled to 512)
OL = (30, 20, 38, 255)         # outline colour
LW = 22                        # outline width at 2x
FB = '/usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf'
def F(sz): return ImageFont.truetype(FB, sz)

def canvas(): im = Image.new('RGBA', (S2, S2), (0, 0, 0, 0)); return im, ImageDraw.Draw(im)
def C(h, a=255): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (a,)

def blob(cx, cy, rx, ry, n=48, wob=0.0, seed=0, rot=0.0):
    r = random.Random(seed); ph = [r.uniform(0, 6.28) for _ in range(3)]
    pts = []
    for i in range(n):
        a = i / n * 6.283
        k = 1 + wob * (math.sin(3 * a + ph[0]) * .5 + math.sin(5 * a + ph[1]) * .3 + math.sin(7 * a + ph[2]) * .2)
        x, y = math.cos(a) * rx * k, math.sin(a) * ry * k
        pts.append((cx + x * math.cos(rot) - y * math.sin(rot), cy + x * math.sin(rot) + y * math.cos(rot)))
    return pts

def shape(d, pts, fill, lw=LW): d.polygon(pts, fill=fill); d.line(pts + [pts[0]], fill=OL, width=lw, joint='curve')
def ell(d, box, fill, lw=LW): d.ellipse(box, fill=fill, outline=OL, width=lw)

def finish(im):
    """white sticker rim + soft shadow, downsample to 512"""
    a = np.array(im)[..., 3]
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (41, 41))
    rim = cv2.dilate(a, k)
    out = Image.new('RGBA', (S2, S2), (0, 0, 0, 0))
    sh = Image.fromarray(cv2.GaussianBlur(rim, (0, 0), 12)).point(lambda v: int(v * .45))
    out.paste((0, 0, 0, 255), (10, 22), sh)
    out.paste((255, 255, 255, 255), (0, 0), Image.fromarray(rim))
    out.alpha_composite(im)
    return out.resize((512, 512), Image.LANCZOS)

def gloss(d, box):  # small white highlight
    d.ellipse(box, fill=(255, 255, 255, 170))

# ------------------------------------------------------------------ stickers
def wetshoe():
    im, d = canvas()
    # puddle
    shape(d, blob(512, 800, 400, 90, wob=.25, seed=3), C('#7fb8d8'))
    # sole
    sole = [(180, 690), (860, 690), (900, 650), (880, 610), (170, 610), (140, 650)]
    shape(d, sole, C('#d8cfb0'))
    # upper (old brown sneaker)
    up = [(170, 615), (180, 470), (260, 380), (420, 360), (520, 440), (640, 470), (790, 500), (870, 560), (880, 612)]
    shape(d, up, C('#8a6a3a'))
    # mud stains + hole
    for (x, y, rx, ry, s) in ((330, 540, 70, 40, 1), (650, 560, 90, 35, 2), (480, 600, 60, 20, 4)):
        d.polygon(blob(x, y, rx, ry, wob=.4, seed=s), fill=C('#5a3f20'))
    ell(d, (720, 520, 790, 575), C('#ffd9b0'), 12)  # sock through hole
    # laces
    for i in range(4):
        x = 430 + i * 50; y = 410 + i * 20
        d.line([(x - 30, y - 10), (x + 30, y + 15)], fill=OL, width=14)
        d.line([(x - 30, y + 15), (x + 30, y - 10)], fill=C('#f4f4f4'), width=10)
    # tongue flap
    shape(d, [(260, 390), (300, 250), (380, 240), (420, 362)], C('#a07a48'))
    # drips
    for (x, y, s) in ((240, 720, 1.0), (520, 740, .8), (800, 700, 1.1), (380, 300, .7)):
        r = 26 * s
        shape(d, [(x, y - 2.2 * r), (x + r, y), (x, y + r), (x - r, y)], C('#5ab8ff'), 10)
    # stink lines
    for i, x in enumerate((300, 470, 640)):
        pts = [(x + 30 * math.sin(j * .6 + i), 330 - j * 22) for j in range(12)]
        d.line(pts, fill=C('#7ccf55'), width=26, joint='curve'); d.line(pts, fill=C('#b8f080'), width=10, joint='curve')
    # flies
    for (x, y) in ((260, 150), (720, 210), (560, 110)):
        ell(d, (x - 40, y - 45, x + 5, y - 5), C('#ffffff', 220), 8); ell(d, (x - 5, y - 45, x + 40, y - 5), C('#ffffff', 220), 8)
        ell(d, (x - 22, y - 18, x + 22, y + 22), C('#222222'), 8)
    return finish(im)

def gasstation():
    im, d = canvas()
    # pump body
    shape(d, [(300, 860), (300, 300), (330, 250), (630, 250), (660, 300), (660, 860)], C('#e8453a'))
    d.rounded_rectangle((350, 320, 610, 500), 30, fill=C('#e9f6ff'), outline=OL, width=LW)
    d.text((480, 410), '$$$', font=F(110), fill=C('#2a8a3a'), anchor='mm')
    d.rounded_rectangle((260, 840, 700, 900), 20, fill=C('#555566'), outline=OL, width=LW)
    d.rounded_rectangle((350, 560, 610, 640), 20, fill=C('#ffd23f'), outline=OL, width=16)
    d.text((480, 600), 'GAS', font=F(70), fill=OL, anchor='mm')
    # hose + nozzle
    d.line([(660, 420), (760, 440), (800, 560), (780, 700)], fill=OL, width=44, joint='curve')
    d.line([(660, 420), (760, 440), (800, 560), (780, 700)], fill=C('#333344'), width=24, joint='curve')
    shape(d, [(740, 690), (830, 690), (840, 760), (790, 790), (740, 760)], C('#ffd23f'))
    gloss(d, (330, 280, 380, 330))
    # sad pancakes in plastic wrap
    for k in range(3):
        y = 760 - k * 40
        ell(d, (60, y - 30, 280, y + 30), C('#e8b060'))
    shape(d, [(80, 620), (120, 600), (190, 615), (250, 600), (270, 640), (170, 650)], C('#ffd23f'))
    d.rounded_rectangle((40, 560, 300, 820), 40, outline=C('#bfe6ff', 200), width=10)
    d.line([(70, 590), (110, 760)], fill=C('#ffffff', 160), width=12)
    d.rounded_rectangle((90, 860, 250, 930), 12, fill=C('#ffffff'), outline=OL, width=12)
    d.text((170, 895), '-50%', font=F(48), fill=C('#e8453a'), anchor='mm')
    return finish(im)

def tumbleweed():
    im, d = canvas()
    shape(d, blob(512, 820, 380, 50, wob=.2, seed=9), C('#e8cf9a'))
    rng = random.Random(4)
    ell(d, (300, 380, 724, 804), C('#c89a5a'))
    for i in range(70):
        a1 = rng.uniform(0, 6.28); a2 = a1 + rng.uniform(1, 3); r1 = rng.uniform(60, 210); r2 = rng.uniform(60, 210)
        d.line([(512 + math.cos(a1) * r1, 592 + math.sin(a1) * r1), (512 + math.cos(a2) * r2, 592 + math.sin(a2) * r2)], fill=C('#7a5a2a'), width=9)
    for i in range(4):
        d.line([(120 + i * 30, 560 + i * 60), (250 + i * 20, 560 + i * 60)], fill=C('#ffffff', 200), width=16)
    for (x, y) in ((180, 760), (130, 720), (860, 770)):
        ell(d, (x - 30, y - 30, x + 30, y + 30), C('#e8d8b8'), 8)
    return finish(im)

def moldybread():
    im, d = canvas()
    shape(d, [(150, 700), (140, 520), (200, 400), (330, 330), (520, 300), (720, 330), (850, 420), (890, 540), (880, 700)], C('#c8843a'))
    for x in (330, 500, 670):
        d.line([(x - 50, 420), (x + 40, 360)], fill=C('#8a5422'), width=24)
    shape(d, [(150, 700), (880, 700), (870, 760), (160, 760)], C('#a86a2a'))
    for (x, y, rx, ry, s) in ((300, 520, 80, 60, 1), (600, 470, 110, 70, 2), (760, 600, 70, 60, 3), (450, 640, 60, 45, 5), (220, 640, 40, 30, 8)):
        shape(d, blob(x, y, rx, ry, wob=.45, seed=s), C('#7cc04a'), 12)
        for j in range(4):
            q = random.Random(s * 10 + j); xx = x + q.uniform(-rx * .5, rx * .5); yy = y + q.uniform(-ry * .5, ry * .5)
            d.ellipse((xx - 12, yy - 12, xx + 12, yy + 12), fill=C('#3a7a2a'))
    # price tag
    d.polygon([(560, 760), (900, 760), (930, 850), (900, 940), (560, 940)], fill=C('#fff2cf'), outline=OL)
    d.line([(560, 760), (900, 760), (930, 850), (900, 940), (560, 940), (560, 760)], fill=OL, width=16)
    d.text((745, 850), 'TUESDAY', font=F(64), fill=C('#d02020'), anchor='mm')
    for (x, y) in ((220, 230), (820, 260), (520, 170)):
        ell(d, (x - 40, y - 45, x + 5, y - 5), C('#ffffff', 220), 8); ell(d, (x - 5, y - 45, x + 40, y - 5), C('#ffffff', 220), 8)
        ell(d, (x - 22, y - 18, x + 22, y + 22), C('#222222'), 8)
    return finish(im)

def cucumber():
    im, d = canvas()
    shape(d, blob(512, 560, 210, 400, wob=.06, seed=2, rot=.25), C('#3f9a3a'))
    rng = random.Random(1)
    for i in range(22):
        a = rng.uniform(0, 6.28); r = rng.uniform(.2, .85)
        x = 512 + math.cos(a) * 180 * r; y = 560 + math.sin(a) * 360 * r
        d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=C('#2a7a2a'))
        d.ellipse((x - 6, y - 10, x + 4, y - 2), fill=C('#9ae07a'))
    gloss(d, (380, 280, 440, 420))
    # beanie with pompom (like Otto!)
    shape(d, [(330, 260), (360, 140), (512, 90), (660, 140), (690, 260)], C('#3c9a4e'))
    d.rounded_rectangle((310, 230, 710, 300), 30, fill=C('#2f8a42'), outline=OL, width=LW)
    ell(d, (460, 30, 560, 130), C('#ff8a2a'))
    # glasses
    for x in (420, 610):
        d.ellipse((x - 85, 360, x + 85, 530), fill=C('#ffffff', 230), outline=OL, width=26)
        ell(d, (x - 28, 420, x + 28, 480), C('#3a2416'), 10)
        d.ellipse((x - 10, 425, x + 8, 443), fill=C('#ffffff'))
    d.line([(505, 440), (525, 440)], fill=OL, width=24)
    # smile
    d.arc((400, 520, 620, 660), 20, 160, fill=OL, width=24)
    return finish(im)

def cookiejar():
    im, d = canvas()
    d.rounded_rectangle((230, 300, 790, 900), 120, fill=C('#cfeeff', 170), outline=OL, width=LW)
    rng = random.Random(5)
    for k in range(9):
        x = 330 + (k % 3) * 180 + rng.uniform(-20, 20); y = 830 - (k // 3) * 150 + rng.uniform(-15, 15)
        ell(d, (x - 90, y - 70, x + 90, y + 70), C('#d89a4a'), 14)
        for j in range(4):
            xx = x + rng.uniform(-50, 50); yy = y + rng.uniform(-35, 35)
            d.ellipse((xx - 14, yy - 12, xx + 14, yy + 12), fill=C('#5a3018'))
    d.line([(300, 380), (290, 760)], fill=C('#ffffff', 200), width=26)
    d.rounded_rectangle((260, 220, 760, 310), 40, fill=C('#e8453a'), outline=OL, width=LW)
    ell(d, (450, 150, 570, 240), C('#e8453a'))
    for (x, y, s) in ((150, 250, 1), (880, 380, .8), (860, 160, 1.2), (130, 600, .7)):
        r = 40 * s
        d.polygon([(x, y - r), (x + r * .3, y - r * .3), (x + r, y), (x + r * .3, y + r * .3), (x, y + r), (x - r * .3, y + r * .3), (x - r, y), (x - r * .3, y - r * .3)], fill=C('#ffd23f'), outline=OL)
    return finish(im)

def banana(t=0.0):
    im, d = canvas()
    cx, cy, R = 900, 520, 520
    outer, inner, mid = [], [], []
    for i in range(41):
        u = i / 40; a = math.radians(140 + 80 * u); w = 30 + 150 * math.sin(math.pi * u) ** .8
        outer.append((cx + math.cos(a) * (R + w), cy + math.sin(a) * (R + w)))
        inner.append((cx + math.cos(a) * (R - w * .6), cy + math.sin(a) * (R - w * .6)))
        mid.append((cx + math.cos(a) * (R + w * .5), cy + math.sin(a) * (R + w * .5)))
    shape(d, outer + inner[::-1], C('#ffd93a'))
    d.line(mid[6:35], fill=C('#f0b81a'), width=20, joint='curve')
    tip = outer[0]; d.rounded_rectangle((tip[0] - 30, tip[1] - 90, tip[0] + 30, tip[1] + 10), 14, fill=C('#6a4a1a'), outline=OL, width=12)
    e = outer[-1]; d.ellipse((e[0] - 28, e[1] - 10, e[0] + 28, e[1] + 40), fill=C('#5a3a1a'))
    fx, fy = cx + math.cos(math.radians(180)) * R, cy
    for dy in (-70, 70):
        ell(d, (fx - 40, fy + dy - 42, fx + 40, fy + dy + 42), C('#ffffff'), 14)
        ell(d, (fx - 30, fy + dy - 16, fx + 4, fy + dy + 16), C('#1a1a1a'), 6)
    d.chord((fx - 170, fy - 70, fx - 40, fy + 70), 90, 270, fill=C('#8a1a28'), outline=OL, width=16)
    ell(d, (fx - 60, fy - 150, fx - 10, fy - 110), C('#ff9aaa', 200), 0); ell(d, (fx - 60, fy + 110, fx - 10, fy + 150), C('#ff9aaa', 200), 0)
    for (x, y) in ((160, 200), (800, 160), (820, 760)):
        ell(d, (x - 40, y + 50, x + 20, y + 100), C('#2a2a3a'), 8)
        d.line([(x + 16, y + 75), (x + 16, y - 50), (x + 70, y - 20)], fill=C('#2a2a3a'), width=18)
    return finish(im.rotate(62, resample=Image.BICUBIC, center=(560, 520)))

def question():
    im, d = canvas()
    d.text((512, 520), '?', font=F(820), fill=C('#ff5a5a'), anchor='mm', stroke_width=26, stroke_fill=OL)
    d.text((240, 360), '?', font=F(260), fill=C('#ffd23f'), anchor='mm', stroke_width=16, stroke_fill=OL)
    d.text((820, 330), '?', font=F(300), fill=C('#5ab8ff'), anchor='mm', stroke_width=16, stroke_fill=OL)
    return finish(im)

def whitewall():
    im, d = canvas()
    d.rounded_rectangle((140, 220, 884, 820), 26, fill=C('#fbfbf8'), outline=OL, width=LW)
    for r in range(1, 6):
        y = 220 + r * 100; d.line([(150, y), (874, y)], fill=C('#e2e2dc'), width=8)
        for c in range(7):
            x = 160 + c * 110 + (55 if r % 2 else 0)
            d.line([(x, y - 100), (x, y)], fill=C('#e2e2dc'), width=8)
    # paint roller
    d.rounded_rectangle((600, 640, 900, 740), 40, fill=C('#ffffff'), outline=OL, width=LW)
    d.line([(750, 740), (750, 860), (690, 900), (690, 980)], fill=OL, width=28, joint='curve')
    d.line([(750, 740), (750, 860), (690, 900)], fill=C('#c0c0c8'), width=12)
    d.rounded_rectangle((660, 900, 720, 1010), 20, fill=C('#e8453a'), outline=OL, width=14)
    for (x, y) in ((260, 170), (420, 130), (330, 900)):
        d.text((x, y), '...', font=F(70), fill=C('#9a9aa8'), anchor='mm')
    return finish(im)

def storm():
    im, d = canvas()
    for (x, y, r) in ((360, 400, 190), (560, 340, 220), (720, 430, 170), (480, 480, 200)):
        d.ellipse((x - r - 11, y - r - 11, x + r + 11, y + r + 11), fill=OL)
    for (x, y, r) in ((360, 400, 190), (560, 340, 220), (720, 430, 170), (480, 480, 200)):
        d.ellipse((x - r, y - r, x + r, y + r), fill=C('#5a5a72'))
    bolt = [(520, 560), (430, 760), (520, 760), (450, 960), (660, 700), (560, 700), (630, 560)]
    shape(d, bolt, C('#ffe23a'))
    for (x, y) in ((250, 700), (780, 720)):
        d.text((x, y), '#@!', font=F(110), fill=C('#ff5a5a'), anchor='mm', stroke_width=12, stroke_fill=OL)
    return finish(im)

def brokenheart():
    im, d = canvas()
    def heart(dx, rot):
        pts = []
        for i in range(60):
            a = i / 60 * 6.283
            x = 16 * math.sin(a) ** 3; y = -(13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))
            pts.append((x, y))
        return pts
    hp = heart(0, 0)
    crack = [(0, -5), (-2, 0), (2, 4), (-1, 8), (1, 12), (0, 17)]
    left = [p for p in hp if p[0] <= 0] ; right = [p for p in hp if p[0] >= 0]
    def tr(pts, dx, rot):
        c, s = math.cos(rot), math.sin(rot)
        return [(512 + dx + (x * c - y * s) * 22, 520 + (x * s + y * c) * 22) for x, y in pts]
    L = sorted(left, key=lambda p: math.atan2(p[1], p[0]))
    shape(d, tr([(0, 17)] + [p for p in hp if p[0] < 0][::1] + [(0, -5)] + crack[1:-1][::-1], -40, -.15), C('#ff4a6b'))
    shape(d, tr([(0, -5)] + [p for p in hp if p[0] > 0] + [(0, 17)] + crack[1:-1], 40, .15), C('#ff4a6b'))
    gloss(d, (300, 300, 380, 380))
    return finish(im)

def smirk():
    im, d = canvas()
    ell(d, (162, 162, 862, 862), C('#ffd23f'))
    d.line([(300, 400), (440, 430)], fill=OL, width=30); d.line([(580, 430), (720, 400)], fill=OL, width=30)
    for x in (380, 640):
        d.chord((x - 70, 430, x + 70, 560), 0, 180, fill=C('#ffffff'), outline=OL, width=16)
        ell(d, (x - 12, 470, x + 40, 530), C('#1a1a1a'), 6)
    d.arc((380, 560, 760, 720), 10, 120, fill=OL, width=30)
    d.text((820, 200), '$', font=F(220), fill=C('#3aa64a'), anchor='mm', stroke_width=14, stroke_fill=OL)
    gloss(d, (260, 250, 340, 330))
    return finish(im)

def cookie_kids():
    return cookiejar()

MAKERS = dict(wetshoe=wetshoe, gas=gasstation, tumbleweed=tumbleweed, bread=moldybread, cucumber=cucumber,
              cookies=cookiejar, banana=banana, question=question, wall=whitewall, storm=storm, heart=brokenheart, smirk=smirk)
_C = {}
def get(name):
    if name not in _C:
        _C[name] = MAKERS[name]()
    return _C[name]

if __name__ == '__main__':
    ims = [get(n) for n in MAKERS]
    sheet = Image.new('RGBA', (512 * 4, 512 * 3), (90, 150, 210, 255))
    for i, im in enumerate(ims): sheet.alpha_composite(im, ((i % 4) * 512, (i // 4) * 512))
    sheet.convert('RGB').resize((1024, 768)).save('/home/claude/ep3/stickers.png')
