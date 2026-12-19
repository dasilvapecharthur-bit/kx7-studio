"""Kinetic-typography doc renderer (style of the reference, 1080x1920, 30 fps).
usage: python3 render.py START END  -> frames written to frames/%05d.jpg
"""
import sys, json, math, random, os
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from beats import BEATS
W, H, FPS = 1920, 1080, 30
HERE = os.path.dirname(os.path.abspath(__file__))
ANTON = '/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
SUBF = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
TL = json.load(open(os.path.join(HERE, 'timeline.json')))   # [{start,end}] per beat
DUR = TL[-1]['end']
_fc = {}
def font(p, s):
    k = (p, s)
    if k not in _fc: _fc[k] = ImageFont.truetype(p, s)
    return _fc[k]
def hexc(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
TXT_W, TXT_D, TXT_R = hexc('#F8ECED'), hexc('#160108'), hexc('#E0102E')
GRAD = [(0, '#120003'), (.35, '#5A0213'), (.60, '#C4022C'), (.85, '#F07A90'), (1.0, '#FCE4E8')]
LUT = np.zeros((256, 3), np.float32)
for i in range(256):
    x = i / 255
    for j in range(len(GRAD) - 1):
        a, ca = GRAD[j]; b, cb = GRAD[j + 1]
        if a <= x <= b:
            t = (x - a) / (b - a); LUT[i] = np.array(hexc(ca)) * (1 - t) + np.array(hexc(cb)) * t
LUT = LUT.astype(np.uint8)
_img = {}
def duo(key, w=W, h=H, contrast=1.2, dark=1.0):
    k = (key, w, h, contrast, dark)
    if k in _img: return _img[k]
    im = Image.open(os.path.join(HERE, 'img', key + '.png')).convert('L')
    s = max(w / im.width, h / im.height); im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    l = (im.width - w) // 2; t = (im.height - h) // 2; im = im.crop((l, t, l + w, t + h))
    a = np.asarray(im).astype(np.float32)
    a = np.clip((a - 128) * contrast + 128, 0, 255) * dark
    out = LUT[a.astype(np.uint8)]
    _img[k] = out; return out

def radial(c0, c1, c2):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((xx - W / 2) / (W * .75)) ** 2 + ((yy - H / 2) / (H * .6)) ** 2)
    d = np.clip(d, 0, 1)[..., None]
    diag = ((xx + yy) / (W + H))[..., None]
    edge = np.array(hexc(c1)) * (1 - diag) + np.array(hexc(c2)) * diag
    return (np.array(hexc(c0)) * (1 - d) + edge * d).astype(np.float32)
_bg = {}
def bg(kind):
    if kind in _bg: return _bg[kind].copy()
    if kind == 'red': b = radial('#D60024', '#B2012E', '#C3001C')
    elif kind in ('space', 'streaks'):
        b = np.zeros((H, W, 3), np.float32) + np.array(hexc('#12010A'))
        neb = np.zeros((H // 8, W // 8), np.float32); rng = np.random.RandomState(4)
        for _ in range(9): cv2.circle(neb, (rng.randint(0, W // 8), rng.randint(0, H // 8)), rng.randint(20, 70), rng.uniform(.3, 1), -1)
        neb = cv2.GaussianBlur(neb, (0, 0), 25); neb = cv2.resize(neb, (W, H))[..., None]
        b = b + neb * (np.array(hexc('#3B0314')) - np.array(hexc('#12010A')))
    else: b = np.zeros((H, W, 3), np.float32) + np.array(hexc('#0A0004'))
    _bg[kind] = b; return b.copy()

STARS = [(random.Random(i).uniform(0, W), random.Random(i + 99).uniform(0, H), random.Random(i + 7).uniform(1, 3.2)) for i in range(70)]
def stars(img, t):
    for i, (x, y, r) in enumerate(STARS):
        a = .45 + .55 * (0.5 + 0.5 * math.sin(t * (1.3 + i % 5) + i))
        cv2.circle(img, (int(x), int(y)), int(r), (255 * a, 225 * a, 230 * a), -1, cv2.LINE_AA)
    for i in range(5):
        x, y = STARS[i * 11][:2]; s = 14 + 10 * (0.5 + 0.5 * math.sin(t * 2 + i))
        cv2.line(img, (int(x - s), int(y)), (int(x + s), int(y)), (255, 230, 235), 2, cv2.LINE_AA)
        cv2.line(img, (int(x), int(y - s)), (int(x), int(y + s)), (255, 230, 235), 2, cv2.LINE_AA)

def streaks(img, t):
    rng = random.Random(3)
    for i in range(380):
        a = rng.uniform(0, 2 * math.pi); sp = rng.uniform(.4, 1.6); ph = rng.uniform(0, 1)
        r0 = ((t * .9 * sp + ph) % 1.0) ** 2 * 1300; r1 = r0 + 40 + r0 * .35
        c = (W / 2, H * .45)
        p0 = (int(c[0] + math.cos(a) * r0), int(c[1] + math.sin(a) * r0)); p1 = (int(c[0] + math.cos(a) * r1), int(c[1] + math.sin(a) * r1))
        v = min(1, r0 / 400) * 255
        cv2.line(img, p0, p1, (v, v * .9, v * .92), 2, cv2.LINE_AA)

def planet(img, cx, cy, r, t):
    m = duo('mars', 1024, 1820, 1.3)
    src = m[int(1820 * .19):int(1820 * .19) + 1024 // 1, 0:1024]   # mars sits in upper part, crop square
    src = cv2.resize(m[260:260 + 900, 0:900], (2 * r, 2 * r))
    mask = np.zeros((2 * r, 2 * r), np.float32); cv2.circle(mask, (r, r), r - 2, 1, -1, cv2.LINE_AA)
    glow = np.zeros((H, W), np.float32); cv2.circle(glow, (int(cx), int(cy)), int(r * 1.05), 1, -1)
    glow = cv2.GaussianBlur(glow, (0, 0), 40)[..., None]
    img += glow * np.array([200, 10, 45]) * .6
    x0, y0 = int(cx - r), int(cy - r)
    xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + 2 * r), min(H, y0 + 2 * r)
    if xb <= xa or yb <= ya: return
    sm = mask[ya - y0:yb - y0, xa - x0:xb - x0][..., None]; ss = src[ya - y0:yb - y0, xa - x0:xb - x0].astype(np.float32)
    img[ya:yb, xa:xb] = img[ya:yb, xa:xb] * (1 - sm) + ss * sm

def ecg(d, y, prog, col, w=4, end_dot=True, flat=False):
    pts = []; n = 220
    for i in range(n):
        x = 60 + i * (W - 120) / (n - 1); u = i / n
        v = 0
        if not flat:
            ph = (u * 3) % 1
            if .40 < ph < .44: v = -40
            elif .44 < ph < .48: v = 150
            elif .48 < ph < .52: v = -230
            elif .52 < ph < .56: v = 60
        pts.append((x, y - v * .5))
    k = max(2, int(n * prog)); d.line(pts[:k], fill=col, width=w, joint='curve')
    if end_dot: x, yy = pts[k - 1]; d.ellipse((x - 11, yy - 11, x + 11, yy + 11), fill=(255, 255, 255))

def text_layer(word, sub, col, subcol, cy, maxw=1250, maxcap=235, metal=False, glint=None, cx=None):
    cx = W / 2 if cx is None else cx
    size = int(maxcap / .86)
    f = font(ANTON, size)
    while f.getlength(word) > maxw and size > 40: size -= 6; f = font(ANTON, size)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    tw = f.getlength(word); x0 = cx - tw / 2
    asc = f.getbbox('H')[1]; cap = f.getbbox('H')[3] - asc
    ytop = cy - cap / 2 - asc
    d.text((x0, ytop), word, font=f, fill=col + (255,))
    if metal or glint is not None:
        m = np.asarray(lay)[..., 3].astype(np.float32) / 255
        yy = np.arange(H, dtype=np.float32)[:, None]
        top, bot = cy - cap / 2, cy + cap / 2
        g = np.clip((yy - top) / max(1, bot - top), 0, 1)
        rgb = np.asarray(lay)[..., :3].astype(np.float32)
        if metal:
            met = (np.array([255, 255, 255]) * (1 - g[..., None]) + np.array([200, 184, 188]) * g[..., None]) * np.ones((1, W, 1))
            rgb = met
        if glint is not None and len(word) > 0:
            # chrome stripe on letter glint
            li = glint % len(word); xs = x0 + f.getlength(word[:li]); xe = x0 + f.getlength(word[:li + 1])
            if word[li] != ' ':
                xx = np.arange(W, dtype=np.float32)[None, :]
                inx = ((xx >= xs) & (xx < xe)).astype(np.float32)
                ch = 1 - np.abs(g - .5) * 2
                chrome = (np.array([42, 42, 42]) + (np.array([255, 255, 255]) - np.array([42, 42, 42])) * ch[..., None])
                rgb = rgb * (1 - inx[..., None]) + chrome * inx[..., None]
        lay = Image.fromarray(np.dstack([np.clip(rgb, 0, 255), m * 255]).astype(np.uint8), 'RGBA'); d = ImageDraw.Draw(lay)
    if sub:
        fs = font(SUBF, 34); sw = fs.getlength(sub)
        d.text((cx - sw / 2, cy + cap / 2 + 28), sub, font=fs, fill=subcol + (255,), stroke_width=2 if PHOTO[0] else 0, stroke_fill=(10, 0, 4))
    return lay, (x0, cy - cap / 2, x0 + tw, cy + cap / 2)

def counter_word(fx, k):
    _, a, b, suf = fx.split(':')
    a, b = float(a), float(b); e = 1 - (1 - min(1, k)) ** 3
    v = int(round(a + (b - a) * e))
    s = f'{v:,}' if b >= 1000 else str(v)
    return s + suf

def scene_frame(bi, lt, T):
    frag, word, sub, kind, imgk, els, fx = BEATS[bi]
    t_abs = TL[bi]['start'] + lt
    # ---------- background
    if kind == 'photo':
        z = 1.0 + .012 * lt + .06
        base = duo(imgk, int(W * z), int(H * z), 1.25, 1.0)
        hh, ww = base.shape[:2]; l = (ww - W) // 2; tp = (hh - H) // 2
        img = base[tp:tp + H, l:l + W].astype(np.float32)
        # darken lower for text legibility
        grad = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
        img *= (1 - .20 * np.clip((grad - .35) * 2, 0, 1))
    else:
        img = bg(kind)
        if kind in ('space', 'streaks'): stars(img, t_abs)
        if kind == 'streaks': streaks(img, lt)
    dark_on_red = kind == 'red'
    PHOTO[0] = kind == 'photo'
    col = TXT_D if dark_on_red else (TXT_R if (kind == 'black' and 'white' not in fx) else TXT_W)
    subcol = hexc('#150106') if dark_on_red else (240, 220, 224)
    cy = 470 if kind != 'photo' else 600
    CX = W / 2; MAXW = 1250
    if 'img_top' in els and imgk:
        it = duo(imgk, 760, 760, 1.3).astype(np.float32)
        m = np.zeros((760, 760), np.float32); cv2.circle(m, (380, 380), 340, 1, -1); m = cv2.GaussianBlur(m, (0, 0), 28)[..., None]
        y0 = 160; x0_ = 120; img[y0:y0 + 760, x0_:x0_ + 760] = img[y0:y0 + 760, x0_:x0_ + 760] * (1 - m) + it * m
        cy = 520; CX = 1360; MAXW = 860
    if 'planet_arc' in els: planet(img, W / 2, H + 560 - 30 * lt, 900, lt);
    if 'planet_low' in els: planet(img, 1500, 560, 300, lt); CX = 700; MAXW = 1000
    if 'planet_mid' in els: planet(img, W / 2, 500, 280, lt)
    pil = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(pil)
    if 'rings' in els:
        for i in range(5):
            r = ((lt * 220 + i * 120) % 600) + 40; a = int(255 * max(0, 1 - r / 640))
            cy0 = 900 if kind != 'photo' else 470
            d.ellipse((W / 2 - r, cy0 - r, W / 2 + r, cy0 + r), outline=(255, 235, 240) if kind != 'red' else (22, 1, 8), width=4)
    if 'ecg' in els: ecg(d, 860, min(1, lt / max(.4, T * .8)), TXT_D if dark_on_red else (240, 220, 224))
    if 'ecg_end' in els: ecg(d, 820, min(1, lt / max(.4, T * .7)), TXT_D)
    if 'flatline' in els: ecg(d, 860, min(1, lt / max(.4, T * .8)), (224, 16, 46), flat=True)
    if 'waves' in els or 'waves_white' in els:
        c = (22, 1, 8) if 'waves' in els and dark_on_red else (240, 220, 224)
        for j in range(3):
            pts = [(x, 850 + j * 40 + 30 * math.sin(x / 90 + lt * 2 + j) * math.sin(x / 300 + j)) for x in range(40, W - 39, 8)]
            d.line(pts, fill=c, width=3)
    if 'progress' in els or 'progress_full' in els:
        k = min(1, lt / max(.3, T * .85)); d.line((360, 880, W - 360, 880), fill=(22, 1, 8), width=4)
        x = 360 + (W - 720) * (k if 'progress_full' in els else k * .999)
        d.line((360, 880, x, 880), fill=(255, 255, 255), width=8); d.ellipse((x - 14, 866, x + 14, 894), fill=(255, 255, 255))
    for e in els:
        if e.startswith('battery'):
            _, a, b = e.split(':'); k = min(1, lt / max(.3, T * .8)); p = int(round(float(a) + (float(b) - float(a)) * (1 - (1 - k) ** 2)))
            bc = (22, 1, 8) if dark_on_red else (240, 220, 224)
            x0, y0, x1, y1 = W / 2 - 190, 700, W / 2 + 170, 840
            d.rectangle((x0, y0, x1, y1), outline=bc, width=10); d.rectangle((x1, y0 + 45, x1 + 28, y1 - 45), fill=bc)
            fw = (x1 - x0 - 36) * p / 100; d.rectangle((x0 + 18, y0 + 18, x0 + 18 + fw, y1 - 18), fill=(255, 255, 255) if p > 10 else ((22, 1, 8) if dark_on_red else (224, 16, 46)))
            fp = font(ANTON, 64); s = f'{p}%'; d.text(((W - fp.getlength(s)) / 2, y1 + 18), s, font=fp, fill=bc)
    if 'card' in els or 'card2' in els:
        lines = ['NASA / JPL', 'Opportunity sends its', 'last data to Earth.'] if 'card' in els else ['NEWS', '"My battery is low and', 'it\'s getting dark."']
        k = min(1, lt / .25); y0 = 60 + (1 - k) * 30
        d.rounded_rectangle((590, y0, 1330, y0 + 230), 18, fill=(246, 240, 241))
        d.text((630, y0 + 30), lines[0], font=font(SUBF, 28), fill=(150, 20, 40))
        nch = int(min(1, lt / 1.4) * 60) if 'card2' in els else 999
        for i, l in enumerate(lines[1:]):
            l = l[:max(0, nch - i * 22)]; d.text((630, y0 + 85 + i * 55), l, font=font(SUBF, 40), fill=(20, 2, 8))
    if 'numbers' in els:
        rng = random.Random(int(lt * 12))
        fn = font(SUBF, 30)
        for r in range(7):
            for c in range(4):
                d.text((420 + c * 300, 700 + r * 42 - (lt * 60) % 42), f'{rng.randint(0, 99999):05d}', font=fn, fill=(120, 10, 30))
    # ---------- disc occlusion: word drawn first then disc over it
    gl = None
    if int(t_abs / .45) % 2 == 0 and (t_abs % .45) < .1: gl = int(t_abs * 7)
    w = word
    for f_ in fx:
        if f_.startswith('count:'): w = counter_word(f_, lt / max(.3, T * .45))
    metal = 'metal' in fx or ('metal_num' in fx)
    lay, box = text_layer(w, sub, col if not metal else (255, 255, 255), subcol, cy, maxw=MAXW, metal=metal, glint=gl, cx=CX)
    if 'behind' in fx:   # word behind planet: keep only outside planet
        a = np.asarray(lay).copy(); m = np.zeros((H, W), np.uint8); cv2.circle(m, (W // 2, 500), 280, 1, -1)
        a[..., 3] = a[..., 3] * (1 - m); lay = Image.fromarray(a, 'RGBA')
    pil = pil.convert('RGBA'); pil.alpha_composite(lay)
    if 'disc' in els:
        d2 = ImageDraw.Draw(pil); r = 240; cxd = W / 2 + 430 - 25 * lt
        d2.ellipse((cxd - r, 470 - r, cxd + r, 470 + r), fill=(20, 0, 3, 255))
    if 'strike' in fx and lt > .35:
        d2 = ImageDraw.Draw(pil); x0, y0, x1, y1 = box; k = min(1, (lt - .35) / .25)
        yy = y0 + (y1 - y0) * .55; d2.line((x0 - 20, yy, x0 - 20 + (x1 - x0 + 40) * k, yy), fill=(248, 236, 237), width=22)
    out = np.asarray(pil.convert('RGB')).astype(np.float32)
    # ---------- glitch / rgb split
    if 'glitch' in fx and lt < .15 or ('rgb_end' in fx and T - lt < .12) or ('glitch' in fx and abs(lt - T * .6) < .05):
        rng = random.Random(int(lt * 30))
        for _ in range(5):
            y = rng.randint(250, 800); hh = rng.randint(20, 90); sh = rng.choice([-1, 1]) * rng.randint(40, 70)
            out[y:y + hh] = np.roll(out[y:y + hh], sh, axis=1)
        r = np.roll(out[..., 0], -14, axis=1); b = np.roll(out[..., 2], 14, axis=1); out[..., 0] = r; out[..., 2] = b
    # silhouette fade for photo exits
    if kind == 'photo' and T - lt < .22: out *= .55 + .45 * (T - lt) / .22
    # grain + vignette
    g = np.random.RandomState(int(t_abs * 30)).normal(0, 2.0 if kind != 'red' else 1.0, (H // 2, W // 2)).astype(np.float32)
    out += cv2.resize(g, (W, H))[..., None]
    return out

PHOTO = [False]
VIG = None
def frame(t):
    global VIG
    if VIG is None:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        VIG = (1 - .22 * np.clip(np.sqrt(((xx - W / 2) / (W * .7)) ** 2 + ((yy - H / 2) / (H * .7)) ** 2) - .35, 0, 1))[..., None]
    bi = 0
    for i, b in enumerate(TL):
        if t >= b['start']: bi = i
    lt = t - TL[bi]['start']; T = TL[bi]['end'] - TL[bi]['start']
    img = scene_frame(bi, lt, T) * VIG
    fi = int(round(lt * FPS))
    if fi < 6:   # impact zoom + blur + white flash
        z = [1.14, 1.085, 1.05, 1.03, 1.01, 1.0][fi]
        M = cv2.getRotationMatrix2D((W / 2, H / 2), 0, z); img = cv2.warpAffine(img, M, (W, H), borderMode=cv2.BORDER_REFLECT)
        if fi < 2: img = cv2.GaussianBlur(img, (0, 0), [8, 4][fi])
        fl = [.45, .20, .09, .03, 0, 0][fi]; img = img * (1 - fl) + 255 * fl
    return np.clip(img, 0, 255).astype(np.uint8)

if __name__ == '__main__':
    a, b = int(sys.argv[1]), int(sys.argv[2])
    os.makedirs(os.path.join(HERE, 'frames_yt'), exist_ok=True)
    N = int(DUR * FPS)
    for f in range(a, min(b, N)):
        im = frame(f / FPS)
        cv2.imwrite(os.path.join(HERE, 'frames_yt', f'{f:05d}.jpg'), im[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 94])
