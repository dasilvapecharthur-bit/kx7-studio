"""Origin Story ep1 — How was YouTube created?  Low-poly faceted 3D (reference: @buildwithmathias look):
night office by a big window, warm key on faces, holographic navy/cyan panels with a light beam, chips row.
Each narration shot sNN is split in 2-4 sub-shots (avg ~1.7 s) with a moving camera."""
import json, math, random, sys, cv2
sys.path.insert(0, '/home/claude/c2e12')
from c2lib import *
import c2lib as CL
import person as PM
import sets_c2 as SX
import town as TW
mug = SX.mug; box = SX.box; XC = TW.XC
import motionlib as ML
from PIL import Image, ImageDraw, ImageFilter

VOICE = '/home/claude/c2e12/voice.wav'
TIM = json.load(open('/home/claude/c2e12/timing.json'))
SHT = TIM['shots']; DUR = TIM['dur']; WORDS = TIM['words']; TT = TIM['title']
# title words (announcer, title.wav starts at t=0): onsets measured with RMS + voice-band energy + spectral flux
TITLE_T = [0.08, 0.42, 0.79]
TITLE_W = ['IN', 'THIS', 'TOWN']
CUR = [0.0]
SH = {}
def shot(n):
    def d(f): SH[n] = f; return f
    return d
ORDER = sorted(SHT.items(), key=lambda x: x[1])
def nxt(n):
    i = [m for m, _ in ORDER].index(n)
    return ORDER[i + 1][1] if i + 1 < len(ORDER) else DUR
def wt(shot_name, word, nth=0, default=None):
    st = SHT[shot_name]; en = nxt(shot_name); c = 0
    for w in WORDS:
        if w['t0'] is not None and st - 1e-6 <= w['t0'] < en + .3 and word.lower() == w['w'].lower().strip("'.,!?\""):
            if c == nth: return w['t0'] - st
            c += 1
    if default is not None: return default
    raise KeyError((shot_name, word))
def Wd(n, w, d=0.0, nth=0): return wt(n, w, nth, default=d)
def T(n, w=None, nth=0): return SHT[n] + (wt(n, w, nth) if w else 0)

# ------------------------------------------------------------------ helpers
def mouth(amp=1.0):
    try: return ML.talk_mouth(CUR[0], amp=amp, path=VOICE)['mouth']
    except Exception: return 0.0
def blink(seed):
    try: return ML.blink_amount(CUR[0], seed)
    except Exception: return 0.0
def spring(dt, f=2.6, z=.38):
    return ML.spring(dt, f, z) if dt > 0 else 0.0
PB = [2.0]
def cam(u, *keys, pb=None):
    """eased path through camera keys (pos, tgt, fov) + constant handheld float -> camera never still.
    pb: pull-back factor (camera distance x pb along the view axis; default PB)"""
    n = len(keys) - 1
    if n == 0: p, g, f = keys[0]
    else:
        x = cl(u, 0, .99999) * n; i = int(x); k = ease(x - i) if n > 1 else (u * .25 + ease(u) * .75)
        a, b = keys[i], keys[i + 1]
        p = tuple(lerp(a[0][j], b[0][j], k) for j in range(3)); g = tuple(lerp(a[1][j], b[1][j], k) for j in range(3)); f = lerp(a[2], b[2], k)
    pb = PB[0] if pb is None else pb
    p = tuple(g[j] + (p[j] - g[j]) * pb for j in range(3))
    t = CUR[0]
    p = (p[0] + .025 * math.sin(t * .9) + .01 * math.sin(t * 2.3), p[1] + .018 * math.sin(t * 1.3), p[2] + .015 * math.sin(t * .7))
    return (p, g, f)
def orbit(c, dist, a0, a1, h, k, fov=38, ty=0.0, d1=None):
    """camera orbiting/dollying around point c: angle a (0 = front +z), height h above c"""
    a = lerp(a0, a1, k); d = lerp(dist, d1 if d1 is not None else dist, ease(k))
    return ((c[0] + math.sin(a) * d, c[1] + h, c[2] + math.cos(a) * d), (c[0], c[1] + ty, c[2]), fov)
def sub(lt, cuts):
    """cuts: local start times of sub-shots (first 0). -> (index, local time in sub, sub duration)"""
    i = 0
    for j, c in enumerate(cuts):
        if lt >= c: i = j
    st = cuts[i]; en = cuts[i + 1] if i + 1 < len(cuts) else CUR_TN[0]
    return i, lt - st, max(en - st, .05)
CUR_TN = [1.0]

FOUND = dict(chad=(-1.5, 0, .9), steve=(0, 0, 1.2), jawed=(1.5, 0, .9))
PH = {'chad': 0.0, 'steve': 1.1, 'jawed': 2.3, 'ceo': 3.1}
def guy(S, nm, pos=None, yaw=None, P=None, talk=False, ph=None, idle_amp=1.0, **kw):
    pos = pos or FOUND[nm]
    if yaw is None: yaw = {'chad': .25, 'steve': 0.0, 'jawed': -.25}.get(nm, 0.0)
    ph = PH.get(nm, 0) if ph is None else ph
    t = CUR[0]
    life = pz(head=(.07 * math.sin(t * 1.3 + ph), .18 * math.sin(t * .8 + ph * 1.7), .06 * math.sin(t * 1.1 + ph)),
              torso=(.035 * math.sin(t * 1.7 + ph), .06 * math.sin(t * .9 + ph)))
    base = padd(padd(P if P is not None else REST, idle(t, ph, idle_amp * 1.7)), life)
    kw.setdefault('look', (.9 * math.sin(t * 1.1 + ph), .4 * math.sin(t * .7 + ph * 2)))
    if talk: kw.setdefault('brow', .4 * max(0, math.sin(t * 2.6 + ph)))
    mo = kw.pop('mouth', None)
    if mo is None: mo = mouth(1.25) if talk else 0.0
    bl = kw.pop('blink', None)
    if bl is None: bl = blink(sum(map(ord, nm)))
    return person(S, nm, pos, yaw, base, mouth=mo, blink=bl, **kw)
def head_pt(nm, pos=None, up=3.1):
    p = pos or FOUND[nm]; return (p[0], p[1] + up, p[2])
def HEAD(p, y=2.78): return (p[0], y, p[2])
def done(S, gfn=None, dof=None):
    img = out(S, gfn or SX.office_floor2(CUR[0]), dof=dof)
    return sat(img, 1.06)
def scene(c, env=None, roll=0.0, shake=0.0):
    return night_scene(c, env or NIGHT, roll=roll, shake=shake, lt=CUR[0])
def gest(t, keys, f=2.8, z=.4):
    """springy keyed poses [(t, pose)] (overshoot + settle)"""
    cur = keys[0][1]
    for tk, pk in keys[1:]:
        if t >= tk:
            k = spring(t - tk, f, z)
            cur = pmix(cur, pk, k)
    return cur
def walk_in(t, t0, t1, a, b):
    """position along a->b between t0..t1 with ease, + walk cycle pose while moving"""
    k = cl((t - t0) / max(t1 - t0, .01))
    p = tuple(lerp(a[i], b[i], ease(k)) for i in range(3))
    moving = 0 < k < 1
    return p, moving
def yaw_to(a, b): return math.atan2(b[0] - a[0], b[2] - a[2])
def flash(img, k, col=(255, 255, 255)):
    if k <= 0: return img
    return np.clip(img.astype(np.float32) * (1 - k) + np.array(col, np.float32) * k, 0, 255).astype(np.uint8)
def shakexy(img, amp, t):
    if amp < .5: return img
    dx = int(amp * math.sin(t * 91)); dy = int(amp * math.cos(t * 77))
    return np.roll(np.roll(img, dx, 1), dy, 0)

# ---- desk / props (set pieces of the existing office: desk centre (-2.2, -1.4), top y = 1.01)
DESK = (-2.45, 1.065, -1.9); MON = (-2.5, 1.62, -1.92)
MASCOT_FG = (-.9, 1.85, 4.05)   # head of the big mascot on the foreground desk (office2 fg_desk=True)
SEAT = (-2.4, 0, -.95)     # office2: left desk CRT (-2.5,-2.25), keyboard (-2.45,-1.65), chair (-2.4,0,-.95)
def chair(S, p, yaw=PI):
    R = Ry(yaw); P_ = V(*p)
    S.rs.pbox(P_ + V(0, .74, 0), V(.32, .05, .3), M('#1a1c26', .2), R)
    S.rs.pbox(P_ + R @ V(0, 1.15, -.3), V(.3, .38, .04), M('#1a1c26', .2), R)
    S.rs.pbox(P_ + V(0, .38, 0), V(.04, .34, .04), M('#3a3c48', .5), R)
    for a in range(5):
        Rr = Ry(a * 1.2566)
        S.rs.pbox(P_ + Rr @ V(0, .05, .2), V(.03, .03, .2), M('#3a3c48', .5), Rr)
SIT = pz(legL=(-1.45, -1.45), legR=(-1.45, -1.45), bob=-.6)
def sitp(P): return padd(P, dict(legL=(-1.45, -1.45), legR=(-1.45, -1.45), bob=-.6))
def typing(t):
    s = math.sin(t * 17); s2 = math.sin(t * 13 + 1)
    return pz(armL=(1.25 + .06 * s, .08, 1.0 + .1 * s), armR=(1.25 + .06 * s2, .08, 1.0 + .1 * s2), head=(.18, 0, 0), torso=(.1, 0))
_TEX = {}
def paint_tex(key, draw_fn, size=(640, 400), bg=(8, 14, 30), t=0.0, static=True):
    if static and key in _TEX: return _TEX[key]
    im = Image.new('RGBA', (size[0] * 2, size[1] * 2), bg + (255,))
    P = CL.Painter(im, size[0], size[1], t)
    draw_fn(P)
    a = np.asarray(im.resize(size, Image.LANCZOS), np.float32) / 255
    if static: _TEX[key] = a
    return a
def screen(S, c, half, R, tex, k=1.0):
    S.box(V(*c), V(*half), R, '#ffffff', tex=world.img_tex, tp={'img': tex}, emissive=k)
def monitor(S, tex, pos=MON, yaw=0.0, k=1.0):
    R = Ry(yaw); P_ = V(*pos)
    S.rs.pbox(P_, V(.66, .42, .03), M('#0c0d14', .6), R)
    screen(S, P_ + R @ V(0, 0, .035), (.62, .38, .005), R, tex, k)
    S.rs.pbox(P_ + R @ V(0, -.5, -.02), V(.05, .12, .04), M('#0c0d14', .5), R)
def bill(S, p, R, s=1.0):
    S.rs.pbox(V(*p), V(.16, .075, .004) * s, M('#7ec08a', .2), R)
    S.rs.pbox(V(*p) + R @ V(0, 0, .005 * s), V(.05, .05, .002) * s, M('#3a7a4a', .2), R)
    for sx in (-1, 1): S.rs.pbox(V(*p) + R @ V(sx * .12 * s, 0, .005 * s), V(.02, .03, .002) * s, M('#3a7a4a', .2), R)
def slice_(S, p, R):
    S.rs.cvx(V(*p), CL.cvx.hull([(-.12, 0, 0), (.12, 0, 0), (0, 0, .3), (-.12, .03, 0), (.12, .03, 0), (0, .03, .3)]), M('#f0b040', .2), R)
    S.rs.cvx(V(*p) + R @ V(0, .031, .05), CL.cvx.hull([(-.09, 0, 0), (.09, 0, 0), (0, 0, .2), (0, .006, .05)]), M('#d84a2a', .3), R)
    S.rs.pbox(V(*p) + R @ V(0, .02, -.01), V(.13, .03, .03), M('#c88a40', .2), R)
def pizza_box(S, p, n=3, yaw=0.0):
    for i in range(n):
        S.rs.pbox(V(p[0], p[1] + .045 + i * .09, p[2]), V(.3, .04, .3), M('#e8d2a0' if i % 2 == 0 else '#dcc490', .15), Ry(yaw + .15 * i))
    S.rs.pbox(V(p[0], p[1] + .045 + (n - 1) * .09 + .042, p[2]), V(.14, .003, .1), M('#d0402a', .2), Ry(yaw + .15 * (n - 1)))
def camcorder(S, p, R):
    S.rs.pbox(V(*p), V(.09, .1, .17), M('#202024', .5), R)
    S.rs.pbox(V(*p) + R @ V(0, 0, .2), V(.06, .06, .05), M('#40404a', .6), R)
    S.rs.pbox(V(*p) + R @ V(.1, .04, .04), V(.01, .06, .08), M('#3a8aff', .3, .8), R)
    S.rs.pbox(V(*p) + R @ V(-.05, .12, -.08), V(.025, .015, .025), M('#ff2020', .3, 1.0 if (CUR[0] * 2) % 1 < .6 else .1), R)

# ---- panel painters (reference look)
def heart(P, cx, cy, r, col):
    P.ell((cx - r, cy - r * .9, cx, cy + r * .1), fill=col); P.ell((cx, cy - r * .9, cx + r, cy + r * .1), fill=col)
    P.poly([(cx - r * .97, cy - r * .25), (cx + r * .97, cy - r * .25), (cx, cy + r * 1.05)], fill=col)
def playbtn(P, cx, cy, w, col=(255, 40, 50)):
    h = w * .7
    P.rr((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), h * .28, fill=col + (255,))
    P.poly([(cx - w * .12, cy - h * .25), (cx - w * .12, cy + h * .25), (cx + w * .2, cy)], fill=(255, 255, 255, 255))
def pan_big(head, big, sub=None, col=CYAN, bcol=WHT, right=None, rcol=None, bsz=64, unit=None, ucol=None, rows=()):
    def f(P):
        P.header(head, col, right, rcol)
        y = 58 + (P.h - 58 - 34 * len(rows) - (26 if sub else 0)) / 2
        if unit:
            tw = P.tlen(big, bsz); uw = P.tlen(unit, bsz * .38)
            x = P.w / 2 - (tw + 10 + uw) / 2
            P.text(x, y, big, bsz, bcol, 'lm'); P.text(x + tw + 10, y + bsz * .16, unit, bsz * .38, ucol or col, 'lm')
        else:
            P.big(P.w / 2, y, big, bsz, bcol)
        if sub: P.text(P.w / 2, y + bsz * .62 + 6, sub, 15, (190, 210, 240), 'mm', 'semi')
        for i, r in enumerate(rows):
            P.row(P.h - 20 - 34 * (len(rows) - i), *r)
    return f
def pan_rows(head, rows, col=CYAN, right=None, rcol=None, foot=None):
    def f(P):
        P.header(head, col, right, rcol)
        for i, r in enumerate(rows): P.row(54 + i * 38, *r)
        if foot: foot(P)
    return f


# ====================================================================== IN THIS TOWN — ep12 "The Advent Calendar" (low-poly night style)
FOUND.update(otto=(-5.0, 0, .9), mia=(-3.6, 0, 1.0), lou=(-4.2, 0, .6), pepper=(-9.5, 0, -.4), bob=(5.2, 0, -.4))
PH.update(otto=0.4, mia=1.6, lou=2.9, pepper=3.3, bob=.8)
HS = {nm: PM.CAST[nm].get('h', 1.0) for nm in ('otto', 'mia', 'lou', 'pepper', 'bob')}
def HT(nm, p): return HC(nm, p, 3.55)
def HC(nm, p, k=2.62): return (p[0], p[1] + k * HS[nm], p[2])
def sn(img, t, n=70, k=1.0):
    """falling snow (cheap overlay)"""
    H, W = img.shape[:2]; lay = img.copy()
    for i in range(n):
        h1 = (i * 0.61803) % 1; h2 = (i * 0.37129 + .13) % 1; h3 = (i * 0.8191) % 1
        x = (h1 * W + 18 * math.sin(t * .8 + i)) % W; y = ((h2 * H) + t * (60 + 80 * h3)) % H
        r = 1 + 2.2 * h3
        cv2.circle(lay, (int(x), int(y)), int(r + .5), (235, 240, 255), -1, cv2.LINE_AA)
    return cv2.addWeighted(img, 1 - .55 * k, lay, .55 * k, 0)
def hscene(c, street_=False, roll=0.0, shake=0.0):
    S = night_scene(c, TW.HSTREET if street_ else TW.HORROR, roll=roll, shake=shake, lt=CUR[0]); TW.horror_light(S, street_); return S
ROLL = [0.0]
def room(c, lt, shake=0.0, **kw):
    S = hscene(c, False, ROLL[0], shake); TW.xmas_room(S, lt, **kw); return S
def street(c, lt, shake=0.0, **kw):
    S = hscene(c, True, ROLL[0], shake); TW.xmas_street(S, lt, **kw); return S
_VG = {}
def grade(img, t, dark=1.0):
    H, W = img.shape[:2]
    if 'v' not in _VG:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); r = np.sqrt(((xx - W / 2) / (W * .62)) ** 2 + ((yy - H / 2) / (H * .62)) ** 2)
        _VG['v'] = np.clip(1.15 - .55 * r ** 2.2, .35, 1.0)[..., None]
    f = img.astype(np.float32)
    g = f.mean(2, keepdims=True); f = g + (f - g) * .88                  # slight desaturation
    f = f * np.array([.94, 1.0, 1.08], np.float32)                      # cold tint
    fl = 1.0 - (.14 if (math.sin(t * 53) * math.sin(t * 17.3) > .82) else 0.0)
    f = f * _VG['v'] * fl * dark
    f += np.random.RandomState(int(t * 30) % 97).randn(H, W, 1).astype(np.float32) * 3.0
    return np.clip(f, 0, 255).astype(np.uint8)
def fin_room(S, dof=(7.5, .07), snow=0.0):
    img = sat(out(S, TW.room_floor(CUR[0]), dof=dof), 1.04)
    img = sn(img, CUR[0], 40, snow) if snow else img
    return grade(img, CUR[0])
def fin_street(S, dof=(11, .06)):
    return grade(sn(sat(out(S, TW.town_ground(CUR[0]), dof=dof), 1.04), CUR[0], 80), CUR[0])
def cuc(nm, p, k, a0, a1, d0=1.8, d1=1.5, h=.1, fov=36, ty=.32, pb=None):
    c = HC(nm, p); s_ = HS[nm]
    return cam(k, orbit(c, d0 * 1.15 * s_, a0, a1, h * s_, 0, fov, ty * s_)[:3], orbit(c, d1 * 1.15 * s_, a0, a1, h * s_, 1, fov - 2, ty * s_)[:3], pb=pb)
def who(S, nm, p, yaw=0.0, P=None, **kw): return guy(S, nm, p, yaw, P=P, **kw)
def profile(name, role, col, letter, sub_=None):
    def pan(P):
        P.header('PROFILE', col, role, col)
        P.rr((20, 54, 110, 144), 12, fill=col + (40,), ol=col + (255,), wd=1.6)
        P.text(65, 99, letter, 46, WHT, 'mm', 'black')
        P.text(130, 76, name, 26, WHT, 'lm', 'xb'); P.text(130, 106, sub_ or role, 15, (190, 210, 240), 'lm', 'semi')
        P.wave(130, 132, P.w - 24, 10, col, 4, 1.0)
    return pan
def stamp(img, txt, st, col=RED, y=1060, rot=-8):
    kk = st / .16
    pil = Image.fromarray(img).convert('RGBA'); lay = Image.new('RGBA', pil.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    s_ = 2 - back(kk) if kk < 1 else 1
    f = fnt(int(70 * s_), 'black'); tw = d.textlength(txt, font=f)
    d.rounded_rectangle((360 - tw / 2 - 22, y - 52 * s_, 360 + tw / 2 + 22, y + 52 * s_), int(14 * s_), outline=col + (255,), width=int(8 * s_))
    d.text((360, y), txt, font=f, fill=col + (255,), anchor='mm')
    lay = lay.rotate(rot, center=(360, y))
    return np.array(Image.alpha_composite(pil, lay).convert('RGB'))
TALKY = lambda t: gest(t, [(0, REST), (.1, pz(armR=(1.0, .3, 1.3), armL=(.4, .2, .8), head=(0, .1, 0)))])
SCARED = pz(armL=(.9, .3, 1.7), armR=(.9, .3, 1.7), head=(-.1, 0, 0), torso=(-.06, 0))
OC = (-5.4, 0, 1.0)   # Otto near the calendar
CALC = (-6.75, 2.9, -2.6)

# ------------------------------------------------------------------ s00 title
@shot('s00')
def s00(u, lt, Tn):
    c = cam(u, ((1.5, 3.4, 11.5), (-2.2, 2.6, -3), 48), ((.4, 3.0, 9.4), (-2.3, 2.6, -3), 44), pb=1.0)
    S = street(c, lt)
    who(S, 'otto', (-2.4, 0, .9), .1, P=gest(lt, [(0, REST), (TITLE_T[2], pz(armL=(.7, .3, 1.3), armR=(.7, .3, 1.3)))]), eyes='wide' if lt > TITLE_T[2] else 'normal')
    img = fin_street(S)
    img = (img.astype(np.float32) * .42).astype(np.uint8)
    pil = Image.fromarray(img).convert('RGBA')
    lay = Image.new('RGBA', pil.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    spec = [('IN', WHT, 104, 470), ('THIS', WHT, 104, 590), ('TOWN', (255, 60, 70), 130, 735)]
    shake = 0.0; fl = 0.0; chroma = 0.0
    for i, (txt, col, sz, y) in enumerate(spec):
        t0 = TITLE_T[i]
        if lt < t0 - .02: continue
        k = (lt - t0 + .02) / .16
        s = 2.6 - 1.6 * back(min(k, 1), 2.4) if k < 1 else 1.0 + .015 * math.sin(lt * 7 + i)
        dt = lt - t0 - .1
        if 0 < dt < .5:
            shake = max(shake, 16 * math.exp(-dt * 10) * (1.4 if i == 2 else 1)); chroma = max(chroma, 10 * math.exp(-dt * 12))
        if -0.02 < lt - t0 < .12: fl = max(fl, .55 * (1 - (lt - t0 + .02) / .14))
        fz = int(sz * s); f = fnt(fz, 'black'); x = 360; st_ = max(7, fz // 12)
        d.text((x + 6, y + 10), txt, font=f, fill=(0, 0, 0, 160), anchor='mm', stroke_width=st_, stroke_fill=(0, 0, 0, 160))
        d.text((x, y), txt, font=f, fill=col + (255,), anchor='mm', stroke_width=st_, stroke_fill=(8, 12, 32, 255))
    gl = lay.filter(ImageFilter.GaussianBlur(16))
    ga = np.array(gl).astype(np.float32); ga[..., :3] = np.array(CYAN, np.float32); ga[..., 3] *= .55
    pil = Image.alpha_composite(pil, Image.fromarray(ga.astype(np.uint8))); pil = Image.alpha_composite(pil, lay)
    img = np.array(pil.convert('RGB'))
    if chroma > .5:
        c_ = int(chroma); img = np.dstack([np.roll(img[..., 0], c_, 1), img[..., 1], np.roll(img[..., 2], -c_, 1)])
    img = shakexy(img, shake, lt); img = flash(img, fl)
    if lt < .05: img = (img.astype(np.float32) * (lt / .05)).astype(np.uint8)
    if lt > TITLE_T[2] + .25: img = chips(img, [('CHRISTMAS HORROR', RED), ('EP. 12', YEL)], y=.73, k=(lt - TITLE_T[2] - .25) / .3)
    return img

# ------------------------------------------------------------------ s01 hook
@shot('s01')
def s01(u, lt, Tn):
    tc = Wd('s01', 'giant', 1.9) - .25; tm = Wd('s01', 'midnight', 4.2) - .2; td = Wd('s01', 'one', 5.4) - .15
    tg = Wd('s01', 'gift', 7.0) - .3; te = Wd('s01', 'Everyone', 8.2, ) - .15
    i, st, sd = sub(lt, [0, tc, tm, td, tg, te])
    k = st / sd
    if i == 0:     # crane down on the street
        c = cam(k, ((3.0, 7.5, 13.0), (-2, 3.2, -3), 52), ((1.0, 3.2, 9.5), (-2.4, 2.8, -3), 46), pb=1.0)
        S = street(c, lt); img = fin_street(S)
        return chips(img, [('EVERY HOUSE', GRN), ('DEC 1', YEL)], k=st / .3)
    if i == 1:     # giant calendar wall
        c = cam(k, ((-4.8, 3.2, 9.0), (-6.7, 3.6, -2), 46), ((-6.2, 3.4, 6.2), (-6.75, 3.6, -2), 40), pb=1.0)
        S = room(c, lt, open_n=0); img = fin_room(S, snow=1)
        return holo(img, S, (-6.75, 6.4, -2.6), pan_big('EVERY HOUSE GETS', 'ADVENT CALENDAR', 'giant  •  24 little doors', RED, WHT, 'XMAS', GRN, 38), (520, 150), k=st / .3, col=RED)
    if i == 2:     # clock: midnight
        c = cam(k, ((-1.4, 6.2, 7.0), (-2.4, 6.6, -2.8), 40), ((-2.0, 6.5, 4.8), (-2.4, 6.6, -2.8), 34), pb=1.0)
        S = room(c, lt); img = fin_room(S)
        return holo(img, S, (-2.4, 7.4, -2.8), pan_big('EVERY NIGHT AT', '12:00', 'MIDNIGHT', YEL, WHT, 'TIME', YEL, 84), (460, 190), k=st / .25, col=YEL)
    if i == 3:     # one little door opens by itself
        c = cam(k, ((-4.6, 5.2, 5.5), (-7.4, 5.4, -2.6), 38), ((-6.1, 5.3, 3.4), (-7.5, 5.5, -2.6), 30), pb=1.0)
        S = room(c, lt, open_n=1 if st > .5 else 0, glow=.5)
        img = fin_room(S)
        return holo(img, S, (-7.4, 5.9, -2.6), pan_big('DOOR No. 1', 'OPENS BY ITSELF', None, CYAN, WHT, 'AUTO', GRN, 38), (500, 130), k=st / .3)
    if i == 4:     # gives you a gift
        p = (-5.0, 0, 1.0)
        c = cuc('otto', p, k, -.25, -.1, 1.9, 1.5)
        S = room(c, lt, open_n=1)
        r = who(S, 'otto', p, .1, P=gest(st, [(0, REST), (.15, pz(armR=(1.5, .15, 1.9), armL=(.5, .2, .8)))]), smile=1)
        img = fin_room(S)
        return holo(img, S, HT('otto', p), pan_big('NIGHTLY DELIVERY', 'A GIFT', 'for every house', GRN, WHT, 'FREE', GRN, 56), (470, 160), k=st / .3, col=GRN)
    p = (-5.0, 0, 1.0)    # everyone's does... except mine
    c = cuc('otto', p, k, .2, .05, 1.7, 1.35)
    S = room(c, lt, open_n=0)
    who(S, 'otto', p, -.15, P=gest(st, [(0, REST), (.1, SHRUG)], 3.4, .35), brow=-.6, smile=-1)
    img = fin_room(S)
    img = holo(img, S, HT('otto', p), pan_big('OTTO\'S CALENDAR', 'EXCEPT MINE', None, RED, RED, 'ERROR', RED, 44), (500, 150), k=st / .25, col=RED)
    return chips(img, [('EVERYONE ELSE', GRN), ('MINE ???', RED)], k=st / .3)

# ------------------------------------------------------------------ s02 Mrs. Pepper
@shot('s02')
def s02(u, lt, Tn):
    tn = Wd('s02', 'never', 2.1) - .2; tp = Wd('s02', 'Perfect', 3.7) - .2
    i, st, sd = sub(lt, [0, tn, tp])
    k = st / sd
    pp = (-9.5, 0, -.2)
    if i == 0:
        c = cuc('pepper', pp, k, .35, .15, 2.0, 1.6, pb=1.9)
        S = street(c, lt)
        r = who(S, 'pepper', pp, -.1, P=gest(st, [(0, REST), (.1, pz(armR=(1.6, .1, 2.0), armL=(.3, .2, .6)))]), smile=.8, talk=True)
        mug(S, tuple(r['hand_r'] + V(0, .0, .12)), '#e8402a', 0.0, True, lt)
        img = fin_street(S)
        return holo(img, S, HT('pepper', pp), pan_big('MRS. PEPPER\'S DOOR', 'HOT COCOA', None, ORG, WHT, 'GIFT', ORG, 52), (480, 150), k=st / .3, col=ORG)
    if i == 1:     # mug close
        c = cam(k, ((-9.0, 2.3, 2.6), (-9.5, 2.1, -.2), 36), ((-9.2, 2.2, 1.8), (-9.5, 2.1, -.2), 30), pb=1.0)
        S = street(c, lt)
        r = who(S, 'pepper', pp, -.2, P=pz(armR=(1.6, .1, 2.0), armL=(.3, .2, .6)), smile=1)
        mug(S, tuple(r['hand_r'] + V(0, .0, .12)), '#e8402a', 0.0, True, lt)
        img = fin_street(S, (2.2, .12))
        return holo(img, S, HT('pepper', pp), pan_big('COCOA TEMPERATURE', '∞', 'never gets cold', ORG, ORG, 'WARM', GRN, 70), (440, 170), k=st / .3, col=ORG)
    c = cuc('pepper', pp, k, -.3, -.1, 1.8, 1.5)
    S = street(c, lt)
    who(S, 'pepper', pp, .2, P=gest(st, [(0, REST), (.05, pz(armR=(2.0, .2, 1.2), armL=(.2, .1, .3)))]), smile=1, talk=True)
    img = fin_street(S)
    return bubble(img, S, HT('pepper', pp), 'PERFECT.', k=st / .2, who='MRS. PEPPER', col=GRN)

# ------------------------------------------------------------------ s03 Mister Bob + scarf
@shot('s03')
def s03(u, lt, Tn):
    tk = Wd('s03', 'knits', 2.0) - .3; tp = Wd('s03', 'Perfect', 3.1) - .2
    i, st, sd = sub(lt, [0, tk, tp])
    k = st / sd
    bp = (5.2, 0, -.2)
    def scarf_on(S, kk=1.0):
        c0 = HC('bob', bp, 1.98)
        TW.scarf_wrap(S, (c0[0] - .02, c0[1] + .12, c0[2] + .05), (c0[0] + .02, c0[1] - .12, c0[2] + .05), kk, .24 * HS['bob'], 4)
        # hanging tail
        S.rs.pbox(V(c0[0] + .2, c0[1] - .5 * kk, c0[2] + .3), V(.07, .45 * kk, .02), M('#d83a3a', .1), np.eye(3, dtype=np.float32))
    if i == 0:
        c = cuc('bob', bp, k, -.35, -.15, 2.0, 1.6, pb=1.9)
        S = street(c, lt)
        who(S, 'bob', bp, .15, P=gest(st, [(0, REST), (.1, pz(armR=(1.0, .3, 1.4), armL=(.3, .1, .6)))]), smile=.7, talk=True)
        scarf_on(S)
        img = fin_street(S)
        return holo(img, S, HT('bob', bp), pan_big('MISTER BOB\'S DOOR', 'A SCARF', None, CYAN, WHT, 'GIFT', CYAN, 52), (480, 150), k=st / .3)
    if i == 1:
        c = cam(k, ((5.9, 2.9, 2.4), (5.2, 2.55, -.1), 34), ((5.7, 2.8, 1.7), (5.2, 2.55, -.1), 28), pb=1.0)
        S = street(c, lt)
        who(S, 'bob', bp, .1, P=REST, smile=.8)
        scarf_on(S, .55 + .45 * ease(st / sd))
        # needles clicking
        for sx in (-1, 1): S.rs.cap(V(5.0 + sx * .1, 2.0, .4), V(5.0 + sx * .1 + sx * .12, 2.45 + .03 * math.sin(lt * 20), .3), .012, M('#e8e8f0', .6))
        img = fin_street(S, (2.2, .1))
        return holo(img, S, HT('bob', bp), pan_big('SCARF', 'KNITS ITSELF', None, CYAN, WHT, 'LIVE', GRN, 42), (440, 140), k=st / .3)
    c = cuc('bob', bp, k, .3, .1, 1.8, 1.5)
    S = street(c, lt)
    who(S, 'bob', bp, -.2, P=gest(st, [(0, REST), (.05, pz(armR=(2.0, .2, 1.2)))]), smile=1, talk=True)
    scarf_on(S)
    img = fin_street(S)
    return bubble(img, S, HT('bob', bp), 'PERFECT.', k=st / .2, who='MISTER BOB', col=GRN)

# ------------------------------------------------------------------ s04 my name is Otto
@shot('s04')
def s04(u, lt, Tn):
    tm = Wd('s04', 'twelve', 1.8) - .3; tg = Wd('s04', 'calendar', 3.0) - .3; te = Wd('s04', 'Every', 5.0) - .2; tt = Wd('s04', 'takes', 7.0) - .3
    i, st, sd = sub(lt, [0, tm, tg, te, tt])
    k = st / sd
    p = (-5.0, 0, 1.0)
    if i == 0:
        c = cuc('otto', p, k, -.3, -.12, 1.9, 1.5)
        S = room(c, lt); who(S, 'otto', p, .1, P=gest(st, [(0, REST), (.1, pz(armR=(.9, .3, 1.2)))]), talk=True, smile=.8)
        img = fin_room(S, snow=1)
        return holo(img, S, HT('otto', p), profile('OTTO', 'HERO', GRN, 'O', 'wears the green beanie'), (520, 170), k=st / .3, col=GRN)
    if i == 1:
        c = cuc('otto', p, k, .25, .08, 1.7, 1.35)
        S = room(c, lt); who(S, 'otto', p, -.1, P=gest(st, [(0, REST), (.05, pz(armR=(1.8, .2, 1.4)))]), talk=True, smile=.6)
        img = fin_room(S)
        return holo(img, S, HT('otto', p), pan_big('OTTO', '12', 'years old', GRN, WHT, 'AGE', GRN, 96), (440, 190), k=st / .25, col=GRN)
    if i == 2:     # wide: Otto + calendar, "doesn't give gifts"
        c = cam(k, ((-3.2, 3.0, 8.4), (-6.0, 2.8, -1), 48), ((-4.6, 2.9, 6.8), (-6.2, 2.8, -1), 44), pb=1.0)
        S = room(c, lt, open_n=0)
        who(S, 'otto', (-4.8, 0, 1.2), -.5, P=gest(st, [(0, REST), (.1, SHRUG)]), talk=True)
        img = fin_room(S, snow=1)
        return holo(img, S, (-6.6, 6.5, -2.6), pan_big('OTTO\'S CALENDAR', 'GIFTS: 0', None, RED, RED, 'EMPTY', RED, 64), (480, 170), k=st / .3, col=RED)
    if i == 3:     # night: door opens
        c = cam(k, ((-5.3, 3.4, 6.5), (-7.3, 4.8, -2.6), 40), ((-6.4, 4.0, 3.8), (-7.5, 5.2, -2.6), 32), pb=1.0)
        S = room(c, lt, open_n=1, glow=.2, blink=False)
        img = fin_room(S)
        return chips(holo(img, S, (-7.4, 6.2, -2.6), pan_big('EVERY NIGHT', 'THE DOOR OPENS', None, PINK, WHT, '...', PINK, 38), (480, 130), k=st / .3, col=PINK), [('NIGHT', PINK), ('00:00', YEL)], k=st / .3)
    # something inside takes one
    c = cam(k, ((-6.8, 3.6, 3.6), (-7.0, 4.7, -2.7), 34), ((-6.9, 3.8, 2.4), (-7.1, 5.0, -2.7), 28), pb=1.0)
    S = room(c, lt, open_n=1, glow=.4, blink=False)
    TW.tinsel_hand(S, (-7.5, 5.15, -2.6), (-7.2, 5.1, -1.6), lt, reach=cl(st / 1.2) * .5, fingers=False)
    img = fin_room(S)
    return holo(img, S, (-7.4, 6.3, -2.6), pan_big('SOMETHING INSIDE', 'TAKES ONE', None, RED, RED, 'ALERT', RED, 44), (480, 130), k=st / .25, col=RED)

# ------------------------------------------------------------------ s05 night one / two / three / dog
@shot('s05')
def s05(u, lt, Tn):
    t2 = Wd('s05', 'Night', 3.0, 1) - .25; t3 = Wd('s05', 'Night', 4.6, 2) - .25; td = Wd('s05', 'dog', 7.0, 1) - .3
    t1 = Wd('s05', 'Night', .0, 0) - .05
    i, st, sd = sub(lt, [0, t2 - 1.0, t2, t3 - .9, t3, td])
    k = st / sd
    p = (-5.0, 0, 1.0)
    def theft(nm_, big, col, what, extra=None):
        c = cam(k, ((-4.4, 3.0, 6.0), (-6.5, 2.4, -1.5), 44), ((-5.6, 2.8, 4.6), (-6.8, 2.3, -1.5), 38), pb=1.0)
        S = room(c, lt, open_n=3, glow=.6, blink=False)
        who(S, 'otto', (-5.0, 0, .6), .1, P=gest(st, [(0, REST), (.4, SCARED)]), eyes='wide', mouth=.5 if st > .4 else 0)
        if extra: extra(S)
        img = fin_room(S)
        img = holo(img, S, (-6.7, 5.5, -2.6), pan_big(nm_, big, None, col, WHT, 'TAKEN', RED, 56), (480, 150), k=st / .3, col=col)
        return img
    if i in (0, 1):   # night one: glove
        def gl(S):
            q = V(-6.0 - 1.4 * ease(st / 2.0), 2.55 + 1.0 * ease(st / 2.0), -1.8 + 1.0 * ease(st / 2.0))
            S.rs.pbox(q, V(.16, .2, .05), M('#d84a4a', .2), Ry(lt * 3)); S.rs.pbox(q + V(.16, .08, 0), V(.06, .09, .04), M('#d84a4a', .2), Ry(lt * 3))
            TW.tinsel_hand(S, (-7.5, 2.4, -2.6), (float(q[0]), float(q[1]), float(q[2])), lt, 1.0, .1, False)
        return theft('NIGHT ONE', 'GLOVE', RED, 'glove', gl)
    if i in (2, 3):   # night two: bike
        def bk(S):
            TW.tinsel_hand(S, (-7.5, 2.4, -2.6), (-5.6, 1.0, -1.0), lt, 1.0, .1, False)
            SX._bike(S, (-5.8 - .6 * ease(st / 2.0), .0 + 1.0 * ease(st / 2.0), -1.0), 1.2 + lt, '#3a8ad8')
        return theft('NIGHT TWO', 'BIKE', CYAN, 'bike', bk)
    if i == 4:        # night three: squeaky toy
        def toy(S):
            q = V(-6.0 - .6 * ease(st / 2.0), 1.1 + .6 * ease(st / 2.0), -1.2)
            S.rs.ell(q, V(.22, .18, .18), M('#ffd23a', .3)); S.rs.ell(q + V(.18, .16, 0), V(.12, .12, .12), M('#ffd23a', .3)); S.rs.pbox(q + V(.32, .14, 0), V(.07, .03, .05), M('#ff8a2a', .3), np.eye(3, dtype=np.float32))
            TW.tinsel_hand(S, (-7.5, 2.4, -2.6), (float(q[0]), float(q[1]), float(q[2])), lt, 1.0, .1, False)
        return theft('NIGHT THREE', 'SQUEAKY TOY', YEL, 'toy', toy)
    # dog under the bed
    c = cam(k, ((1.6, .55, 5.6), (3.2, .35, -.8), 40), ((2.4, .5, 4.2), (3.3, .32, -.8), 34), pb=1.0)
    S = room(c, lt, open_n=3, blink=False)
    box(S, (3.4, .55, -1.2), (1.6, .12, .9), '#3a4a7a', .2); box(S, (3.4, .1, -1.2), (1.6, .1, .9), '#201830', .2)
    for sx in (-1.4, 1.4): box(S, (3.4 + sx, .3, -.4), (.08, .3, .08), '#2a1a14', .2)
    for sx in (-.12, .12): S.rs.ell(V(3.4 + sx, .2, -.85), V(.045, .06, .03), M('#ffffff', .3, 1.6 if (lt % 2.4) > .2 else .1))
    img = fin_room(S, (4.5, .09))
    return chips(holo(img, S, (3.4, 1.2, -1.2), pan_big('OTTO\'S DOG', 'HIDING', 'under the bed', RED, RED, 'SINCE', RED, 54), (440, 150), k=st / .3, col=RED), [('3 NIGHTS', RED), ('SCARED', YEL)], k=st / .3)

# ------------------------------------------------------------------ s06 count the doors
@shot('s06')
def s06(u, lt, Tn):
    tc = Wd('s06', 'counted', 1.0) - .2; t24 = Wd('s06', 'Twenty-four', 2.5) - .2; t25 = Wd('s06', 'twenty-five', 4.3) - .25
    tb = Wd('s06', 'bigger', 6.1) - .2; tp = Wd('s06', 'Shaped', 7.4) - .2
    i, st, sd = sub(lt, [0, tc, t24, t25, tb, tp])
    k = st / sd
    p = (-5.2, 0, 1.0)
    if i == 0:
        c = cuc('otto', p, k, -.25, -.1, 1.8, 1.5)
        S = room(c, lt, open_n=3); who(S, 'otto', p, .1, P=TALKY(st), talk=True, brow=.4)
        img = fin_room(S)
        return holo(img, S, HT('otto', p), pan_big('LAST NIGHT', 'I COUNTED', 'the doors', CYAN, WHT, 'COUNT', CYAN, 48), (480, 150), k=st / .3)
    if i == 1:     # counting at the calendar
        c = cam(k, ((-4.6, 3.8, 6.0), (-6.5, 4.2, -2.6), 40), ((-6.0, 3.9, 4.4), (-6.6, 4.3, -2.6), 34), pb=1.0)
        S = room(c, lt, open_n=3)
        who(S, 'otto', (-5.9, 0, 1.4), -.05, P=pz(armR=(2.1 + .15 * math.sin(lt * 6), .1, .3), armL=(.2, .2, .4), head=(-.2, 0, 0)), smile=0, brow=.3)
        img = fin_room(S)
        n = int(cl(st / sd) * 24 + .5)
        return holo(img, S, (-6.7, 6.6, -2.6), pan_big('COUNTING DOORS', str(n), None, CYAN, WHT, 'DOORS', CYAN, 96), (440, 190), k=1)
    if i == 2:
        c = cam(k, ((-4.0, 3.6, 7.0), (-6.7, 3.6, -2.6), 44), ((-5.8, 3.7, 5.0), (-6.75, 3.6, -2.6), 36), pb=1.0)
        S = room(c, lt, open_n=3); img = fin_room(S)
        return holo(img, S, (-6.7, 6.6, -2.6), pan_big('LITTLE DOORS', '24', 'on every calendar', GRN, WHT, 'NORMAL', GRN, 96), (440, 190), k=st / .25, col=GRN)
    if i == 3:     # pan down to door 25
        c = cam(k, ((-5.2, 4.0, 5.4), (-6.75, 4.2, -2.6), 38), ((-6.3, 2.3, 4.0), (-6.75, 2.3, -2.6), 32), pb=1.0)
        S = room(c, lt, open_n=3); img = fin_room(S)
        return holo(img, S, (-6.7, 3.6, -2.6), pan_big('MINE HAS', '25', None, RED, RED, '+1', RED, 110), (400, 200), k=st / .2, col=RED)
    if i == 4:     # bigger
        c = cam(k, ((-6.2, 2.5, 3.8), (-6.75, 2.4, -2.6), 32), ((-6.7, 2.4, 2.4), (-6.75, 2.4, -2.6), 24), pb=1.0)
        S = room(c, lt, open_n=3, glow=.3); img = fin_room(S)
        return chips(stamp(img, 'BIGGER', st), [('DOOR 25', RED), ('+1', YEL)], k=st / .3)
    c = cam(k, ((-6.4, 2.4, 2.8), (-6.75, 2.4, -2.6), 26), ((-6.75, 2.5, 1.5), (-6.75, 2.4, -2.6), 20), pb=1.0)
    S = room(c, lt, open_n=3, glow=.7); img = fin_room(S, (2.5, .1))
    img = holo(img, S, (-6.7, 3.6, -2.6), pan_big('SHAPE', 'A PERSON', None, PINK, PINK, '???', PINK, 52), (440, 150), k=st / .25, col=PINK)
    return flash(shakexy(img, 6 * math.exp(-st * 6), lt), .45 * cl(1 - st / .15))

# ------------------------------------------------------------------ s07 Mia: it's a countdown
@shot('s07')
def s07(u, lt, Tn):
    tn = Wd('s07', 'Otto', 1.7) - .25; ts = Wd('s07', 'countdown', 3.6) - .35
    i, st, sd = sub(lt, [0, tn, ts])
    k = st / sd
    mp = (-3.6, 0, 1.0)
    if i == 0:
        c = cuc('mia', mp, k, .3, .12, 1.8, 1.5)
        S = room(c, lt); who(S, 'mia', mp, -.1, P=gest(st, [(0, REST), (.1, pz(armR=(1.1, .4, 1.6)))]), talk=True, brow=.3)
        img = fin_room(S)
        return holo(img, S, HT('mia', mp), profile('MIA', 'BEST FRIEND', PINK, 'M', 'whispering'), (520, 170), k=st / .3, col=PINK)
    if i == 1:
        c = cam(k, ((-1.3, 2.8, 6.4), (-4.4, 2.2, .9), 42), ((-2.6, 2.7, 5.2), (-4.5, 2.2, .9), 36), pb=1.0)
        S = room(c, lt)
        who(S, 'mia', mp, .6, P=pz(armR=(1.0, .4, 1.6)), talk=True)
        who(S, 'otto', (-5.3, 0, 1.0), -.5, P=gest(st, [(0, REST), (.2, SHOCK)]), eyes='wide', mouth=.5)
        img = fin_room(S)
        return bubble(img, S, HT('mia', mp), "That's not a calendar.", k=st / .25, who='MIA', col=PINK, sz=24)
    c = cam(k, ((-4.2, 3.8, 6.2), (-6.7, 4.0, -2.6), 42), ((-6.0, 3.9, 4.8), (-6.75, 4.0, -2.6), 38), pb=1.0)
    S = room(c, lt, open_n=3); img = fin_room(S)
    def pan(P):
        P.header("IT'S A", RED, 'WARNING', RED)
        P.big(P.w / 2, 88, 'COUNTDOWN', 62, RED)
        P.text(P.w / 2, 138, '25 doors  •  25 nights?', 16, (255, 190, 190), 'mm', 'semi')
    return holo(img, S, (-6.7, 6.6, -2.6), pan, (520, 170), k=st / .25, col=RED)

# ------------------------------------------------------------------ s08 tonight, 11:59, silence
@shot('s08')
def s08(u, lt, Tn):
    tt = Wd('s08', 'Eleven', 1.5) - .2; tw = Wd('s08', 'whole', 3.2) - .2; tl = Wd('s08', 'Even', 5.2) - .15; tst = Wd('s08', 'stopped', 6.1)
    i, st, sd = sub(lt, [0, tt, tw, tl])
    k = st / sd
    if i == 0:     # stayed up
        c = cam(k, ((-1.0, 2.6, 8.0), (-3.0, 1.8, 0), 46), ((-1.6, 2.4, 6.0), (-3.4, 1.8, 0), 40), pb=1.0)
        S = room(c, lt)
        who(S, 'otto', (-3.6, .0, .6), .3, P=sitp(REST) if False else REST, brow=.3)
        who(S, 'mia', (-2.2, 0, .6), -.3, P=REST, brow=.3, eyes='wide')
        img = fin_room(S, snow=1)
        return chips(holo(img, S, (-3.0, 3.6, .6), pan_big('TONIGHT', 'WE STAY UP', None, YEL, WHT, 'STAKEOUT', YEL, 44), (480, 130), k=st / .3, col=YEL), [('OTTO', GRN), ('MIA', PINK)], k=st / .3)
    if i == 1:     # 11:59
        c = cam(k, ((-1.6, 6.4, 5.2), (-2.4, 6.6, -2.8), 34), ((-2.2, 6.6, 3.8), (-2.4, 6.6, -2.8), 26), pb=1.0)
        S = room(c, lt); img = fin_room(S)
        return holo(img, S, (-2.4, 7.4, -2.8), pan_big('ALMOST...', '11:59', 'PM', RED, WHT, 'TICK', RED, 96), (440, 190), k=st / .25, col=RED)
    if i == 2:     # whole street silent
        c = cam(k, ((4.0, 5.5, 14.0), (-2, 3.0, -3), 54), ((1.0, 3.2, 10.5), (-2.2, 2.8, -3), 46), pb=1.0)
        S = street(c, lt); img = fin_street(S)
        return chips(img, [('THE WHOLE STREET', CYAN), ('SILENT', YEL)], k=st / .3)
    # lights stop blinking (houses + tree)
    blk = lt < tst
    c = cam(k, ((-2.8, 2.6, 5.4), (-2.4, 3.9, -3.5), 40), ((-1.8, 2.8, 4.2), (-2.4, 4.0, -3.5), 34), pb=1.0)
    S = street(c, lt, blink=blk); img = fin_street(S)
    return holo(img, S, (-2.4, 5.5, -3.4), pan_big('CHRISTMAS LIGHTS', 'OFF' if not blk else 'ON', None, RED if not blk else GRN, WHT, 'STOPPED' if not blk else 'BLINK', RED if not blk else GRN, 60), (480, 150), k=st / .25, col=RED)

# ------------------------------------------------------------------ s09 midnight: tinsel hand points at Lou
@shot('s09')
def s09(u, lt, Tn):
    to = Wd('s09', 'creaked', 1.7) - .2; th = Wd('s09', 'hand', 3.0) - .2; tp = Wd('s09', 'pointed', 5.2) - .2; tl = Wd('s09', 'sister', 6.3) - .3
    i, st, sd = sub(lt, [0, to, th, tp, tl])
    k = st / sd
    LOU = (-3.4, 0, 1.0)
    dopen = cl((lt - to) / 1.0)
    if i == 0:     # midnight BOOM
        c = cam(k, ((-1.6, 6.5, 4.6), (-2.4, 6.6, -2.8), 28), ((-2.2, 6.6, 3.4), (-2.4, 6.6, -2.8), 22), pb=1.0)
        S = room(c, lt, blink=False); img = fin_room(S)
        img = holo(img, S, (-2.4, 7.4, -2.8), pan_big('MIDNIGHT', '12:00', None, RED, RED, 'NOW', RED, 96), (440, 190), k=st / .2, col=RED)
        return flash(shakexy(img, 12 * math.exp(-st * 6), lt), .6 * cl(1 - st / .2))
    if i == 1:     # door creaks open
        c = cam(k, ((-5.6, 2.5, 6.2), (-6.75, 2.4, -2.6), 38), ((-6.4, 2.5, 3.2), (-6.75, 2.4, -2.6), 28), pb=1.0)
        S = room(c, lt, open_n=3, d25=cl(st / .9) * 1.0, glow=cl(st / .9), blink=False)
        img = fin_room(S, (3.5, .08))
        return flash(img, .3 * cl(1 - st / .15))
    if i == 2:     # tinsel hand reaches out (wide)
        c = cam(k, ((-1.4, 2.9, 8.0), (-4.8, 2.0, -.6), 50), ((-2.2, 2.7, 7.0), (-5.0, 1.9, -.6), 46), pb=1.0)
        S = room(c, lt, open_n=3, d25=1.0, glow=1.0, blink=False)
        who(S, 'lou', LOU, .2, P=REST, eyes='wide'); who(S, 'otto', (-5.0, 0, 1.4), -.2, P=SHOCK, eyes='wide', mouth=.6)
        TW.tinsel_hand(S, (-7.0, 2.2, -2.5), (-4.0, 1.5, .4), lt, cl(st / 1.4), .16)
        img = fin_room(S)
        return holo(img, S, (-6.0, 3.4, -1.5), pan_big('A HAND MADE OF', 'TINSEL', None, YEL, WHT, 'LONG • THIN', YEL, 70), (480, 150), k=st / .3, col=YEL)
    if i == 3:     # close-up of the pointing hand coming at camera
        c = cam(k, ((-3.0, 1.9, 4.6), (-4.0, 1.5, .6), 34), ((-3.4, 1.7, 3.0), (-3.9, 1.5, .6), 28), pb=1.0)
        S = room(c, lt, open_n=3, d25=1.0, glow=1.0, blink=False)
        who(S, 'lou', LOU, .2, P=REST, eyes='wide')
        TW.tinsel_hand(S, (-7.0, 2.2, -2.5), (-3.9, 1.55, .2), lt, 1.0, .1)
        img = fin_room(S, (4.0, .07))
        return chips(img, [('IT POINTS', RED)], k=st / .3)
    c = cuc('lou', LOU, k, -.2, -.05, 1.8, 1.4, pb=1.8)
    S = room(c, lt, open_n=3, d25=1.0, glow=1.0, blink=False)
    who(S, 'lou', LOU, .1, P=gest(st, [(0, REST), (.1, SCARED)]), eyes='wide', mouth=.6)
    img = fin_room(S)
    return holo(img, S, HC('lou', LOU), profile('LOU', 'LITTLE SISTER', YEL, 'L', 'age 5'), (520, 170), k=st / .3, col=YEL)

# ------------------------------------------------------------------ s10 the magic scarf
@shot('s10')
def s10(u, lt, Tn):
    tg = Wd('s10', 'grabbed', .6) - .2; tt = Wd('s10', 'threw', 2.8) - .2; tk = Wd('s10', 'knitted', 3.8) - .2; tw = Wd('s10', 'wrapped', 5.5) - .2
    i, st, sd = sub(lt, [0, tg + .6, tt, tk, tw])
    k = st / sd
    HAND = (-4.1, 1.55, .1)
    SC = '#d83a3a'
    def scarf_in_hand(S, r, kk=1.0):
        q = r['hand_r'] + V(0, -.05, .1)
        for j in range(7):
            S.rs.pbox(q + V(0, -.08 * j * kk, .02 * math.sin(lt * 5 + j)), V(.07, .06, .03), M(SC if j % 2 == 0 else '#f4f0e8', .1), np.eye(3, dtype=np.float32))
    if i == 0:     # Bob's scarf: Otto runs / grabs
        c = cuc('otto', (-5.0, 0, 1.0), k, -.25, -.1, 1.9, 1.5)
        S = room(c, lt, open_n=3, d25=1.0, glow=1.0, blink=False)
        r = who(S, 'otto', (-5.0, 0, 1.0), .1, P=gest(st, [(0, SCARED), (.4, pz(armR=(1.7, .1, 1.7), armL=(.5, .2, .8)))]), eyes='wide', mouth=.5)
        scarf_in_hand(S, r)
        img = fin_room(S)
        return holo(img, S, HC('otto', (-5.0, 0, 1.0)), pan_big("MISTER BOB'S", 'MAGIC SCARF', 'knits itself', RED, WHT, 'GRAB', RED, 44), (480, 150), k=st / .3, col=RED)
    if i == 1:     # throw
        c = cam(k, ((-2.4, 2.6, 6.4), (-5.0, 1.9, .2), 46), ((-3.2, 2.5, 5.8), (-5.0, 1.9, .2), 42), pb=1.0)
        S = room(c, lt, open_n=3, d25=1.0, glow=1.0, blink=False)
        who(S, 'otto', (-5.0, 0, 1.0), -.6, P=gest(st, [(0, pz(armR=(2.2, .1, .4))), (.3, pz(armR=(.3, .1, .2), torso=(.1, 0)))]), eyes='wide', mouth=.6)
        TW.tinsel_hand(S, (-7.0, 2.2, -2.5), HAND, lt, 1.0, .12)
        u2 = ease(cl((lt - (tt - .1)) / .4)) if False else ease(cl(st / .5))
        q = V(-4.9 + (HAND[0] + 4.9) * u2, 2.4 + (HAND[1] - 2.4) * u2 + .5 * math.sin(u2 * 3.14), 1.0 + (HAND[2] - 1.0) * u2)
        for j in range(5): S.rs.pbox(q + V(-.05 * j, .04 * j, 0), V(.07, .05, .03), M(SC if j % 2 == 0 else '#f4f0e8', .1), Ry(lt))
        img = fin_room(S)
        return flash(img, .35 * cl(1 - st / .12))
    if i == 2:     # it knits
        c = cam(k, ((-1.6, 2.6, 7.4), (-4.2, 1.6, .1), 36), ((-2.6, 2.3, 6.2), (-4.2, 1.6, .1), 32), pb=1.0)
        S = room(c, lt, open_n=3, d25=1.0, glow=1.0, blink=False)
        TW.tinsel_hand(S, (-7.0, 2.2, -2.5), HAND, lt, 1.0, .08)
        TW.scarf_wrap(S, (-4.7, 1.62, -.5), (-3.9, 1.5, .2), ease(st / sd), .15, 5)
        img = fin_room(S, (3.6, .07))
        return holo(img, S, (-4.1, 2.3, .1), pan_big('IT KNITS', '...', None, GRN, GRN, 'NEEDLES', GRN, 80), (380, 150), k=st / .25, col=GRN)
    c = cam(k, ((-1.8, 2.8, 7.6), (-4.2, 1.6, .0), 38), ((-2.8, 2.4, 6.4), (-4.2, 1.6, .0), 34), pb=1.0)
    S = room(c, lt, open_n=3, d25=1.0, glow=1.0, blink=False)
    TW.tinsel_hand(S, (-7.0, 2.2, -2.5), HAND, lt, 1.0, .04, False)
    TW.scarf_wrap(S, (-5.5, 1.9, -1.6), (-3.8, 1.5, .3), 1.0, .17, 9)
    # bow on top
    for sx in (-1, 1): S.rs.ell(V(-4.0 + sx * .18, 1.95, .1), V(.17, .08, .1), M('#ffd23a', .3, .3))
    S.rs.ell(V(-4.0, 1.95, .1), V(.07, .07, .07), M('#ffd23a', .3, .3))
    img = fin_room(S)
    return stamp(holo(img, S, (-4.2, 2.6, .1), pan_big('THE HAND IS', 'WRAPPED', 'like a present', GRN, WHT, 'GIFT', GRN, 56), (480, 150), k=st / .25, col=GRN), 'WRAPPED', st, GRN, 1100, 6)

# ------------------------------------------------------------------ s11 slam + tape
@shot('s11')
def s11(u, lt, Tn):
    ts = Wd('s11', 'slammed', 1.0) - .2; tt = Wd('s11', 'taped', 2.2) - .2; td = Wd('s11', 'Done', 4.0) - .2
    i, st, sd = sub(lt, [0, tt, td])
    k = st / sd
    if i == 0:     # Mia slams the door
        c = cam(k, ((-4.6, 2.8, 6.0), (-6.4, 2.2, -1.2), 42), ((-5.6, 2.7, 5.0), (-6.5, 2.2, -1.2), 38), pb=1.0)
        S = room(c, lt, open_n=3, d25=1.0 - ease(cl((st - .5) / .25)), glow=1.0 - cl((st - .5) / .3), blink=False)
        who(S, 'mia', (-6.0, 0, -.6), -.1, P=gest(st, [(0, pz(armR=(1.4, .2, .3))), (.5, pz(armR=(1.6, .2, .1), armL=(1.4, .2, .3), torso=(.1, 0)))]), eyes='wide', mouth=.7)
        img = fin_room(S)
        return flash(shakexy(img, 12 * math.exp(-max(st - .5, 0) * 8) if st > .5 else 0, lt), .5 * cl(1 - (st - .5) / .15) if st > .5 else 0)
    if i == 1:     # taping bows
        c = cuc('otto', (-6.2, 0, -.2), k, -.2, -.05, 1.9, 1.5)
        S = room(c, lt, open_n=3, blink=False)
        n = int(cl(st / sd) * 6 + 1)
        for j in range(n):
            x = -7.3 + j * .24
            for sx in (-1, 1): S.rs.ell(V(x + sx * .09, 2.0 + .1 * (j % 2), -2.55), V(.09, .06, .05), M(XC[j % 6], .3, .3))
            S.rs.ell(V(x, 2.0 + .1 * (j % 2), -2.55), V(.04, .04, .04), M(XC[j % 6], .3, .3))
        who(S, 'otto', (-6.2, 0, -.2), .2, P=pz(armR=(1.9 + .15 * math.sin(lt * 10), .1, .6), armL=(.3, .1, .3)), smile=.3, brow=.4)
        img = fin_room(S)
        return holo(img, S, HC('otto', (-6.2, 0, -.2)), pan_big('SEALED WITH', 'EVERY BOW', None, YEL, WHT, 'TAPE', YEL, 50), (480, 140), k=st / .3, col=YEL)
    c = cam(k, ((-1.0, 3.0, 8.0), (-3.5, 2.4, 0), 50), ((-2.2, 2.8, 6.8), (-4.0, 2.4, 0), 44), pb=1.0)
    S = room(c, lt, open_n=3, blink=True)
    for j in range(7):
        x = -7.3 + j * .24
        for sx in (-1, 1): S.rs.ell(V(x + sx * .09, 2.0 + .1 * (j % 2), -2.55), V(.09, .06, .05), M(XC[j % 6], .3, .3))
    who(S, 'otto', (-4.6, 0, 1.0), .2, P=gest(st, [(0, REST), (.1, CHEER)]), smile=1); who(S, 'mia', (-3.2, 0, 1.0), -.2, P=gest(st, [(0, REST), (.2, CHEER)]), smile=1)
    img = fin_room(S, snow=1)
    return stamp(chips(img, [('DONE', GRN), ('SAFE', GRN)], k=st / .3), 'SAFE', st, GRN, 1090, 5)

# ------------------------------------------------------------------ s12 morning: wrapped gifts, thank you for playing
@shot('s12')
def s12(u, lt, Tn):
    tw = Wd('s12', 'Wrapped', 2.5) - .2; tg = Wd('s12', 'tag', 3.5) - .25
    i, st, sd = sub(lt, [0, tw, tg, tg + 1.5])
    k = st / sd
    if i == 3:
        p = (3.6, 0, 1.4)
        c = cuc('otto', p, k, .3, .1, 1.7, 1.35)
        S = room(c, lt, blink=True); who(S, 'otto', p, -.2, P=gest(st, [(0, REST), (.1, SHOCK)]), eyes='wide', mouth=.5)
        img = fin_room(S)
        return holo(img, S, HT('otto', p), pan_big('OTTO', 'WHO DID THIS?', None, RED, WHT, 'CREEPY', RED, 40), (480, 140), k=st / .3, col=RED)
    if i == 0:
        c = cam(k, ((2.0, 3.0, 9.4), (4.4, 1.4, 0), 48), ((3.2, 2.7, 7.4), (4.8, 1.3, 0), 44), pb=1.0)
        S = room(c, lt, blink=True)
        for j, col in enumerate(('#d84a4a', '#3a7ad8', '#ffd23a')):
            box(S, (4.6 + j * .75, .3, 1.5), (.3, .3, .3), col, .2, R=Ry(j)); box(S, (4.6 + j * .75, .3, 1.5), (.305, .305, .04), '#f4e8c0', .2, R=Ry(j))
        who(S, 'otto', (3.2, 0, 1.6), .6, P=REST, eyes='wide', brow=.4)
        img = fin_room(S, snow=1)
        return chips(holo(img, S, (5.4, 2.2, .6), pan_big('THIS MORNING', 'EVERYTHING BACK', 'under the tree', GRN, WHT, 'ALL', GRN, 40), (500, 150), k=st / .3, col=GRN), [('GLOVE', RED), ('BIKE', CYAN), ('TOY', YEL)], k=st / .3)
    if i == 1:
        c = cam(k, ((4.4, 1.9, 6.2), (5.4, .6, 1.4), 40), ((5.0, 1.5, 4.6), (5.4, .6, 1.4), 34), pb=1.0)
        S = room(c, lt, blink=True)
        box(S, (5.4, .3, 1.4), (.3, .3, .3), '#d84a4a', .2); box(S, (5.4, .3, 1.4), (.305, .305, .04), '#f4e8c0', .2)
        img = fin_room(S, (6.0, .04))
        return tag(img, 360, 360, 'WRAPPED  •  ALL OF THEM', GRN, 24, k=st / .3)
    c = cam(k, ((5.5, 1.4, 4.2), (5.4, .75, 1.7), 30), ((5.5, 1.2, 3.5), (5.4, .75, 1.7), 24), pb=1.0)
    S = room(c, lt, blink=True)
    box(S, (5.4, .3, 1.4), (.3, .3, .3), '#d84a4a', .2); box(S, (5.4, .3, 1.4), (.305, .305, .04), '#f4e8c0', .2)
    box(S, (5.4, .62, 1.72), (.2, .13, .02), '#f4f0e0', .2, R=Rz(.1))
    img = fin_room(S, (3.6, .03))
    def pan(P):
        P.header('TAG', RED, 'GIFT', RED)
        P.text(P.w / 2, 82, 'Thank you', 36, WHT, 'mm', 'black'); P.text(P.w / 2, 128, 'for playing.', 36, RED, 'mm', 'black')
    return holo(img, S, (5.4, 1.5, 1.6), pan, (500, 190), k=st / .25, col=RED)

# ------------------------------------------------------------------ s13 door 26 on Mia's wall
@shot('s13')
def s13(u, lt, Tn):
    td = Wd('s13', 'Door', 1.9) - .2; tm = Wd('s13', 'Mia', 3.2) - .3
    i, st, sd = sub(lt, [0, td - .4, tm])
    k = st / sd
    if i == 1:
        c = cam(k, ((5.9, 2.6, 4.6), (5.2, 2.1, -2.6), 34), ((5.4, 2.4, 3.2), (5.2, 2.1, -2.6), 26), pb=1.0)
        S = street(c, lt, d26=1.0, blink=False); img = fin_street(S, (4.0, .05))
        return holo(img, S, (5.2, 3.9, -2.6), pan_big('DOOR', '26', 'on the wall', PINK, PINK, 'NEW', PINK, 90), (380, 190), k=st / .25, col=PINK)
    if i == 0:
        c = cam(k, ((7.2, 2.8, 8.2), (5.2, 2.3, -3), 44), ((6.0, 2.5, 4.8), (5.2, 2.2, -3), 32), pb=1.0)
        S = street(c, lt, d26=ease(cl((st - .6) / .8)), blink=False)
        img = fin_street(S)
        img = holo(img, S, (5.2, 3.9, -2.6), pan_big('A NEW DOOR', '26', None, PINK, PINK, 'NEW', PINK, 110), (400, 200), k=cl((st - .8) / .25), col=PINK)
        return flash(img, .35 * cl(1 - cl((st - .6) / .15)) * (1 if st > .6 else 0))
    mp = (4.2, 0, -.1)
    c = cuc('mia', mp, k, -.3, -.1, 1.8, 1.45)
    S = street(c, lt, d26=1.0, blink=False)
    who(S, 'mia', mp, .2, P=gest(st, [(0, REST), (.15, SHOCK)]), eyes='wide', mouth=.7)
    img = fin_street(S)
    return holo(img, S, HT('mia', mp), pan_big("MIA'S WALL", 'DOOR 26', None, PINK, WHT, 'UH OH', PINK, 56), (480, 150), k=st / .25, col=PINK)

# ------------------------------------------------------------------ s14 CTA
@shot('s14')
def s14(u, lt, Tn):
    tc = Wd('s14', 'comment', 3.6) - .25
    i, st, sd = sub(lt, [0, 1.8, tc])
    k = st / sd
    p = (-3.0, 0, 1.2)
    if i == 1:
        c = cam(k, ((-4.6, 2.8, 6.4), (-6.75, 2.4, -2.6), 40), ((-6.0, 2.6, 4.4), (-6.75, 2.4, -2.6), 32), pb=1.0)
        S = room(c, lt, open_n=3, glow=.6, blink=False); img = fin_room(S)
        return chips(img, [('TONIGHT', RED), ('YOUR DOOR', YEL)], k=st / .3)
    if i == 0:
        c = cuc('otto', p, k, .2, .05, 1.8, 1.45)
        S = room(c, lt, open_n=3, blink=True)
        who(S, 'otto', p, -.1, P=gest(st, [(0, REST), (.1, pz(armR=(2.7, .3, .5), armL=(.5, .2, .8)))]), talk=True, smile=1)
        img = fin_room(S, snow=1)
        return holo(img, S, HT('otto', p), pan_big('BEFORE YOUR DOOR', 'OPENS TONIGHT', None, YEL, WHT, 'LIKE', YEL, 44), (480, 140), k=st / .3, col=YEL)
    c = cam(k, ((-1.6, 3.0, 7.0), (-3.0, 2.4, 0), 44), ((-2.4, 2.8, 5.6), (-3.0, 2.4, 0), 40), pb=1.0)
    S = room(c, lt, open_n=3, blink=True)
    who(S, 'otto', (-3.0, 0, 1.2), -.1, P=wave(lt) if st < 1.4 else gest(st, [(0, REST), (.1, TALK)]), smile=1, talk=True)
    img = fin_room(S, snow=1)
    def pan(P):
        P.header('COMMENT', YEL, 'YOU DECIDE', YEL)
        P.text(P.w / 2, 80, 'WHAT WOULD YOUR', 22, WHT, 'mm', 'xb'); P.text(P.w / 2, 112, 'CALENDAR TAKE?', 26, YEL, 'mm', 'black')
        P.rr((30, 128, P.w - 30, 168), 10, fill=(255, 255, 255, 12), ol=CYAN + (255,), wd=1.6)
        P.text(46, 148, 'Tell me in the comments' + ('|' if (lt * 2) % 1 < .5 else ''), 16, (200, 220, 255), 'lm', 'semi')
    return holo(img, S, (-3.0, 3.6, 1.2), pan, (520, 200), k=st / .3, col=YEL)


# ------------------------------------------------------------------ transitions + frame
TRANS = {}
_TR = ['whip', 'zoom', 'whipL', 'zoom']
for _i, (_n, _s) in enumerate(ORDER):
    if _i: TRANS[_n] = _TR[_i % 4]
TR_LEN = {'whip': .16, 'whipL': .16, 'zoom': .18}
def at(t):
    i = 0
    for j, (n, s) in enumerate(ORDER):
        if s <= t + 1e-6: i = j
    st = ORDER[i][1]; en = ORDER[i + 1][1] if i + 1 < len(ORDER) else DUR
    return ORDER[i][0], (t - st), en - st
def frame(t):
    CUR[0] = t; CL.CUR_T[0] = t
    n, lt, T_ = at(t)
    CUR_TN[0] = T_
    ROLL[0] = {'s04': .04, 's05': .05, 's06': .06, 's07': .04, 's08': .04, 's09': .07, 's10': .05, 's11': .05, 's12': .04, 's13': .06}.get(n, 0.0) * (1 if int(lt * 1.2) % 2 == 0 else -1)
    img = SH[n](min(lt / T_, 1.0), lt, T_)
    tr = TRANS.get(n)
    if tr and lt < TR_LEN[tr]:
        k = lt / TR_LEN[tr]
        if tr == 'whip': img = whip(img, k, 1)
        elif tr == 'whipL': img = whip(img, k, -1)
        elif tr == 'zoom': img = zoompunch(img, k)
    return img
