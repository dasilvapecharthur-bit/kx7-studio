"""Space/Legends Stories renderer v2 — dynamic edition.
FMT=yt (1920x1080) | tt (1080x1920).  usage: FMT=yt python3 render2.py START END
Layers: background (video clip duotone / red / space / black + motifs) with camera move,
text (kinetic per-letter entrance, parallax), overlays (speed lines, embers, sparks, flashes, light leaks, grain),
transitions between beats (impact flash-zoom, whip-pan, zoom-through, glitch, black dip), shakes.
"""
import sys, json, math, random, os, glob
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from beats import BEATS
FMT = os.environ.get('FMT', 'yt')
W, H = (1920, 1080) if FMT == 'yt' else (1080, 1920)
FPS = 30
ANTON = '/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
SUBF = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
TL = json.load(open(os.path.join(HERE, 'timeline.json'))); DUR = TL[-1]['end']
import re as _re
def _kw():
    raw = [x for x in json.load(open(os.path.join(HERE, 'words_t.json'))) if x['type'] == 'word']
    w = []; inb = False
    for x in raw:
        t = x['text']
        if t.startswith('['): inb = True
        if not inb and _re.sub(r'[^A-Za-z0-9]', '', t): w.append(x)
        if t.endswith(']'): inb = False
    out = {}; lead = {}; i = 0
    for bi, b in enumerate(BEATS):
        toks = [t for t in b[0].split() if _re.sub(r'[^A-Za-z0-9]', '', t)]
        ws = w[i:i + len(toks)]; i += len(toks)
        d = 0.0; ld = ''
        if not any(f.startswith('count:') for f in b[6]) and b[1] not in ('9', '9.', '9.5', '9.58'):
            tgt = _re.sub(r'[^a-z]', '', b[1].split()[0].lower())
            js = [j for j, x in enumerate(ws) if tgt and _re.sub(r'[^a-z]', '', x['text'].lower()) == tgt]
            if not js: js = [j for j, x in enumerate(ws) if len(_re.sub(r'[^A-Za-z]', '', x['text'])) >= 2 and _re.sub(r'[^A-Za-z]', '', x['text']).isupper()]
            for j in js[:1]:
                x = ws[j]
                if True:
                    d = x['start'] - TL[bi]['start'] - .06
                    ld = ' '.join(t.strip('.,?:') for t in toks[max(0, j - 3):j]).upper()
                    if any(n in ld.lower() for n in ('nineteen', 'sixty', 'thousand', 'eighteen', 'twenty', '-')) or len(ld) < 3: ld = b[2].upper()
                    break
        if d < .3: d, ld = 0.0, ''
        out[bi] = d; lead[bi] = ld
    return out, lead
KW, LEAD = _kw()
CAP = int(min(.23 * H, .30 * W)); MAXW = int(.74 * W); CY = int(H * (.46 if FMT == 'yt' else .42))
U = min(W, H) / 1080.0          # unit scale for decorations
_fc = {}
def font(p, s):
    k = (p, int(s))
    if k not in _fc: _fc[k] = ImageFont.truetype(p, int(s))
    return _fc[k]
def hexc(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def ease(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)
def eout(x): x = min(1, max(0, x)); return 1 - (1 - x) ** 3
def eback(x, s=1.6): x = min(1, max(0, x)) - 1; return 1 + (s + 1) * x ** 3 + s * x ** 2
TXT_W, TXT_D, TXT_R = hexc('#F4F1EA'), hexc('#0A0A0A'), hexc('#FF2A2A'); YEL = hexc('#FFC400')
GRAD = [(0, '#0E0003'), (.30, '#4A0210'), (.55, '#B8022A'), (.80, '#F06A84'), (1.0, '#FFE8EC')]
LUT = np.zeros((256, 3), np.float32)
for i in range(256):
    x = i / 255
    for j in range(len(GRAD) - 1):
        a, ca = GRAD[j]; b, cb = GRAD[j + 1]
        if a <= x <= b: t = (x - a) / (b - a); LUT[i] = np.array(hexc(ca)) * (1 - t) + np.array(hexc(cb)) * t
LUT = LUT.astype(np.uint8)

# ---------------------------------------------------------------- video clips (pre-extracted gray frames)
CW, CH = int(W * 1.12) // 2 * 2, int(H * 1.12) // 2 * 2
def clip_frames(key):
    d = os.path.join(HERE, 'cache', f'{FMT}_{key}')
    if not os.path.isdir(d):
        os.makedirs(d, exist_ok=True)
        vf = f"scale={CW}:{CH}:force_original_aspect_ratio=increase,crop={CW}:{CH}"
        os.system(f"ffmpeg -v error -y -i {os.path.join(HERE, 'clips', key + '.mp4')} -vf {vf} -q:v 3 {d}/%04d.jpg")
    return sorted(glob.glob(d + '/*.jpg'))
_clips = {}
_stills = {}
def clip_gray(key, t, speed=.6):
    p = os.path.join(HERE, 'img', key + '.png')
    if os.path.exists(p):
        if key not in _stills:
            g = cv2.imread(p, cv2.IMREAD_COLOR)[..., ::-1]; s = max(CW / g.shape[1], CH / g.shape[0])
            g = cv2.resize(g, (int(g.shape[1] * s) + 1, int(g.shape[0] * s) + 1), interpolation=cv2.INTER_AREA)
            y0 = (g.shape[0] - CH) // 2; x0 = (g.shape[1] - CW) // 2; _stills[key] = g[y0:y0 + CH, x0:x0 + CW]
        return _stills[key]
    if key not in _clips: _clips[key] = clip_frames(key)
    fr = _clips[key]; n = len(fr)
    i = int(t * 25 * speed) % (2 * n - 2) if n > 1 else 0
    if i >= n: i = 2 * n - 2 - i
    return cv2.imread(fr[i], cv2.IMREAD_COLOR)[..., ::-1]
def grade(c, contrast=1.18, lift=1.0):
    x = c.astype(np.float32) / 255
    l = x.mean(2, keepdims=True); x = l + (x - l) * .55                       # desaturate
    x = np.clip((x - .5) * contrast + .5, 0, 1) ** 1.08 * lift
    lw = np.clip(1 - l * 2, 0, 1); hi = np.clip(l * 2 - 1, 0, 1)
    x = x + lw * np.array([-.01, .03, .05]) + hi * np.array([.06, .025, -.04])  # teal shadows / amber highlights
    return np.clip(x, 0, 1) * 255
def duo(g, contrast=1.35, lift=1.05):
    a = np.clip((g.astype(np.float32) - 110) * contrast + 118, 0, 255) * lift
    return LUT[np.clip(a, 0, 255).astype(np.uint8)].astype(np.float32)

# ---------------------------------------------------------------- backgrounds
def radial(c0, c1):
    yy, xx = np.mgrid[0:CH, 0:CW].astype(np.float32)
    d = np.clip(np.sqrt(((xx - CW / 2) / (CW * .7)) ** 2 + ((yy - CH / 2) / (CH * .7)) ** 2), 0, 1)[..., None]
    return np.array(hexc(c0)) * (1 - d) + np.array(hexc(c1)) * d
_bg = {}
def base_bg(kind):
    if kind not in _bg:
        if kind == 'red': b = radial('#E0042A', '#7A0018')
        elif kind == 'warn':
            b = radial('#FFC400', '#C98A00').astype(np.float32)
            for y0, y1 in ((0, int(CH * .12)), (int(CH * .88), CH)):
                band = b[y0:y1]; yy, xx = np.mgrid[y0:y1, 0:CW]
                band[((xx + yy) // int(70 * U)) % 2 == 0] = (12, 12, 12)
        elif kind == 'space':
            b = radial('#2A0410', '#08010A'); rng = np.random.RandomState(4)
            for _ in range(160):
                x, y, r = rng.randint(0, CW), rng.randint(0, CH), rng.uniform(.6, 2.4) * U
                cv2.circle(b, (x, y), max(1, int(r)), (255, 225, 232), -1, cv2.LINE_AA)
        else: b = radial('#1C1C1E', '#030303')
        _bg[kind] = b.astype(np.float32)
    return _bg[kind].copy()

# ---------------------------------------------------------------- helpers
def screen(a, b): return 255 - (255 - a) * (255 - b) / 255
def glow_blob(img, cx, cy, r, col, alpha):
    h, w = img.shape[:2]; q = 8
    m = np.zeros((h // q, w // q), np.float32); cv2.circle(m, (int(cx / q), int(cy / q)), max(1, int(r / q)), 1, -1)
    m = cv2.resize(cv2.GaussianBlur(m, (0, 0), r * .6 / q), (w, h))[..., None] * alpha
    return screen(img, m * np.array(col, np.float32))
def rnd(seed): return random.Random(seed)

def speedlines(img, t, dens=1.0, seed=1):
    rng = rnd(seed); ov = np.zeros_like(img)
    for i in range(int(170 * dens)):
        y = rng.uniform(0, H); L = rng.uniform(80, 650) * U; sp = rng.uniform(2200, 4200) * U; ph = rng.uniform(0, 1)
        x = W + 300 - ((t * sp + ph * (W + 900)) % (W + 900)); th = rng.choice([1, 2, 2, 3, 4])
        a = rng.uniform(.25, .85)
        cv2.line(ov, (int(x), int(y)), (int(x + L), int(y)), (255 * a, 230 * a, 236 * a), th, cv2.LINE_AA)
    return screen(img, ov)
def embers(img, t, seed=2, n=90):
    rng = rnd(seed); ov = np.zeros_like(img)
    for i in range(n):
        x0 = rng.uniform(0, W); sp = rng.uniform(40, 130) * U; ph = rng.uniform(0, 1); r = rng.uniform(1.5, 4.5) * U
        y = H + 20 - ((t * sp + ph * (H + 40)) % (H + 40)); x = x0 + 30 * U * math.sin(t * 1.3 + i)
        a = .4 + .6 * abs(math.sin(t * 3 + i))
        cv2.circle(ov, (int(x), int(y)), max(1, int(r)), (255 * a, 120 * a, 140 * a), -1, cv2.LINE_AA)
    ov = cv2.GaussianBlur(ov, (0, 0), 1.2)
    return screen(img, ov * 1.3)
def sparks(img, lt, cx, cy, seed=3, n=70):
    if lt > .7: return img
    rng = rnd(seed); ov = np.zeros_like(img)
    for i in range(n):
        a = rng.uniform(0, 2 * math.pi); v = rng.uniform(700, 1700) * U; tt = lt
        x = cx + math.cos(a) * v * tt; y = cy + math.sin(a) * v * tt + 1300 * U * tt * tt
        x2 = x - math.cos(a) * v * .025; y2 = y - math.sin(a) * v * .025
        al = max(0, 1 - lt / .7)
        cv2.line(ov, (int(x), int(y)), (int(x2), int(y2)), (255 * al, 235 * al, 200 * al), max(1, int(3 * U)), cv2.LINE_AA)
    return screen(img, cv2.GaussianBlur(ov, (0, 0), 1) * 1.5)
def flashes(img, t, seed=5):
    rng = rnd(seed + int(t * 12)); ov = np.zeros_like(img)
    for i in range(14):
        if rng.random() < .55:
            x, y = rng.uniform(0, W), rng.uniform(0, H * .55); r = rng.uniform(6, 16) * U
            cv2.circle(ov, (int(x), int(y)), int(r), (255, 255, 255), -1, cv2.LINE_AA)
    return screen(img, cv2.GaussianBlur(ov, (0, 0), 6 * U) * 2.2)
def lightleak(img, lt, seed=7):
    rng = rnd(seed); cx = -W * .2 + (W * 1.4) * eout(lt / 1.4); cy = H * rng.uniform(.2, .8)
    img = glow_blob(img, cx, cy, 420 * U, (255, 60, 90), .55)
    return glow_blob(img, cx + 200 * U, cy - 120 * U, 260 * U, (255, 210, 220), .35)
def anamorphic(img, cx, cy, a=.7):
    ov = np.zeros_like(img); cv2.line(ov, (0, int(cy)), (W, int(cy)), (255, 120, 140), max(2, int(5 * U)))
    ov = cv2.GaussianBlur(ov, (0, 0), 5 * U) * a
    return screen(img, ov)

# ---------------------------------------------------------------- background motifs (drawn on oversize canvas CW x CH)
def motifs(img, els, lt, T, kind, word, bi):
    ox, oy = (CW - W) / 2, (CH - H) / 2
    dark = kind == 'red'
    for e in els:
        if e.startswith('bignum'):
            txt = e.split(':', 1)[1] if ':' in e else word
            f = font(ANTON, H * .95); tw = f.getlength(txt)
            if tw > CW * .95: f = font(ANTON, H * .95 * CW * .95 / tw); tw = f.getlength(txt)
            m = Image.new('L', (CW, CH), 0); md = ImageDraw.Draw(m)
            md.text((CW / 2 - tw / 2 + 60 * U - 45 * U * lt, CH / 2 - H * .62), txt, font=f, fill=255)
            a = np.asarray(m).astype(np.float32)[..., None] / 255 * (.10 if dark else .08)
            img = img * (1 - a) + (np.array([0, 0, 0]) if dark else np.array([255, 235, 240])) * a
    pil = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(pil, 'RGBA')
    ink = (22, 1, 8, 255) if dark else (248, 236, 237, 255)
    for e in els:
        if e.startswith('ticker'):
            txt = e.split(':', 1)[1] * 8; f = font(SUBF, 30 * U)
            for row, sgn in ((oy + 40 * U, -1), (oy + H - 80 * U, 1)):
                x = ox - 600 * U + sgn * ((lt * 140 * U) % (600 * U))
                d.text((x, row), txt, font=f, fill=(ink[0], ink[1], ink[2], 110))
        if e == 'lanes':
            for i in range(9):
                xb = ox + W / 2 + (i - 4) * 260 * U; xt = ox + W / 2 + (i - 4) * 40 * U
                d.line((xt, oy + H * .35, xb, oy + H), fill=(255, 255, 255, 70), width=max(2, int(3 * U)))
            for k in range(6):
                yy = oy + H * .35 + ((lt * .9 + k / 6) % 1) ** 2 * H * .65
                d.line((ox, yy, ox + W, yy), fill=(255, 255, 255, 40), width=2)
        if e in ('spine', 'spine_dark'):
            col = (248, 236, 237, 255) if e == 'spine' else (22, 1, 8, 255)
            k = eout(lt / max(.3, T * .7)); n = 16; cx = ox + (W * .89 if FMT == 'yt' else W * .5); y0 = oy + H * (.12 if FMT == 'yt' else .55); hgt = H * (.78 if FMT == 'yt' else .38)
            for i in range(int(n * k)):
                u = i / (n - 1); x = cx + 70 * U * math.sin(u * math.pi * 1.6 + .4); y = y0 + u * hgt
                d.rounded_rectangle((x - 34 * U, y - 11 * U, x + 34 * U, y + 11 * U), 6, fill=col)
                if i: px = cx + 70 * U * math.sin((i - 1) / (n - 1) * math.pi * 1.6 + .4); d.line((px, y - hgt / (n - 1), x, y), fill=col, width=max(2, int(5 * U)))
        if e == 'scan':
            yy = oy + (lt * .8 % 1) * H; d.rectangle((ox, yy - 3, ox + W, yy + 3), fill=(255, 255, 255, 90))
        if e == 'legbars':
            k = eout(lt / .6); bw = 70 * U; base = oy + H * .92; hgt = H * .42
            for j, (lab, sh) in enumerate((('L', 0), ('R', 1))):
                x = ox + W / 2 + (j * 2 - 1) * 180 * U * (2.6 if FMT == 'yt' else 1)
                top = base - hgt * k + (90 * U * eout((lt - .5) / .4) if sh else 0)
                d.rectangle((x - bw / 2, top, x + bw / 2, base), fill=ink)
                d.text((x - 12 * U, base + 8 * U), lab, font=font(SUBF, 40 * U), fill=ink)
                if sh and lt > .7: d.text((x + bw, top - 10 * U), '1.3 CM', font=font(ANTON, 60 * U), fill=ink)
        if e == 'medal' or e == 'medalfall' or e == 'medalrain':
            items = [(0, 0)] if e != 'medalrain' else [(i, rnd(i).uniform(0, 1)) for i in range(8)]
            for i, ph in items:
                if e == 'medalrain':
                    cx = ox + W * (.08 + .12 * i); cy = oy - 100 * U + ((lt * 700 * U + ph * H) % (H + 200 * U)); r = 55 * U
                elif e == 'medalfall':
                    cx = ox + W * (.9 if FMT == 'yt' else .5); cy = oy + H * (.25 if FMT == 'yt' else .72) + 900 * U * max(0, lt - .5) ** 2; r = 110 * U
                else:
                    cx = ox + W * (.8 if FMT == 'yt' else .5); cy = oy + H * (.5 if FMT == 'yt' else .74); r = 130 * U
                sx = abs(math.cos(lt * 2.2 + i)) * .8 + .2
                d.polygon([(cx - r * .55, cy - r * 2.1), (cx - r * .1, cy - r * .7), (cx + r * .1, cy - r * .7), (cx + r * .55, cy - r * 2.1)], fill=(150, 10, 35, 255))
                for kk in range(6):
                    rr = r * (1 - kk * .08); c = int(255 - kk * 14)
                    d.ellipse((cx - rr * sx, cy - rr, cx + rr * sx, cy + rr), fill=(c, int(c * .93), int(c * .94), 255))
                d.ellipse((cx - r * sx, cy - r, cx + r * sx, cy + r), outline=(120, 10, 30, 255), width=max(2, int(6 * U)))
                d.ellipse((cx - r * .62 * sx, cy - r * .62, cx + r * .62 * sx, cy + r * .62), outline=(150, 20, 40, 255), width=max(2, int(4 * U)))
        if e == 'rings_back':
            for i in range(5):
                r = ((lt * 260 + i * 140) % 700) * U + 40
                d.ellipse((ox + W / 2 - r, oy + H / 2 - r, ox + W / 2 + r, oy + H / 2 + r), outline=(255, 230, 236, int(120 * (1 - r / (740 * U)))), width=3)
        if e == 'crack':
            rng = rnd(11); k = eout(lt / .3)
            for i in range(9):
                a = rng.uniform(0, 2 * math.pi); x, y = ox + W / 2, oy + H / 2
                for s in range(6):
                    nx = x + math.cos(a) * 140 * U * k; ny = y + math.sin(a) * 140 * U * k; a += rng.uniform(-.5, .5)
                    d.line((x, y, nx, ny), fill=(248, 236, 237, 220), width=max(1, int(3 * U))); x, y = nx, ny
        if e == 'results':
            f = font(SUBF, 44 * U); x = ox + W * (.06 if FMT == 'yt' else .06); y0 = oy + H * (.62 if FMT == 'yt' else .66)
            rows = ['ATHENS 2004 · 200 M', '........   QUALIFIED', 'BOLT       OUT', '........   QUALIFIED']
            for i, r in enumerate(rows[:int(1 + lt * 10)]):
                d.text((x, y0 + i * 58 * U), r, font=f, fill=(255, 255, 255, 255) if 'BOLT' in r else (255, 255, 255, 140))
        if e == 'nuggets':
            k = min(1, lt / max(.4, T * .6)); n = int(60 * k)
            for i in range(n):
                c, r = i % 12, i // 12; x = ox + W / 2 + (c - 6) * 70 * U; y = oy + H * .93 - r * 46 * U
                d.rounded_rectangle((x, y - 34 * U, x + 58 * U, y), 10, fill=(22, 1, 8, 230))
        if e == 'stopwatch':
            cx, cy = ox + W / 2, oy + CY; r = CAP * 1.15
            d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(255, 255, 255, 60), width=max(3, int(8 * U)))
            k = min(1, lt / max(.3, T * .6)); d.arc((cx - r, cy - r, cx + r, cy + r), -90, -90 + 360 * k, fill=(224, 16, 46, 255), width=max(4, int(12 * U)))
        if e.startswith('stamp') and lt > .3:
            txt = e.split(':')[1]; k = eout((lt - .3) / .12); s = 1.8 - .8 * k
            f = font(ANTON, 110 * U * s); tw = f.getlength(txt)
            lay = Image.new('RGBA', (int(tw + 80 * U * s), int(170 * U * s)), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
            ld.rectangle((4, 4, lay.width - 4, lay.height - 4), outline=(255, 42, 42, 255), width=max(4, int(10 * U)))
            ld.text((40 * U * s, 10 * U * s), txt, font=f, fill=(255, 42, 42, 255)); lay = lay.rotate(-12, expand=True)
            px = ox + W * (.78 if FMT == 'yt' else .62) - lay.width / 2; py = oy + H * (.72 if FMT == 'yt' else .70) - lay.height / 2
            px = min(px, ox + W * .90 - lay.width); py = min(oy + H * (.80 if FMT == 'yt' else .74) - lay.height / 2, oy + H * .92 - lay.height)
            pil = pil.convert('RGBA'); pil.alpha_composite(lay, (max(0, int(px)), max(0, int(py)))); pil = pil.convert('RGB'); d = ImageDraw.Draw(pil, 'RGBA')
        if e == 'tape':
            for yb in (oy + H * .1, oy + H * .9):
                d.polygon([(ox - 50, yb - 40 * U), (ox + W + 50, yb - 70 * U), (ox + W + 50, yb + 10 * U), (ox - 50, yb + 40 * U)], fill=(255, 196, 0, 240))
                ft = font(ANTON, 44 * U); msg = 'DO NOT ENTER  ·  RESTRICTED AREA  ·  ' * 6; off = (lt * 160 * U) % (900 * U)
                d.text((ox - off, yb - 30 * U), msg, font=ft, fill=(10, 10, 10, 255))
        if e == 'redcircle':
            k = eout(lt / .6); r = min(W, H) * .32; cx, cy = ox + W / 2, oy + H / 2
            d.arc((cx - r, cy - r, cx + r, cy + r), -90, -90 + 360 * k, fill=(255, 42, 42, 255), width=max(4, int(8 * U)))
            if k >= 1: d.text((cx + r * .72, cy - r * .9), '5 KM', font=font(ANTON, 64 * U), fill=(255, 42, 42, 255))
        if e == 'radar':
            cx, cy = ox + W / 2, oy + H / 2; r = min(W, H) * .4
            for q in (.33, .66, 1.0): d.ellipse((cx - r * q, cy - r * q, cx + r * q, cy + r * q), outline=(255, 196, 0, 110), width=2)
            d.line((cx - r, cy, cx + r, cy), fill=(255, 196, 0, 90), width=2); d.line((cx, cy - r, cx, cy + r), fill=(255, 196, 0, 90), width=2)
            a = lt * 4; d.line((cx, cy, cx + r * math.cos(a), cy + r * math.sin(a)), fill=(255, 196, 0, 220), width=max(2, int(4 * U)))
        if e == 'pin':
            cx, cy = ox + W / 2, oy + H / 2; pr = 18 * U * (1 + .25 * math.sin(lt * 8))
            for q in range(3):
                rr = ((lt * 1.2 + q / 3) % 1) * 160 * U; d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=(255, 42, 42, int(255 * (1 - rr / (160 * U)))), width=3)
            d.ellipse((cx - pr, cy - pr, cx + pr, cy + pr), fill=(255, 42, 42, 255))
        if e == 'sprout':
            k = eout(lt / max(.5, T * .8)); cx = ox + W * (.82 if FMT == 'yt' else .5); base = oy + H * (.92 if FMT == 'yt' else .9); hgt = H * .3 * k
            d.line((cx, base, cx + 10 * U * math.sin(lt), base - hgt), fill=(120, 200, 90, 255), width=max(3, int(8 * U)))
            for j in range(int(4 * k)):
                yy = base - hgt * (j + 1) / 5; sd = 1 if j % 2 else -1
                xa_, xb_ = sorted((cx + sd * 10 * U, cx + sd * 70 * U)); d.ellipse((xa_, yy - 14 * U, xb_, yy + 14 * U), fill=(120, 200, 90, 255))
            d.rectangle((ox, base, ox + W, oy + H), fill=(20, 18, 16, 255))
        if e == 'scan':
            yy = oy + (lt * .8 % 1) * H; d.rectangle((ox, yy - 2, ox + W, yy + 2), fill=(255, 196, 0, 90))
        if e == 'heart':
            k = abs(math.sin(lt * 3.2)) ** 8; r = 300 * U * (1 + .08 * k)
            d.ellipse((ox + W / 2 - r, oy + H / 2 - r, ox + W / 2 + r, oy + H / 2 + r), outline=(255, 42, 42, int(60 + 120 * k)), width=max(3, int(6 * U)))
        if e == 'spores':
            rng = rnd(bi)
            for j in range(80):
                x = ox + rng.uniform(0, W) + 30 * U * math.sin(lt + j); y = oy + rng.uniform(0, H) - lt * 25 * U * rng.uniform(.5, 1.5); r = rng.uniform(2, 6) * U
                d.ellipse((x - r, y - r, x + r, y + r), fill=(200, 230, 190, 120))
        if e in ('ecg', 'ecg_flat'):
            pts = []; n = 240; y = oy + H * (.78 if FMT == 'yt' else .68)
            for i in range(n):
                x = ox + 60 + i * (W - 120) / (n - 1); u = i / n; v = 0; ph = (u * 3) % 1
                if e == 'ecg':
                    if .40 < ph < .44: v = -40
                    elif .44 < ph < .48: v = 150
                    elif .48 < ph < .52: v = -230
                    elif .52 < ph < .56: v = 60
                pts.append((x, y - v * .5 * U))
            k = max(2, int(n * min(1, lt / max(.4, T * .8)))); d.line(pts[:k], fill=(224, 16, 46, 255), width=max(3, int(5 * U)))
            x, yy = pts[k - 1]; d.ellipse((x - 10, yy - 10, x + 10, yy + 10), fill=(255, 255, 255, 255))
        if e == 'check':
            k = eout(lt / .4); cx, cy = ox + W * (.82 if FMT == 'yt' else .5), oy + H * (.5 if FMT == 'yt' else .72); s = 120 * U
            p1 = (cx - s, cy); p2 = (cx - s * .3, cy + s * .7); p3 = (cx + s * 1.1, cy - s * .9)
            if k < .4: d.line((p1, (p1[0] + (p2[0] - p1[0]) * k / .4, p1[1] + (p2[1] - p1[1]) * k / .4)), fill=(255, 255, 255, 255), width=int(24 * U))
            else:
                q = (k - .4) / .6; d.line((p1, p2, (p2[0] + (p3[0] - p2[0]) * q, p2[1] + (p3[1] - p2[1]) * q)), fill=(255, 255, 255, 255), width=int(24 * U), joint='curve')
        if e == 'speedbars':
            k = eout(lt / max(.3, T * .6)); x0 = ox + W * .15; x1 = ox + W * .85; y = oy + H * (.82 if FMT == 'yt' else .70)
            d.rectangle((x0, y, x1, y + 26 * U), outline=(255, 255, 255, 160), width=3)
            d.rectangle((x0 + 5, y + 5, x0 + 5 + (x1 - x0 - 10) * .894 * k, y + 26 * U - 5), fill=(224, 16, 46, 255))
            d.text((x0, y + 36 * U), '0', font=font(SUBF, 26 * U), fill=(255, 255, 255, 200)); d.text((x1 - 70 * U, y + 36 * U), '50 KM/H', font=font(SUBF, 26 * U), fill=(255, 255, 255, 200))
    return np.asarray(pil.convert('RGB')).astype(np.float32)

# ---------------------------------------------------------------- kinetic text
_layer_cache = {}
def word_layer(word, col, metal, size_hint=None):
    k = (word, col, metal, size_hint)
    if k in _layer_cache: return _layer_cache[k]
    size = int((size_hint or CAP) / .86); f = font(ANTON, size)
    while f.getlength(word) > MAXW and size > 30: size -= 4; f = font(ANTON, size)
    asc = f.getbbox('H')[1]; cap = f.getbbox('H')[3] - asc
    tw = int(f.getlength(word)) + 8; th = int(cap * 1.5)
    lay = Image.new('RGBA', (tw, th), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    ytop = th / 2 - cap / 2 - asc; d.text((4, ytop), word, font=f, fill=col + (255,))
    a = np.asarray(lay).astype(np.float32)
    if metal:
        g = np.clip((np.arange(th) - (th / 2 - cap / 2)) / cap, 0, 1)[:, None]
        rgb = np.array([255, 255, 255]) * (1 - g[..., None]) + np.array([196, 176, 182]) * g[..., None]
        a[..., :3] = rgb * np.ones((1, tw, 1))
    xs = [4 + f.getlength(word[:i]) for i in range(len(word) + 1)]
    res = (a, xs, cap); _layer_cache[k] = res; return res

def kinetic(word, col, metal, lt, T, style, center, size=None, noexit=False):
    a, xs, cap = word_layer(word, col, metal, size)
    th, tw = a.shape[:2]; out = np.zeros((H, W, 4), np.float32)
    cx, cy = center; X0 = int(cx - tw / 2); Y0 = int(cy - th / 2)
    fr = lt * FPS
    def put(src, x, y, alpha=1.0, scale=1.0):
        if scale != 1.0:
            h_, w_ = src.shape[:2]; nw, nh = max(1, int(w_ * scale)), max(1, int(h_ * scale))
            src = cv2.resize(src, (nw, nh), interpolation=cv2.INTER_LINEAR); x -= (nw - w_) / 2; y -= (nh - h_) / 2
        h_, w_ = src.shape[:2]; x, y = int(x), int(y)
        xa, ya, xb, yb = max(0, x), max(0, y), min(W, x + w_), min(H, y + h_)
        if xb <= xa or yb <= ya: return
        s = src[ya - y:yb - y, xa - x:xb - x].copy(); s[..., 3] *= alpha
        al = s[..., 3:4] / 255; dst = out[ya:yb, xa:xb]
        dst[..., :3] = dst[..., :3] * (1 - al) + s[..., :3] * al; dst[..., 3:4] = np.maximum(dst[..., 3:4], s[..., 3:4])
    if style == 'slam':
        k = fr / 4.0; s = 2.2 - 1.2 * eout(k) if k < 1 else 1.0
        put(a, X0, Y0, 1.0, s)
    elif style == 'wipe':
        k = eout(fr / 8.0); m = a.copy(); m[:, int(tw * k):, 3] = 0; put(m, X0, Y0)
    else:
        n = len(xs) - 1
        for i in range(n):
            if word[i] == ' ': continue
            l, r = int(xs[i]) - 2, int(xs[i + 1]) + 2; seg = a[:, max(0, l):min(tw, r)]
            if style == 'up':
                k = (fr - 2 * i) / 6.0; dy = (1 - eback(k)) * 80 * U if k < 1 else 0
                put(seg, X0 + max(0, l), Y0 + dy, ease(k * 1.5) if k < 1 else 1)
            else:   # pop
                k = (fr - 1.5 * i) / 7.0; s = (.3 + .82 * eout(k / .7)) if k < .7 else (1.12 - .12 * ease((k - .7) / .3)) if k < 1 else 1.0
                put(seg, X0 + max(0, l), Y0, 1 if k > 0 else 0, max(.05, s))
    # white sweep highlight once at ~0.45 s
    sw = (lt - .45) / .3
    if 0 < sw < 1:
        xx = np.arange(W)[None, :]; yy = np.arange(H)[:, None]; band = np.abs((xx - (X0 + sw * tw)) + (yy - cy) * .5) < 26 * U
        m = (out[..., 3] > 0) & band; out[m, :3] = out[m, :3] * .3 + 255 * .7
    # exit: last 4 frames scale up + fade
    if T - lt < 4 / FPS and not noexit:
        k = 1 - (T - lt) * FPS / 4; M = cv2.getRotationMatrix2D((cx, cy), 0, 1 + .14 * k)
        out = cv2.warpAffine(out, M, (W, H)); out[..., 3] *= (1 - .5 * k)
    return out, (X0, cy - cap / 2, X0 + tw, cy + cap / 2)

def counter_text(fx, k):
    _, a, b, fmt = fx.split(':', 3); a, b = float(a), float(b); e = 1 - (1 - min(1, k)) ** 4
    v = a + (b - a) * e
    if '{:,}' in fmt: v = int(round(v))
    return fmt.format(v)

# ---------------------------------------------------------------- scene
STYLES = ['up', 'pop', 'wipe', 'up', 'pop']
_FLAG = None
def flag_img(w=900, h=450):
    global _FLAG
    if _FLAG is None:
        im = Image.new('RGB', (w, h), (0, 155, 58)); d = ImageDraw.Draw(im)
        d.polygon([(0, 0), (w / 2, h / 2), (0, h)], fill=(0, 0, 0)); d.polygon([(w, 0), (w / 2, h / 2), (w, h)], fill=(0, 0, 0))
        t = h * .13
        d.polygon([(0, 0), (t, 0), (w, h - t * w / h * .5), (w, h), (w - t, h), (0, t * w / h * .5)], fill=(254, 209, 0))
        d.polygon([(w, 0), (w, t * w / h * .5), (t, h), (0, h), (0, h - t * w / h * .5), (w - t, 0)], fill=(254, 209, 0))
        _FLAG = np.asarray(im).astype(np.float32)
    return _FLAG
def wave_flag(t, scale):
    f = flag_img(); h, w = f.shape[:2]; nw, nh = int(w * scale), int(h * scale)
    f = cv2.resize(f, (nw, nh)); pad = int(40 * scale)
    xs, ys = np.meshgrid(np.arange(nw, dtype=np.float32), np.arange(nh + 2 * pad, dtype=np.float32))
    amp = (xs / nw) * 26 * scale
    dy = amp * np.sin(xs / nw * 2 * math.pi * 1.2 - t * 6)
    mapy = ys - pad - dy; mapx = xs
    out = cv2.remap(f, mapx, mapy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0))
    m = cv2.remap(np.ones((nh, nw), np.float32), mapx, mapy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
    shade = 1 + .28 * np.cos(xs / nw * 2 * math.pi * 1.2 - t * 6)   # folds lighting
    return out * shade[..., None], m
def put_flag(img, t, cx, cy, scale, alpha):
    f, m = wave_flag(t, scale); h, w = f.shape[:2]; x0, y0 = int(cx - w / 2), int(cy - h / 2)
    xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if xb <= xa or yb <= ya: return img
    mm = m[ya - y0:yb - y0, xa - x0:xb - x0][..., None] * alpha
    img[ya:yb, xa:xb] = img[ya:yb, xa:xb] * (1 - mm) + f[ya - y0:yb - y0, xa - x0:xb - x0] * mm
    return img
SCORE = None
def scoreboard(img, t):
    i0 = [i for i, b in enumerate(BEATS) if b[1] == 'BANG'][0]; i1 = [i for i, b in enumerate(BEATS) if b[1] == '9.58'][0]
    t0, t1 = TL[i0]['start'], TL[i1]['start'] + .05; tend = TL[i1]['end']
    if not (t0 <= t < tend): return img
    v = 9.58 * min(1, (t - t0) / (t1 - t0)); done = t >= t1
    pil = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert('RGBA'); ov = Image.new('RGBA', pil.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    bw, bh = 560 * U, 210 * U; x0 = W - bw - 50 * U if FMT == 'yt' else (W - bw) / 2; y0 = 50 * U if FMT == 'yt' else 170 * U
    d.rounded_rectangle((x0, y0, x0 + bw, y0 + bh), int(18 * U), fill=(10, 0, 4, 215), outline=(224, 16, 46, 255), width=max(2, int(4 * U)))
    fl = Image.fromarray(np.clip(flag_img(), 0, 255).astype(np.uint8)).resize((int(84 * U), int(42 * U)))
    ov.paste(fl, (int(x0 + 24 * U), int(y0 + 22 * U)))
    d.text((x0 + 122 * U, y0 + 16 * U), 'BOLT  JAM  ·  100 M', font=font(SUBF, 34 * U), fill=(248, 236, 237, 255))
    f = font(ANTON, 118 * U); txt = f'{v:05.2f}'.lstrip('0') if v >= 1 else f'{v:.2f}'
    d.text((x0 + 26 * U, y0 + 66 * U), txt + 's', font=f, fill=(224, 16, 46, 255) if not done else (255, 255, 255, 255))
    if done:
        d.rounded_rectangle((x0 + bw - 160 * U, y0 + 92 * U, x0 + bw - 26 * U, y0 + 172 * U), int(10 * U), fill=(224, 16, 46, 255))
        d.text((x0 + bw - 140 * U, y0 + 92 * U), 'WR', font=font(ANTON, 70 * U), fill=(255, 255, 255, 255))
    return np.asarray(Image.alpha_composite(pil, ov).convert('RGB')).astype(np.float32)

MONO = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'
def hud(img, t, lt):
    pil = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(pil, 'RGBA')
    m = 40 * U; L = 70 * U; c = (244, 241, 234, 200); w = max(2, int(4 * U))
    for (x, y, sx, sy) in ((m, m, 1, 1), (W - m, m, -1, 1), (m, H - m, 1, -1), (W - m, H - m, -1, -1)):
        d.line((x, y, x + sx * L, y), fill=c, width=w); d.line((x, y, x, y + sy * L), fill=c, width=w)
    if int(t * 2) % 2 == 0: d.ellipse((m + 30 * U, m + 26 * U, m + 52 * U, m + 48 * U), fill=(255, 42, 42, 230))
    f = font(MONO, 26 * U); d.text((m + 64 * U, m + 22 * U), 'REC', font=f, fill=c)
    tc = f'{int(t // 60):02d}:{int(t % 60):02d}:{int((t * 30) % 30):02d}'; d.text((W - m - 220 * U, m + 22 * U), tc, font=f, fill=c)
    d.text((m + 30 * U, H - m - 54 * U), 'SURVEILLANCE  //  RESTRICTED', font=f, fill=(255, 196, 0, 200))
    return np.asarray(pil).astype(np.float32)
def coords_overlay(img, txt, lt):
    pil = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(pil, 'RGBA')
    n = int(min(len(txt), lt * 26)); f = font(MONO, 44 * U)
    x = W * (.06 if FMT == 'yt' else .08); y = H * (.72 if FMT == 'yt' else .62)
    shown = txt[:n] + ('_' if int(lt * 6) % 2 == 0 else ' ')
    d.rectangle((x - 16 * U, y - 12 * U, x + f.getlength(txt + '_') + 16 * U, y + 120 * U), fill=(10, 10, 10, 190))
    d.text((x, y), shown, font=f, fill=(255, 196, 0, 255))
    if n >= len(txt): d.text((x, y + 58 * U), 'TARGET LOCKED', font=font(MONO, 34 * U), fill=(255, 42, 42, 255) if int(lt * 5) % 2 else (244, 241, 234, 255))
    return np.asarray(pil).astype(np.float32)

def scene(bi, lt, T):
    frag, word, sub, kind, media, els, fx = BEATS[bi]
    t_abs = TL[bi]['start'] + lt
    if kind == 'video':
        g = clip_gray(media, lt + bi * 3.1, .55)
        if bi % 2 and media not in ('sat1', 'sat2', 'globe') and not os.path.exists(os.path.join(HERE, 'img', media + '.png')): g = cv2.flip(g, 1)
        img = grade(g, 1.1, 1.25) if media in ('cave', 'sentinel', 'kayak') else grade(g)
    else:
        img = base_bg(kind)
        if kind == 'red':   # pulse
            img = img * (1 + .05 * math.sin(t_abs * 2 * math.pi * 1.17))
    img = motifs(img, els, lt, T, kind, word, bi)
    # camera move on background
    sgn = 1 if bi % 2 == 0 else -1; k = ease(lt / max(T, .1))
    z = 1.0 + .08 * k + (.07 * eout(lt / .6) if 'impact' in fx else 0) + (.06 * eout((lt - T * .5) / .15) if T > 2.0 else 0)
    rot = sgn * (1.2 - 1.5 * k); dx = sgn * 28 * U * (k - .5); dy = 14 * U * math.sin(bi + k * 2)
    M = cv2.getRotationMatrix2D((CW / 2, CH / 2), rot, z); M[0, 2] += dx - (CW - W) / 2; M[1, 2] += dy - (CH - H) / 2
    bg = cv2.warpAffine(img, M, (W, H), borderMode=cv2.BORDER_REFLECT)
    if kind == 'video': bg = bg * (1 - .35 * np.clip((np.arange(H)[:, None, None] / H - .35) * 2, 0, 1)) * .92
    # overlays under text
    if 'speedlines' in els: bg = speedlines(bg, t_abs, 1.0 if kind != 'video' else .8, bi)
    if 'hud' in els: bg = hud(bg, t_abs, lt)
    for e in els:
        if e.startswith('file:'):
            pil = Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(pil, 'RGBA')
            txt = e.split(':', 1)[1]; f = font(MONO, 36 * U); x = 60 * U; y = (110 if FMT == 'yt' else 260) * U
            d.rectangle((x, y, x + f.getlength(txt) + 40 * U, y + 58 * U), fill=(10, 10, 10, 235)); d.text((x + 20 * U, y + 9 * U), txt, font=f, fill=(255, 196, 0, 255))
            bg = np.asarray(pil).astype(np.float32)
    if 'siren' in els: bg = bg * (1 - .35 * abs(math.sin(lt * 7))) + np.array([255, 30, 30]) * .35 * abs(math.sin(lt * 7))
    if 'frost' in els:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); dd = np.clip(np.sqrt(((xx - W / 2) / (W * .55)) ** 2 + ((yy - H / 2) / (H * .55)) ** 2) - .6, 0, 1)[..., None] * min(1, lt / .8)
        bg = bg * (1 - dd * .8) + np.array([210, 235, 255]) * dd * .8
    if 'flag_big' in els: bg = put_flag(bg, t_abs, W / 2, H * (.36 if FMT == 'yt' else .30), 1.15 * U * (1.25 if FMT == 'yt' else 1.0), min(1, lt / .2) * .92)
    if 'flag_small' in els: bg = put_flag(bg, t_abs, W * (.85 if FMT == 'yt' else .5), H * (.17 if FMT == 'yt' else .14), .42 * U, min(1, lt / .2))
    if 'embers' in els or kind in ('space', 'black'): bg = embers(bg, t_abs, bi, 60 if 'embers' not in els else 110)
    if 'flashes' in els: bg = flashes(bg, t_abs, bi)
    # text
    dark_red = kind in ('red', 'warn')
    metal = 'metal' in fx
    col = TXT_D if dark_red else (TXT_R if 'red' in fx else TXT_W)
    if metal: col = (255, 255, 255)
    w = word
    for f_ in fx:
        if f_.startswith('count:'): w = counter_text(f_, lt / max(.35, T * .55))
    dl = KW.get(bi, 0.0); llt = lt - dl
    style = 'slam' if 'slam' in fx else STYLES[bi % len(STYLES)]
    if any(f_.startswith('count:') for f_ in fx): style = 'slam' if lt < 4 / FPS else 'none'
    tcx = W / 2 + (-sgn) * 10 * U * (k - .5); tcy = CY + 6 * U * math.sin(k * 2)
    if media in ('pose', 'finishsil', 'sprint'): tcy = H * ((.70 if 'huge' in fx else .80) if FMT == 'yt' else (.70 if 'huge' in fx else .74)) + 6 * U * math.sin(k * 2)
    size = int(CAP * 1.45) if 'huge' in fx else None
    if llt < 0:
        lay = np.zeros((H, W, 4), np.float32); box = (W / 2, tcy, W / 2, tcy)
        if LEAD.get(bi):
            lay, box = kinetic(LEAD[bi], (248, 236, 237) if not dark_red else TXT_D, False, lt, dl, 'up', (tcx, tcy), int(CAP * .42))
    elif style != 'none': lay, box = kinetic(w, col, metal, llt, T - dl, style, (tcx, tcy), size, 'noexit' in fx)
    else: lay, box = kinetic(w, col, metal, 1.0, 99, 'wipe', (tcx, tcy), size)
    # text drop shadow for video
    if kind == 'video':
        sh = cv2.GaussianBlur(lay[..., 3], (0, 0), 14 * U) / 255 * .75
        bg = bg * (1 - sh[..., None])
    al = lay[..., 3:4] / 255; img = bg * (1 - al) + lay[..., :3] * al
    # subtitle
    if sub:
        k2 = eout((llt - .12) / .25)
        if k2 > 0:
            pil = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(pil)
            su = sub.upper(); fsz = 40 * U if FMT == 'yt' else 44 * U; fs = font(SUBF, fsz)
            while fs.getlength(su) > W * .86 and fsz > 20: fsz -= 2; fs = font(SUBF, fsz)
            sw_ = fs.getlength(su)
            yy = box[3] + 34 * U + (1 - k2) * 18 * U; pad = 14 * U
            ov = Image.new('RGBA', pil.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
            od.rounded_rectangle((W / 2 - sw_ / 2 - pad * 1.6, yy - pad * .6, W / 2 + sw_ / 2 + pad * 1.6, yy + fs.size * 1.15 + pad * .6), int(12 * U), fill=(8, 0, 3, int(195 * k2)))
            od.text((W / 2 - sw_ / 2, yy), su, font=fs, fill=(248, 236, 237, int(255 * k2)), stroke_width=3, stroke_fill=(10, 0, 4, int(255 * k2)))
            pil = Image.alpha_composite(pil.convert('RGBA'), ov).convert('RGB')
            img = np.asarray(pil).astype(np.float32) * 1.0
            if k2 < 1: img = img  # (fade handled by slide)
    for e in els:
        if e.startswith('coords:'): img = coords_overlay(img, e.split(':', 1)[1], lt)
    if 'strike' in fx and llt > .35:
        x0, y0, x1, y1 = box; kk = eout((llt - .35) / .2); yy = int(y0 + (y1 - y0) * .55)
        cv2.line(img, (int(x0 - 20), yy), (int(x0 - 20 + (x1 - x0 + 40) * kk), yy), (248, 236, 237), max(6, int(18 * U)))
    if 'sparks' in els: img = sparks(img, lt, W / 2, tcy, bi)
    if 'lightleak' in els: img = lightleak(img, lt, bi)
    if 'impact' in fx and lt < .25: img = anamorphic(img, W / 2, tcy, .8 * (1 - lt / .25))
    # glitch on entry
    if 'glitch' in fx and (lt < .12 or abs(lt - T * .55) < .04):
        rng = rnd(int(lt * 30) + bi)
        for _ in range(6):
            y = rng.randint(0, H - 100); hh = rng.randint(14, 90); s = rng.choice([-1, 1]) * rng.randint(30, 90)
            img[y:y + hh] = np.roll(img[y:y + hh], int(s * U), axis=1)
        img[..., 0] = np.roll(img[..., 0], int(-14 * U), axis=1); img[..., 2] = np.roll(img[..., 2], int(14 * U), axis=1)
    return img

# ---------------------------------------------------------------- frame + transitions
TR = {}
def trans_type(bi):
    fx = BEATS[bi][6]; kind = BEATS[bi][3]; pk = BEATS[bi - 1][3]
    if 'glitch' in fx: return 'glitch'
    if BEATS[bi][1] in ('GOODBYE', 'CLEAN', 'NOT DONE'): return 'dip'
    if 'slam' in fx or 'impact' in fx: return 'impact'
    if kind == 'video' and pk == 'video': return 'whip'
    return ['zoom', 'whip', 'impact'][bi % 3]
VIG = None; GRAIN = np.random.RandomState(0).normal(0, 1, (H // 2, W // 2, 8)).astype(np.float32)
def finish(img, t, bi, kind):
    global VIG
    if VIG is None:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        VIG = (1 - .30 * np.clip(np.sqrt(((xx - W / 2) / (W * .62)) ** 2 + ((yy - H / 2) / (H * .62)) ** 2) - .3, 0, 1))[..., None]
    img = img * VIG
    g = cv2.resize(GRAIN[..., int(t * FPS) % 8], (W, H)) * (3.5 if kind != 'red' else 2.0)
    img = img + g[..., None]
    rng = rnd(int(t * FPS))
    if kind == 'video':
        for _ in range(rng.randint(0, 3)):
            x = rng.randint(0, W); cv2.line(img, (x, 0), (x + rng.randint(-20, 20), H), (230, 210, 215), 1)
    return img
def mblur(img, n):
    n = max(1, int(n)); k = np.ones((1, n), np.float32) / n
    return cv2.filter2D(img, -1, k)
def tracker(img, bi):
    nums = [(i, b[1]) for i, b in enumerate(BEATS) if b[1].startswith('#')]
    cur = None
    for i, n in nums:
        if i <= bi: cur = n
    if cur is None: return img
    pil = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(pil, 'RGBA')
    f = font(ANTON, 40 * U); labels = ['05', '04', '03', '02', '01']; cw = 70 * U
    x0 = W / 2 - cw * 2.5; y0 = (34 if FMT == 'yt' else 150) * U
    d.rectangle((x0 - 14 * U, y0 - 8 * U, x0 + cw * 5 + 4 * U, y0 + 56 * U), fill=(10, 10, 10, 190))
    for j, l in enumerate(labels):
        on = l == cur[1:].zfill(2); past = int(l) > int(cur[1:])
        col = (255, 196, 0, 255) if on else ((140, 140, 140, 255) if past else (240, 240, 240, 120))
        d.text((x0 + j * cw, y0), l, font=f, fill=col)
        if past: d.line((x0 + j * cw - 4, y0 + 26 * U, x0 + j * cw + 48 * U, y0 + 26 * U), fill=(255, 42, 42, 230), width=max(2, int(4 * U)))
    return np.asarray(pil).astype(np.float32)
def frame(t):
    bi = 0
    for i, b in enumerate(TL):
        if t >= b['start']: bi = i
    lt = t - TL[bi]['start']; T = TL[bi]['end'] - TL[bi]['start']
    img = scene(bi, lt, T); fi = int(round(lt * FPS)); kind = BEATS[bi][3]
    if bi > 0 and fi < 6:
        tt = trans_type(bi)
        if tt == 'impact':
            z = [1.16, 1.09, 1.05, 1.025, 1.01, 1.0][fi]
            M = cv2.getRotationMatrix2D((W / 2, H / 2), 0, z); img = cv2.warpAffine(img, M, (W, H), borderMode=cv2.BORDER_REFLECT)
            if fi < 2: img = cv2.GaussianBlur(img, (0, 0), [9, 4][fi] * U)
            fl = [.55, .25, .1, .04, 0, 0][fi]; img = img * (1 - fl) + 255 * fl
        elif tt in ('whip', 'zoom') and fi < 5:
            pT = TL[bi - 1]['end'] - TL[bi - 1]['start']
            prev = scene(bi - 1, pT - .01, pT); p = (fi + 1) / 6
            if tt == 'whip':
                if p < .5:
                    sh = -W * .45 * ease(p * 2); o = cv2.warpAffine(prev, np.float32([[1, 0, sh], [0, 1, 0]]), (W, H), borderMode=cv2.BORDER_REFLECT); img = mblur(o, 90 * U)
                else:
                    sh = W * .45 * (1 - ease((p - .5) * 2)); img = mblur(cv2.warpAffine(img, np.float32([[1, 0, sh], [0, 1, 0]]), (W, H), borderMode=cv2.BORDER_REFLECT), 90 * U * (1 - p))
            else:
                if p < .5:
                    z = 1 + 1.6 * ease(p * 2); M = cv2.getRotationMatrix2D((W / 2, H / 2), 0, z)
                    o = cv2.warpAffine(prev, M, (W, H)); img = cv2.GaussianBlur(o, (0, 0), 10 * U * p) * (1 - .3 * p) + 255 * .3 * p
                else:
                    z = .75 + .25 * ease((p - .5) * 2); M = cv2.getRotationMatrix2D((W / 2, H / 2), 0, z)
                    img = cv2.warpAffine(img, M, (W, H), borderMode=cv2.BORDER_REFLECT)
        elif tt == 'dip' and fi < 3: img = img * [0, .15, .55][fi]
        elif tt == 'glitch' and fi < 3:
            img[..., 0] = np.roll(img[..., 0], int(30 * U), axis=1); img[..., 2] = np.roll(img[..., 2], int(-30 * U), axis=1)
    # shake
    fx = BEATS[bi][6]
    if ('shake' in fx or 'slam' in fx) and fi < 10:
        amp = (22 if 'shake' in fx else 10) * U * (.72 ** fi)
        ox = amp * math.sin(fi * 2.1); oy = amp * math.cos(fi * 1.7)
        M = cv2.getRotationMatrix2D((W / 2, H / 2), .6 * math.sin(fi * 1.9) * (.72 ** fi), 1.02); M[0, 2] += ox; M[1, 2] += oy
        img = cv2.warpAffine(img, M, (W, H), borderMode=cv2.BORDER_REFLECT)
    if 'impact' in fx and fi < 3:
        img[..., 0] = np.roll(img[..., 0], int(8 * U), axis=1); img[..., 2] = np.roll(img[..., 2], int(-8 * U), axis=1)
    img = tracker(img, bi)
    img = finish(img, t, bi, kind)
    return np.clip(img, 0, 255).astype(np.uint8)

if __name__ == '__main__':
    a, b = int(sys.argv[1]), int(sys.argv[2]); od = os.path.join(HERE, f'frames_{FMT}'); os.makedirs(od, exist_ok=True)
    N = int(DUR * FPS); step = int(os.environ.get('STEP', '1'))
    for f in range(a, min(b, N), step):
        if os.environ.get('SKIP') and os.path.exists(os.path.join(od, f'{f:05d}.jpg')): continue
        cv2.imwrite(os.path.join(od, f'{f:05d}.jpg'), frame(f / FPS)[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 93])
