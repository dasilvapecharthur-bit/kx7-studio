import numpy as np, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from chars import *
from anim import *

FB = '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
def font(sz): return ImageFont.truetype(FB, sz)

ENV = {
 'day':    dict(sky=('#4fb3ff', '#e9f6ff'), sun=(-.45, .85, .4), sun_col='#fff6e4', amb_col='#9fb8e0', fog=.004, fogc='#d6ebff'),
 'noon':   dict(sky=('#3aa6ff', '#dff1ff'), sun=(-.1, 1.0, .1), sun_col='#fffbef', amb_col='#a9c1e6', fog=.004, fogc='#d6ebff'),
 'morning':dict(sky=('#6fb8ff', '#ffe3b3'), sun=(-.7, .5, .45), sun_col='#ffe2b8', amb_col='#a3b0d8', fog=.005, fogc='#ffe8c8'),
 'sunset': dict(sky=('#5b5fc7', '#ff9a5c'), sun=(-.8, .22, .4), sun_col='#ff9c5a', amb_col='#8a7ab8', fog=.005, fogc='#ffb98a'),
 'night':  dict(sky=('#0b1233', '#2a3a7a'), sun=(-.4, .6, .5), sun_col='#c4d0ff', amb_col='#8a96d0', fog=.006, fogc='#1a2550'),
 'room':   dict(sky=('#dfe8ff', '#f4f6ff'), sun=(-.3, .9, .5), sun_col='#fff2dc', amb_col='#c0c8e8', fog=0.0, fogc='#ffffff'),
 'stage':  dict(sky=('#1c0f3a', '#4a2a7a'), sun=(.2, .8, .6), sun_col='#ffe6ff', amb_col='#9a7ad0', fog=0.0, fogc='#2a1650'),
}
def envmix(a, b, k):
    A, B = ENV[a], ENV[b]
    o = {}
    for key in A:
        if key in ('sky',):
            o[key] = tuple(mixhex(A[key][i], B[key][i], k) for i in range(2))
        elif key in ('sun',):
            o[key] = tuple(lerp(A[key][i], B[key][i], k) for i in range(3))
        elif key in ('fog',): o[key] = lerp(A[key], B[key], k)
        else: o[key] = mixhex(A[key], B[key], k)
    return o
def mixhex(a, b, k):
    x = hexc(a) * (1 - k) + hexc(b) * k
    return '#%02x%02x%02x' % tuple(int(np.clip(v, 0, 1) * 255) for v in x)

# ---------------- images ----------------
_IMG = {}
def getimg(name, maker):
    if name not in _IMG:
        im = maker().convert('RGBA'); _IMG[name] = np.asarray(im, np.float32) / 255.
    return _IMG[name]

def textimg(lines, size=(512, 256), bg='#ffd23f', fg='#7a1010', border='#7a4a00', fs=60, radius=0):
    W, H = size
    im = Image.new('RGBA', size, bg)
    d = ImageDraw.Draw(im)
    d.rectangle([6, 6, W - 7, H - 7], outline=border, width=10)
    n = len(lines); lh = H / (n + .6)
    for i, l in enumerate(lines):
        f = font(fs)
        while f.getlength(l) > W * .86: fs -= 2; f = font(fs)
        d.text((W / 2, lh * (i + .8)), l, fill=fg, font=f, anchor='mm')
    return im

def clock_img(hh, mm, sz=256):
    im = Image.new('RGBA', (sz, sz), '#fff7e6'); d = ImageDraw.Draw(im)
    d.ellipse([6, 6, sz - 7, sz - 7], fill='#fffdf5', outline='#7a4a1a', width=12)
    for i in range(12):
        a = i / 12 * 2 * math.pi
        d.line([sz / 2 + math.sin(a) * sz * .38, sz / 2 - math.cos(a) * sz * .38, sz / 2 + math.sin(a) * sz * .44, sz / 2 - math.cos(a) * sz * .44], fill='#3a2a1a', width=8)
    ah = (hh % 12 + mm / 60) / 12 * 2 * math.pi; am = mm / 60 * 2 * math.pi
    d.line([sz / 2, sz / 2, sz / 2 + math.sin(ah) * sz * .24, sz / 2 - math.cos(ah) * sz * .24], fill='#222', width=14)
    d.line([sz / 2, sz / 2, sz / 2 + math.sin(am) * sz * .36, sz / 2 - math.cos(am) * sz * .36], fill='#222', width=9)
    d.ellipse([sz / 2 - 9, sz / 2 - 9, sz / 2 + 9, sz / 2 + 9], fill='#c8232c')
    return im

# ---------------- town ----------------
PAST = ['#f7a8c4', '#ffd36b', '#8fd0ff', '#a6e3b5', '#ffb07a', '#c9a8f0', '#fff0b0', '#ff8f8f']
_rng = random.Random(7)
BUILD = []
for i, x in enumerate(range(-84, 85, 14)):
    for z, side in ((-52, 0), (60, 1)):
        h = _rng.choice([9, 12, 15, 19, 24]); w = _rng.choice([6, 6.5, 7])
        BUILD.append((x + _rng.uniform(-1, 1), z + _rng.uniform(-2, 2), w, h, _rng.choice(PAST)))
for i, z in enumerate(range(-42, 56, 14)):
    for x in (-52, 52):
        h = _rng.choice([9, 12, 15, 19]); w = 6.5
        BUILD.append((x + _rng.uniform(-1, 1), z + _rng.uniform(-2, 2), w, h, _rng.choice(PAST)))
# far skyline
SKY = []
for i in range(40):
    a = _rng.uniform(0, 2 * math.pi); r = _rng.uniform(110, 170)
    SKY.append((math.cos(a) * r, math.sin(a) * r, _rng.uniform(5, 9), _rng.uniform(25, 60), _rng.choice(['#9fb4d8', '#a9bfe0', '#b4a8d8', '#8fa6c8'])))
TREES = [(_rng.uniform(-48, 48), _rng.uniform(-45, 55)) for _ in range(60)]
TREES = [(x, z) for x, z in TREES if max(abs(x), abs(z)) > 33]

def plaza_fn(c1='#f6e9cb', c2='#eddcb8', grass='#8fd36a', ext=30.0, size=3.0):
    a = hexc(c1); b = hexc(c2); g = hexc(grass); g2 = hexc(grass) * .93
    ln = hexc('#d8c28f')
    def f(x, z):
        inp = (np.abs(x) < ext) & (np.abs(z) < ext)
        k = ((np.floor(x / size) + np.floor(z / size)) % 2 == 0)
        pl = np.where(k[:, None], a[None], b[None])
        gk = ((np.floor(x / 4) + np.floor(z / 4)) % 2 == 0)
        gr = np.where(gk[:, None], g[None], g2[None])
        out = np.where(inp[:, None], pl, gr)
        return out.astype(f32)
    return f

def town(S, shadows=True, far=True, windows_lit=2):
    for (x, z, w, h, col) in BUILD:
        c = np.array([x, h / 2, z], f32); hh = np.array([w, h / 2, w], f32)
        S.box(c, hh, None, col, r=.35, tex=win_tex, tp={'cw': 2.0, 'ch': 2.6, 'lit': windows_lit,
                                                         'wcol': hexc('#8cc4f0'), 'lcol': hexc('#ffe9a0')})
        S.box(c + np.array([0, h / 2 + .5, 0], f32), np.array([w + .5, .6, w + .5], f32), None, '#d95f4a', r=.2)
        if shadows: S.sboxes.append((c, hh))
    if far:
        for (x, z, w, h, col) in SKY:
            S.box(np.array([x, h / 2, z], f32), np.array([w, h / 2, w], f32), None, col, r=.3, tex=win_tex,
                  tp={'cw': 3, 'ch': 3.4, 'lit': 1, 'wcol': hexc('#b8d4f4'), 'lcol': hexc('#ffe9a0')})
    for (x, z) in TREES:
        S.box(np.array([x, 1.2, z], f32), np.array([.4, 1.2, .4], f32), None, '#7a4a24', r=.15)
        S.box(np.array([x, 3.6, z], f32), np.array([1.9, 1.7, 1.9], f32), None, '#4fb85a', r=1.2)
        S.blobs.append((x, z, 2.0, .4))

def clouds(S, t=0, y=34):
    for i in range(9):
        a = i * 2.4 + t * .01; r = 70 + (i % 3) * 25
        x = math.cos(a) * r; z = math.sin(a) * r - 10
        for k in range(4):
            S.rs.ell(V3(x + (k - 1.5) * 4.5, y + (i % 4) * 4 + (2.5 if k in (1, 2) else 0), z + (k % 2) * 2), V3(5 + (k % 2) * 1.5, 3.2 + (k in (1, 2)) * 1.3, 4), _m('#ffffff', .0, .55))

def sign(S, pos=(0, 0, -14), s=1.0):
    x, y, z = pos
    img = getimg('sign', lambda: textimg(['THE WORST', 'BECOMES KING'], (640, 320), '#ffcf33', '#6b0f10', '#8a5a00', 78))
    for dx in (-5.2, 5.2):
        S.box(np.array([x + dx * s, 3.2 * s, z], f32), np.array([.4 * s, 3.2 * s, .4 * s], f32), None, '#7a4a24', r=.15)
    S.box(np.array([x, 8.4 * s, z], f32), np.array([6.4 * s, 3.2 * s, .5 * s], f32), None, '#ffcf33', r=.3, tex=img_tex, tp={'img': img}, rim=.15)
    S.box(np.array([x, 12.2 * s, z], f32), np.array([1.5 * s, .7 * s, .5 * s], f32), None, '#ffd23f', r=.2)

def clocktower(S, pos=(-24, 0, -30), hh=8, mm=0, bell=False):
    x, y, z = pos
    S.box(np.array([x, 9, z], f32), np.array([3.4, 9, 3.4], f32), None, '#f3dcc0', r=.4)
    S.sboxes.append((np.array([x, 9, z], f32), np.array([3.4, 9, 3.4], f32)))
    img = np.asarray(clock_img(hh, mm).convert('RGBA'), np.float32) / 255.
    S.box(np.array([x, 15, z + 3.0], f32), np.array([2.4, 2.4, .5], f32), None, '#fffdf5', r=.2, tex=img_tex, tp={'img': img})
    S.box(np.array([x, 21, z], f32), np.array([4, 1.6, 4], f32), None, '#c8423a', r=.5)
    S.box(np.array([x, 23.6, z], f32), np.array([2.2, 1.6, 2.2], f32), None, '#c8423a', r=.5)

def confetti(S, c0, lt, n=60, spread=5, h=7, seed=1):
    rng = random.Random(seed)
    cols = ['#ff4a6b', '#ffd23f', '#4aa8ff', '#6bff9a', '#c06bff']
    for i in range(n):
        x = c0[0] + rng.uniform(-spread, spread); z = c0[2] + rng.uniform(-spread, spread)
        y = (h - ((lt * 3 + rng.uniform(0, h)) % h)) + .2
        R = Rx(lt * 6 + i) @ Ry(lt * 4 + i * 2)
        S.box(np.array([x + math.sin(lt * 3 + i) * .6, y + c0[1], z], f32), np.array([.16, .02, .1], f32), R, cols[i % 5], r=.01, emissive=.6)

def scroll(S, pos, text, w=1.0, R=None):
    img = getimg('scroll_' + text, lambda: textimg(text.split('|'), (420, 520), '#fff2cf', '#5a1a10', '#b08a4a', 54))
    S.box(np.array(pos, f32), np.array([1.1 * w, 1.4 * w, .06], f32), R, '#fff2cf', r=.04, tex=img_tex, tp={'img': img})
    for dy in (-1.4 * w, 1.4 * w):
        S.box(np.array(pos, f32) + np.array([0, dy, 0], f32), np.array([1.25 * w, .12 * w, .12 * w], f32), R, '#8a5a2b', r=.08)

def sparkle(S, p, lt, n=6, r=1.2):
    for i in range(n):
        a = lt * 4 + i * 6.28 / n
        q = np.array(p, f32) + np.array([math.cos(a) * r, math.sin(a * 1.3) * .6 + .2, math.sin(a) * r * .3], f32)
        S.box(q, np.array([.1, .1, .02], f32), Rz(a), '#fff7a0', r=.01, emissive=1.0)

# ---------------- crowd ----------------
def grid_pts(x0, x1, z0, z1, step, seed=1, jit=.4):
    rng = random.Random(seed); pts = []
    step = step * 1.32; jit = max(jit, step * .3)
    for x in np.arange(x0, x1 + 1e-6, step):
        for z in np.arange(z0, z1 + 1e-6, step):
            pts.append((x + rng.uniform(-jit, jit), z + rng.uniform(-jit, jit)))
    return pts

def draw_crowd(S, C, pts, lt, anim='idle', seed=0, yawf=None, expr='neutral', sp=1.0, extra=None, birds=False, maxn=9999, lod=0):
    rng = random.Random(seed)
    cp = S.cam.pos
    n = 0
    for i, (x, z) in enumerate(pts):
        if n >= maxn: break
        d = math.hypot(x - cp[0], z - cp[2]) + abs(cp[1]) * .5
        # frustum-ish cull
        v = np.array([x, 1.5, z], f32) - cp
        zz = v @ S.cam.f
        if zz < 0.5: continue
        sx = abs(v @ S.cam.r) / (zz * S.t_ * S.asp)
        if sx > 1.7: continue
        key = CROWD_KEYS[(i * 5 + seed) % 6]
        ch = C[key]
        lod_ = max(lod, 0 if zz < 12 else (1 if zz < 45 else 2))
        r_i = random.Random(i * 7919 + seed * 31)
        yaw = (yawf(i, x, z) if yawf else rng.uniform(-.5, .5))
        ph = rng.uniform(0, 6.28)
        spi = sp * r_i.uniform(.75, 1.3)
        nm = anim
        if callable(anim):
            nm, kk = anim(i)
        else:
            kk = {}
        if nm == 'idle':
            nm = r_i.choices(['idle', 'wave', 'think', 'shrug', 'point', 'cheer', 'idle'], [5, 2, 1, 1, 1, 1, 3])[0]
            if nm == 'cheer': spi *= .6
        a = A(nm, lt, ph=ph, sp=spi, **kk)
        hv = a.get('head', (0, 0, 0))
        if nm != 'freeze':
            a['head'] = (hv[0] + .35 * math.sin(lt * r_i.uniform(.6, 1.4) + ph) * r_i.random(), hv[1] + r_i.uniform(-.1, .1), hv[2] + r_i.uniform(-.12, .12))
        else:
            a['head'] = (r_i.uniform(-.15, .15), r_i.uniform(-.05, .08), r_i.uniform(-.1, .1))
            a['armL'] = (r_i.uniform(-.25, .05), r_i.uniform(.03, .3)); a['armR'] = (r_i.uniform(-.25, .05), r_i.uniform(.03, .3))
        if extra: a.update(extra(i, x, z, lt))
        exn = expr
        VAR = {'neutral': ['neutral', 'smile', 'happy', 'neutral'], 'happy': ['happy', 'laugh', 'smile', 'happy'],
               'laugh': ['laugh', 'happy', 'laugh'], 'deter': ['deter', 'angry', 'deter', 'squint'],
               'worry': ['worry', 'oops', 'worry'], 'shock': ['shock', 'oops', 'shock'], 'cry': ['cry', 'laugh', 'cry']}
        if expr in VAR: exn = r_i.choice(VAR[expr])
        po = mkpose((x, 0, z), a, ex(exn), yaw=yaw, sc=r_i.uniform(.86, 1.1))
        import char as _CH
        po.vname = _CH.CROWD[(i * 7 + seed * 3) % len(_CH.CROWD)]
        draw_char(S, ch, po, lod=lod_); n += 1
        if birds and i % 3 == 0 and lod_ < 2:
            hy = 1.95 + .42 + .45 + .5
            S.box(np.array([x, (hy + .35) * ch.scale, z], f32), np.array([.16, .13, .2], f32), None, '#8c8c96', r=.1)
            S.box(np.array([x, (hy + .5) * ch.scale, z + .15], f32), np.array([.09, .09, .09], f32), None, '#8c8c96', r=.08)
            S.box(np.array([x, (hy + .5) * ch.scale, z + .3], f32), np.array([.04, .03, .07], f32), None, '#ff9a2e', r=.02)

# ---------------- overlays ----------------
def pill(img, text, t, y=.075, scale=1.0, fs=54):
    from PIL import Image, ImageDraw
    pim = Image.fromarray(img); W, H = pim.size
    k = eout(t / .22) * scale
    if k <= 0.01: return img
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    f = font(int(fs * W / 576))
    tw = f.getlength(text); pw = tw + 70 * W / 576; ph = 100 * W / 576
    cx, cy = W / 2, H * y + ph / 2
    d.rounded_rectangle([cx - pw / 2, cy - ph / 2, cx + pw / 2, cy + ph / 2], radius=ph / 2, fill=(18, 14, 40, 235), outline=(255, 205, 50, 255), width=int(7 * W / 576))
    d.text((cx, cy - 2), text, font=f, fill=(255, 215, 60, 255), anchor='mm')
    ov = ov.resize((int(W * k) if k > 0 else 1, int(H * k)), Image.BICUBIC) if k < 0.999 else ov
    if k < .999:
        pos = (int(W / 2 - ov.size[0] / 2), int(cy * k - ov.size[1] * cy / H * 0) if False else int(cy - cy * k))
        pim.paste(ov, (int(W / 2 - ov.size[0] / 2), int(cy - cy * k)), ov)
    else:
        pim.paste(ov, (0, 0), ov)
    return np.array(pim.convert("RGB"))

def bigtext(img, text, t, y=.5, fs=150, col=(255, 235, 60), shake=0, rot=0, dur_in=.15):
    pim = Image.fromarray(img); W, H = pim.size
    k = eout(t / dur_in)
    if k <= .01: return img
    sz = int(fs * W / 576 * (0.6 + .4 * k) * (1.1 if t < dur_in else 1.0))
    f = font(sz)
    while f.getlength(text) + 28 * W / 576 > W * .9 and sz > 12:
        sz = int(sz * .93); f = font(sz)
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    ox = shake * math.sin(t * 90) ; oy = shake * math.cos(t * 77)
    d.text((W / 2 + ox, H * y + oy), text, font=f, fill=col + (255,), anchor='mm', stroke_width=int(14 * W / 576), stroke_fill=(15, 8, 20, 255))
    if rot: ov = ov.rotate(rot, center=(W / 2, H * y), resample=Image.BICUBIC)
    pim.paste(ov, (0, 0), ov)
    return np.array(pim.convert("RGB"))


# ===================== v3 smooth town =====================
import r3 as _r3
_MC = {}
def _m(col, gloss=.12, emis=0., tex=None, tp=None):
    k = (col, gloss, emis, tex)
    if tex is not None or k not in _MC:
        m = _r3.Mat(col, gloss, emis, tex, 0, tp)
        if tex is not None: return m
        _MC[k] = m
    return _MC[k]

def _hash(a, b):
    return (np.sin(a * 12.9898 + b * 78.233) * 43758.5453) % 1.0

def plaza_fn(c1='#cdb28a', c2='#c0a37a', grass='#8fd36a', ext=30.0, size=3.0):
    a = hexc(c1); b = hexc(c2); g = hexc(grass); gr = hexc('#b39a72')
    def f(x, z):
        s = .9
        ix = np.floor(x / s + (np.floor(z / s) % 2) * .5); iz = np.floor(z / s)
        h = _hash(ix, iz)[:, None]
        col = a[None] * (1 - h) + b[None] * h
        fx = (x / s + (np.floor(z / s) % 2) * .5) % 1; fz = (z / s) % 1
        grout = (fx < .05) | (fz < .05)
        col[grout] = gr
        inp = (np.abs(x) < ext) & (np.abs(z) < ext)
        hg = _hash(np.floor(x * 1.3), np.floor(z * 1.3))[:, None]
        gc = g[None] * (.92 + .1 * hg)
        out = np.where(inp[:, None], col, gc)
        return out.astype(f32)
    return f

def _tree(S, x, z, s=1.0, seed=0):
    rng = random.Random(seed)
    S.cap(V3(x, 0, z), V3(x, 2.6 * s, z), .32 * s, _m('#8a5a34', .1))
    greens = ['#6cc24a', '#5ab845', '#7ccf55']
    for k in range(5):
        a = k / 5 * 6.283 + rng.random()
        r = (1.3 + rng.random() * .4) * s
        S.ell(V3(x + math.cos(a) * 1.0 * s, 3.6 * s + rng.random() * .6 * s, z + math.sin(a) * 1.0 * s), V3(r, r * .9, r), _m(greens[k % 3], .08))
    S.ell(V3(x, 4.6 * s, z), V3(1.6 * s, 1.4 * s, 1.6 * s), _m('#79d257', .08))

def V3(*a): return np.array(a, f32)

ROOFS = ['#d9583e', '#c94a3a', '#5a6a8a', '#d9583e', '#b85a3a']
def house(S, x, z, w, h, col, face=(0, 1), seed=0, lit=False, depth=None):
    """pastel house, front facing direction `face` (unit x,z)."""
    rng = random.Random(seed)
    fx, fz = face
    yaw = math.atan2(fx, fz)
    R = Ry(yaw)
    d = w * .85 if depth is None else depth
    body = _m(col, .08)
    S.box(V3(x, h / 2, z), V3(w, h / 2, d), body if False else col, R=R) if False else S.rs.box(V3(x, h / 2, z), V3(w, h / 2, d), body, R)
    S.rs.box(V3(x, .35, z), V3(w + .15, .35, d + .15), _m('#d8c8b0', .1), R)
    roof = _m(ROOFS[seed % len(ROOFS)], .25)
    pitch = .55
    for sx in (-1, 1):
        c = V3(x, h, z) + R @ V3(sx * w * .52, w * .3, 0)
        S.rs.box(c, V3(w * .62, .28, d + .45), roof, R @ Rz(-sx * pitch))
    S.rs.box(V3(x, h, z), V3(w * .72, w * .72, d - .05), body, R @ Rz(math.pi / 4))
    if depth is not None:
        S.rs.box(V3(x, h / 2, z) + R @ V3(0, 0, -d - 3), V3(w, h / 2, 3), body, R)
    if rng.random() < .7:
        S.rs.box(V3(x, h, z) + R @ V3(w * .45, w * .55, -d * .3), V3(.45, .9, .45), _m('#c9b8a0', .1), R)
    # windows on front face
    cols_ = max(2, int(w / 1.7)); rows = max(1, min(3, int((h - 2.2) / 2.8)))
    glass = _m('#ffe9a8' if lit else '#8cc8f0', .9, .35 if lit else .05)
    frame = _m('#ffffff', .2)
    shut = _m(['#3a7bbf', '#4a9a5a', '#c8584a', '#8a6ad0'][seed % 4], .15)
    for r_ in range(rows):
        for c_ in range(cols_):
            u = (c_ - (cols_ - 1) / 2) * (2 * w * .8 / cols_)
            y = 2.4 + r_ * 2.8 + (.6 if r_ == 0 else 0)
            if r_ == 0 and abs(u) < w * .35 and cols_ % 2 == 1: continue
            p = V3(x, y, z) + R @ V3(u, 0, d + .05)
            S.rs.box(p, V3(.62, .82, .08), frame, R)
            S.rs.box(p + R @ V3(0, 0, .06), V3(.48, .66, .06), glass, R)
            if (c_ + r_ + seed) % 3 == 0:
                for sx in (-1, 1):
                    S.rs.box(p + R @ V3(sx * .85, 0, .02), V3(.2, .8, .06), shut, R)
            if r_ > 0 and (c_ + seed) % 2 == 0:
                S.rs.box(p + R @ V3(0, -.95, .2), V3(.6, .16, .18), _m('#8a5a34', .1), R)
                for k in range(3):
                    S.rs.ell(p + R @ V3(-.38 + k * .38, -.72, .25), V3(.2, .16, .16), _m(['#ff5a7a', '#ffb03a', '#ff7ab8'][k], .1))
    # door
    S.rs.box(V3(x, 1.25, z) + R @ V3(0 if cols_ % 2 == 1 else w * .45, 0, d + .06), V3(.62, 1.15, .1), _m('#8a5a34', .2), R)

def town(S, shadows=True, far=True, windows_lit=2):
    lit = windows_lit >= 3
    for i, (x, z, w, h, col) in enumerate(BUILD):
        hh = min(h, 13) * .8 + 2
        ww = w * .92
        fx, fz = -x, -z
        if abs(fx) > abs(fz): face = (np.sign(fx), 0)
        else: face = (0, np.sign(fz))
        house(S, x, z, ww, hh, col, face, i, lit)
    if far:
        for k in range(14):
            a = k / 14 * 6.283 + .2
            r_ = 150 + (k % 3) * 25
            S.rs.ell(V3(math.cos(a) * r_, -8, math.sin(a) * r_), V3(55 + (k % 4) * 10, 30 + (k % 3) * 8, 40), _m(['#7cc85a', '#6ab84e', '#8ad064'][k % 3], .05))
    for i, (x, z) in enumerate(TREES):
        _tree(S, x, z, 1.0, i)


# ===================== v3 details =====================
def tex_awning(lp, n, col, tp, sz):
    k = (np.floor((lp[:, 0] + 50) * 1.6) % 2) == 0
    col[k] = hexc('#ffffff'); return col

def _lamp(S, x, z, h=5.2):
    S.rs.cap(V3(x, 0, z), V3(x, h, z), .12, _m('#2f4a3a', .4))
    S.rs.ell(V3(x, .25, z), V3(.32, .25, .32), _m('#2f4a3a', .4))
    S.rs.ell(V3(x, h + .35, z), V3(.36, .45, .36), _m('#fff2b8', .2, .85))
    S.rs.ell(V3(x, h + .85, z), V3(.45, .14, .45), _m('#2f4a3a', .4))

def _bench(S, x, z, yaw=0):
    R = Ry(yaw); wood = _m('#a8683a', .2); iron = _m('#2f3a3a', .4)
    S.rs.box(V3(x, .55, z), V3(1.2, .07, .35), wood, R)
    S.rs.box(V3(x, 1.0, z) + R @ V3(0, 0, -.32), V3(1.2, .3, .06), wood, R)
    for sx in (-1, 1):
        S.rs.box(V3(x, .27, z) + R @ V3(sx * 1.0, 0, 0), V3(.06, .27, .3), iron, R)

def _bush(S, x, z, s=1.0, seed=0):
    rng = random.Random(seed)
    for k in range(3):
        S.rs.ell(V3(x + (k - 1) * .6 * s, .55 * s + rng.random() * .2, z + rng.uniform(-.2, .2)), V3(.7, .6, .6) * s, _m(['#4fae46', '#5cbc4e', '#469e40'][k], .08))
    if rng.random() < .6:
        for k in range(4):
            S.rs.ell(V3(x + rng.uniform(-.9, .9) * s, .95 * s + rng.random() * .3, z + rng.uniform(.2, .5) * s), V3(.13, .13, .13), _m(['#ff5a7a', '#ffd23f', '#ff8ac8', '#ffffff'][k], .1))

def _car(S, x, z, col, yaw=0):
    R = Ry(yaw)
    S.rs.box(V3(x, .85, z), V3(1.0, .45, 2.0), _m(col, .7), R)
    S.rs.box(V3(x, 1.55, z) + R @ V3(0, 0, -.2), V3(.9, .42, 1.15), _m(col, .7), R)
    S.rs.box(V3(x, 1.6, z) + R @ V3(0, 0, -.2), V3(.93, .3, 1.0), _m('#9fd4ff', .95, .1), R)
    for sx in (-1, 1):
        for sz in (-1, 1):
            S.rs.ell(V3(x, .42, z) + R @ V3(sx * .92, 0, sz * 1.25), V3(.2, .42, .42), _m('#2a2a2e', .3), R)
    for sx in (-1, 1):
        S.rs.ell(V3(x, .95, z) + R @ V3(sx * .6, 0, 2.0), V3(.18, .14, .06), _m('#fff6c8', .5, .8), R)

_house_base = house
def house(S, x, z, w, h, col, face=(0, 1), seed=0, lit=False, depth=None):
    _house_base(S, x, z, w, h, col, face, seed, lit, depth)
    fx, fz = face; R = Ry(math.atan2(fx, fz))
    d = w * .85 if depth is None else depth
    if seed % 3 == 0:
        aw = _r3.Mat(['#e8453a', '#3a8ad0', '#2fae6a'][seed % 3 if seed % 3 else (seed // 3) % 3], .15, 0, tex_awning)
        S.rs.box(V3(x, 3.1, z) + R @ V3(0, 0, d + .9), V3(w * .8, .1, .95), aw, R @ Rx(.3))
    for sx in (-1, 1):
        p = V3(x, 0, z) + R @ V3(sx * w * .62, 0, d + .9)
        _bush(S, float(p[0]), float(p[2]), .9, seed * 3 + sx)

def town(S, shadows=True, far=True, windows_lit=2):
    lit = windows_lit >= 3
    for i, (x, z, w, h, col) in enumerate(BUILD):
        hh = min(h, 13) * .8 + 2
        fx, fz = -x, -z
        face = (np.sign(fx), 0) if abs(fx) > abs(fz) else (0, np.sign(fz))
        house(S, x, z, w * .92, hh, col, face, i, lit)
    if far:
        for k in range(14):
            a = k / 14 * 6.283 + .2
            r_ = 150 + (k % 3) * 25
            S.rs.ell(V3(math.cos(a) * r_, -8, math.sin(a) * r_), V3(55 + (k % 4) * 10, 30 + (k % 3) * 8, 40), _m(['#7cc85a', '#6ab84e', '#8ad064'][k % 3], .05))
    for i, (x, z) in enumerate(TREES):
        _tree(S, x, z, 1.0, i)
    for k in range(-3, 4):
        for (lx, lz) in ((k * 9, -31.5), (k * 9, 31.5), (-31.5, k * 9), (31.5, k * 9)):
            _lamp(S, lx, lz)
    for (bx, bz, by) in ((-14, -29.5, 0), (14, -29.5, 0), (-29.5, 12, 1.57), (29.5, -12, -1.57), (-14, 29.5, 3.14), (14, 29.5, 3.14)):
        _bench(S, bx, bz, by)
    cars = [(-38, -20, '#ff6b5a', 0), (38, 10, '#5ac8ff', 3.14), (-20, 38.5, '#ffd23f', 1.57), (16, -38.5, '#8a6ad0', -1.57), (40, -30, '#6ad07a', 0)]
    for (cx, cz, cc, cy) in cars:
        _car(S, cx, cz, cc, cy)

_plaza_base = plaza_fn
def plaza_fn(c1='#cdb28a', c2='#c0a37a', grass='#8fd36a', ext=30.0, size=3.0):
    base = _plaza_base(c1, c2, grass, ext, size)
    asph = hexc('#6a707c'); line = hexc('#f4f0e0'); side = hexc('#d8ccb8')
    def f(x, z):
        col = base(x, z)
        if ext > 100: return col
        m = np.maximum(np.abs(x), np.abs(z))
        road = (m > 34) & (m < 43)
        h = ((np.sin(np.floor(x * 2) * 12.9 + np.floor(z * 2) * 78.2) * 43758.5) % 1)[:, None]
        col = np.where(road[:, None], asph[None] * (.95 + .06 * h), col)
        sw = ((m > 30) & (m <= 34)) | ((m >= 43) & (m < 46))
        col = np.where(sw[:, None], side[None] * (.95 + .05 * h), col)
        mid = road & (np.abs(m - 38.5) < .12) & ((np.floor((x + z) / 2.5) % 2) == 0)
        col[mid] = line
        return col.astype(f32)
    return f
