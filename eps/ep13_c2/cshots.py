"""Origin Story ep1 — How was YouTube created?  Low-poly faceted 3D (reference: @buildwithmathias look):
night office by a big window, warm key on faces, holographic navy/cyan panels with a light beam, chips row.
Each narration shot sNN is split in 2-4 sub-shots (avg ~1.7 s) with a moving camera."""
import json, math, random, sys, cv2
sys.path.insert(0, '/home/claude/c2e13')
from c2lib import *
import c2lib as CL
import person as PM
import sets_c2 as SX
import town as TW
mug = SX.mug; box = SX.box; XC = TW.XC
import motionlib as ML
from PIL import Image, ImageDraw, ImageFilter

VOICE = '/home/claude/c2e13/voice.wav'
TIM = json.load(open('/home/claude/c2e13/timing.json'))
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
    S = hscene(c, False, ROLL[0], shake); TW.xmas_room(S, lt, cal=False, **kw); return S
def street(c, lt, shake=0.0, **kw):
    S = hscene(c, True, ROLL[0], shake); TW.snow_street(S, lt, **kw); return S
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
    if lt > TITLE_T[2] + .25: img = chips(img, [('CHRISTMAS HORROR', RED), ('EP. 13', YEL)], y=.73, k=(lt - TITLE_T[2] - .25) / .3)
    return img

# ================================================================== ep13 : snowmen
DOOR = (-2.4, 0, -2.7)
WARM = np.array([1.12, 1.0, .86], np.float32)
def PBF(cams, lim, f):
    a, g = cams[0][0], cams[0][1]
    d = math.dist(a, g)
    return 1.0 if d > lim else 1.0 + (lim - d) / lim * 1.25
def run(lst, lt, Tn):
    n = len(lst); i, st, sd = sub(lt, [j * Tn / n for j in range(n)])
    return lst[i](st / sd, st)
def SSH(k, st, cams, prog=0.0, eyes=0.0, who_=(), mine=None, pan=None, pa=None, psz=(480, 150), pc=CYAN, ch=None, gone=0.0, face=None, dof=(11, .06), dawn=0.0, blink=True):
    lt = CUR[0]
    S = street(cam(k, *cams, pb=PBF(cams, 11, 2.1)), lt, blink=blink, prog=prog, eyes=eyes, gone=gone, mine=mine, face=(face if face is not None else (0.0 if prog >= .5 else None)))
    for (nm, pos, yaw, P, kw) in who_: who(S, nm, pos, yaw, P=P, **kw)
    img = fin_street(S, dof)
    if dawn: img = np.clip(img.astype(np.float32) * (1 + .9 * dawn) * (1 + (WARM - 1) * dawn), 0, 255).astype(np.uint8)
    if ch: img = chips(img, ch, k=st / .3)
    if pan: img = holo(img, S, pa, pan, psz, k=st / .3, col=pc)
    return img
def RSH(k, st, cams, prog=0.0, eyes=0.0, who_=(), mine=None, pan=None, pa=None, psz=(480, 150), pc=CYAN, ch=None, dof=(7.5, .07), snow=1):
    lt = CUR[0]
    S = room(cam(k, *cams, pb=PBF(cams, 7.5, 1.7)), lt, blink=False)
    TW.win_snow(S, lt, prog, eyes, mine)
    for (nm, pos, yaw, P, kw) in who_: who(S, nm, pos, yaw, P=P, **kw)
    img = fin_room(S, dof, snow=snow)
    if ch: img = chips(img, ch, k=st / .3)
    if pan: img = holo(img, S, pa, pan, psz, k=st / .3, col=pc)
    return img
WCW = (((0, 3.4, 17.0), (-1, 2.0, -3), 58), ((0, 3.2, 14.0), (-1.5, 2.0, -3), 54))
WC = ((1.5, 3.4, 11.5), (-2.2, 2.6, -3), 48)
WC2 = ((.4, 3.0, 9.0), (-2.3, 2.5, -3), 42)
RW = ((0, 3.2, 8.5), (0, 3.6, -3), 46); RW2 = ((.4, 3.0, 5.6), (0, 3.7, -3), 40)
OT = (-1.2, 0, .8); LO = (1.5, 0, 1.0)
def otto_at(p, yaw=0.0, P=None, **kw): return ('otto', p, yaw, P if P is not None else REST, kw)
def lou_at(p, yaw=0.0, P=None, **kw): return ('lou', p, yaw, P if P is not None else REST, kw)
def pan1(h, big, sub_=None, col=CYAN, right=None, bsz=64): return pan_big(h, big, sub_, col, WHT, right, col, bsz)
PEP = (-9.5, 0, -2.3); BOB = (5.2, 0, -2.3)

@shot('s01')
def s01(u, lt, Tn):
    return run([
        lambda k, st: SSH(k, st, WCW, 0.0, 0.0, (), None, pan1('EVERY HOUSE', '12 SNOWMEN', None, CYAN, 'TOWN', 52), (-2.4, 6.4, -2.0), (520, 150), CYAN, [('IN THIS TOWN', CYAN)]),
        lambda k, st: SSH(k, st, (((-3.9, 2.2, 5.0), (-2.2, 1.6, -1.5), 44), ((-3.0, 2.0, 3.6), (-2.0, 1.5, -1.5), 38)), 0.0, 0.0, (otto_at((-1.6, 0, .0), .3, REST, eyes='sad' if False else 'normal', brow=-.2),), None, pan1("OTTO'S LAWN", 'EMPTY', None, RED, 'NONE', 54), (-2.4, 4.6, -1.0), (460, 150), RED),
    ], lt, Tn)

@shot('s02')
def s02(u, lt, Tn):
    return run([
        lambda k, st: SSH(k, st, (((-7.4, 3.0, 4.6), (-9.0, 2.6, .0), 38), ((-8.0, 3.0, 3.6), (-9.0, 2.6, .0), 32)), 0.0, 0.0, (('pepper', PEP, .1, REST, dict(smile=1)),), None, pan1("MRS. PEPPER'S", 'SCARF', None, RED, 'RED', 58), (-9.4, 4.4, -2.0), (460, 150), RED),
        lambda k, st: SSH(k, st, (((7.8, 3.2, 4.4), (6.2, 2.7, -.8), 38), ((7.2, 3.1, 3.4), (6.2, 2.7, -.8), 32)), 0.0, 0.0, (('bob', BOB, -.1, REST, dict(smile=1)),), None, pan1("MISTER BOB'S", 'TOP HAT', None, YEL, 'BLACK', 58), (5.2, 4.4, -2.0), (460, 150), YEL),
        lambda k, st: RSH(k, st, (RW, RW2), 0.0, 0.0, (), None, pan1('SNOWMEN', 'ALL FACE', 'MY WINDOW', RED, 'WATCHING', 54), (0, 7.0, -2.5), (500, 190), RED),
        lambda k, st: RSH(k, st, (((0, 2.4, 3.0), (0, 2.2, -3), 34), ((0, 2.5, 1.8), (0, 2.3, -3), 28)), 0.0, 0.0, (), None, None, None, (480, 150), RED, [('ALL FACING ME', RED)], (6.0, .05)),
    ], lt, Tn)

@shot('s03')
def s03(u, lt, Tn):
    b0 = SHT['s03']; MX = -2.4
    def build(k, st, cams, pan, pa, bd=1.0, fc=1.0, who_=None, pc=YEL, ch=None):
        return SSH(k, st, cams, 0.0, 0.0, (who_ if who_ is not None else (otto_at((-4.3, 0, .9), .9, gest(st, [(0, REST), (.1, TALKY(st))]), talk=True),)), dict(x=MX, z=-.3, build=bd, face=fc, yaw=.2), pan, pa, (460, 150), pc, ch)
    return run([
        lambda k, st: build(k, st, (((-.4, 2.6, 3.8), (MX, 1.3, -.3), 44), ((-1.0, 2.2, 3.2), (MX, 1.3, -.3), 38)), pan1('STEP 1', '3 BALLS', 'OF SNOW', CYAN, 'BUILD', 58), (MX, 4.6, -.3), ease(cl(k * 1.3)), 0.0),
        lambda k, st: build(k, st, (((-1.6, 3.0, 3.4), (MX, 2.9, -.3), 36), ((-1.9, 2.9, 2.6), (MX, 2.9, -.3), 30)), pan1('STEP 2', '2 COAL EYES', None, YEL, 'DARK', 44), (MX, 5.0, -.3), 1.0, .4),
        lambda k, st: build(k, st, (((-1.0, 2.9, 3.0), (MX, 2.8, -.3), 32), ((-1.5, 2.85, 2.2), (MX, 2.8, -.3), 26)), pan1('STEP 3', '1 CARROT NOSE', None, (255, 140, 40), 'ORANGE', 40), (MX, 5.0, -.3), 1.0, .65),
        lambda k, st: build(k, st, (((-1.9, 2.8, 2.6), (MX, 2.7, -.3), 26), ((-2.2, 2.75, 1.9), (MX, 2.7, -.3), 22)), pan1('PEBBLE', 'SMILE', None, GRN, 'CUTE', 54), (MX, 5.0, -.3), 1.0, 1.0),
        lambda k, st: SSH(k, st, (((-.5, 2.8, 6.8), (-3.3, 2.0, 0), 44), ((-1.0, 2.7, 5.8), (-3.3, 2.0, 0), 40)), 0.0, 0.0, (otto_at((-4.3, 0, .9), .9, gest(st, [(0, REST), (.1, WAVE)]), smile=1, talk=True),), dict(x=MX, z=-.3, yaw=.2), None, None, (460, 150), GRN, [('FINALLY', GRN), ('I FIT IN', YEL)]),
        lambda k, st: SSH(k, st, WCW, 0.0, 0.0, (), dict(x=MX, z=-.3, yaw=.2), pan1('13 SNOWMEN', 'IN TOWN', None, CYAN, 'NOW', 54), (-2.4, 6.2, -2.0), (500, 150)),
    ], lt, Tn)

@shot('s04')
def s04(u, lt, Tn):
    return run([
        lambda k, st: RSH(k, st, (((.6, 6.8, 6.0), (-2.4, 6.6, -2.8), 30), ((-1.4, 6.6, 3.6), (-2.4, 6.6, -2.8), 22)), 0.0, 0.0, (), None, pan1('MIDNIGHT', '12:00', None, RED, 'NOW', 96), (-2.4, 7.5, -2.8), (440, 190), RED, None, (3.5, .07), 0),
        lambda k, st: RSH(k, st, (((.2, 1.7, 5.2), (1.0, 1.3, .9), 36), ((.6, 1.6, 3.8), (1.2, 1.3, .9), 30)), 0.0, 0.0, (lou_at((1.2, 0, .9), -.6, gest(st, [(0, REST), (.1, SCARED)]), eyes='wide', mouth=.4 + .6 * (int(CUR[0] * 7) % 2)),), None, None, None, (480, 150), YEL, [('LOU BARKS', YEL)]),
    ], lt, Tn)

@shot('s05')
def s05(u, lt, Tn):
    return run([
        lambda k, st: RSH(k, st, (((-3.0, 2.8, 4.2), (-.6, 3.0, -3), 44), ((-2.2, 2.8, 3.2), (-.2, 3.0, -3), 38)), .22, 0.0, (otto_at((-1.4, 0, .4), .2, SHOCK, eyes='wide', mouth=.5),), None, None, None, (480, 150), RED, [('SOMETHING MOVED', RED)]),
        lambda k, st: RSH(k, st, (RW, RW2), .22, 0.0, (), None, pan1('EVERY SNOWMAN', 'MOVED', None, RED, '1 STEP', 54), (0, 7.0, -2.5), (500, 150), RED),
        lambda k, st: SSH(k, st, WCW, .22, 0.0, (), None, pan1('ONE STEP', 'CLOSER', None, RED, 'HOUSE', 54), (-2.4, 6.2, -2.0), (480, 150), RED),
        lambda k, st: cuc('otto', OT, k, -.15, .05, 1.6, 1.3) and None or RSH(k, st, (((-1.2, 2.4, 3.2), (-1.2, 2.4, 0), 30), ((-1.2, 2.45, 2.2), (-1.2, 2.4, 0), 24)), .22, 0.0, (otto_at(OT, 0, SHOCK, eyes='wide', mouth=.7),), None, None, None, (480, 150), RED),
    ], lt, Tn)

@shot('s06')
def s06(u, lt, Tn):
    n = lambda st: int(cl(st / 1.4) * 12)
    return run([
        lambda k, st: SSH(k, st, (((5.5, 2.6, 8.0), (-2.5, 1.2, -1.2), 46), ((2.5, 2.4, 6.5), (-3.0, 1.2, -1.8), 40)), .25, 0.0, (), None, pan1('COUNTING', str(max(1, n(st))), 'SNOWMEN', YEL, 'OF 12', 96), (-3.0, 5.2, -1.5), (460, 190), YEL),
        lambda k, st: SSH(k, st, (((-6.5, 3.0, 5.5), (-9.0, 2.5, .8), 38), ((-7.5, 3.0, 4.4), (-9.0, 2.5, .8), 32)), .25, 0.0, (), None, pan1("MRS. PEPPER'S", '#1', None, RED, 'SCARF', 60), (-8.2, 4.0, -1.5), (440, 150), RED),
        lambda k, st: SSH(k, st, (((13.8, 1.6, 4.4), (12.8, 1.3, .8), 38), ((13.4, 1.5, 3.4), (12.8, 1.3, .8), 32)), .25, 0.0, (), None, pan1('THE TINY ONE', 'FROM SCHOOL', None, PINK, 'MINI', 40), (12.6, 3.0, -.1), (480, 150), PINK),
    ], lt, Tn)

@shot('s07')
def s07(u, lt, Tn):
    m = dict(x=-1.6, z=-.9, yaw=math.pi)
    return run([
        lambda k, st: SSH(k, st, (((-1.6, 6.2, 5.0), (-1.6, 0, -1.2), 46), ((-1.6, 5.4, 3.6), (-1.6, 0, -1.2), 40)), .25, 0.0, (), m, pan1('MINE', 'FACES THEM', None, GRN, 'ALONE', 50), (-1.6, 3.8, -1.0), (480, 150), GRN, None, face=None),
        lambda k, st: SSH(k, st, (((-1.2, 1.7, 1.9), (-1.6, 1.6, -.9), 34), ((-1.5, 1.75, 1.0), (-1.6, 1.65, -.9), 28)), .25, 0.0, (), dict(x=-1.6, z=-.9, yaw=.0), None, None, (460, 150), GRN, [('MY SNOWMAN', GRN)]),
    ], lt, Tn)

@shot('s08')
def s08(u, lt, Tn):
    return run([
        lambda k, st: SSH(k, st, WCW, .3 + .15 * k, 0.0, (), None, pan1('ONE A.M.', '1:00', None, RED, 'LATE', 96), (-2.4, 6.4, -2.0), (440, 190), RED, [('CRUNCH', RED)]),
        lambda k, st: SSH(k, st, (((-5.0, .5, 3.0), (-3.6, .4, -1.2), 40), ((-4.2, .5, 1.8), (-3.4, .4, -1.2), 34)), .4 + .1 * k, 0.0, (), None, None, None, (480, 150), RED, [('CRUNCH', RED), ('CRUNCH', YEL)]),
        lambda k, st: RSH(k, st, (RW, RW2), .5 + .1 * k, 0.0, (), None, pan1('SLOW', 'HEAVY STEPS', None, CYAN, 'SNOW', 44), (0, 7.0, -2.5), (500, 150), CYAN),
        lambda k, st: SSH(k, st, WCW, .6 + .1 * k, 0.0, (), None, pan1('12 SHADOWS', 'IN A LINE', None, RED, 'MARCH', 44), (-2.4, 4.6, -1.5), (480, 150), RED),
        lambda k, st: SSH(k, st, (((-2.4, .35, 4.2), (-2.4, .3, -.8), 40), ((-2.4, .3, 3.0), (-2.4, .3, -.8), 34)), .7 + .1 * k, 0.0, (), None, None, None, (480, 150), RED, [('STEP', RED)]),
    ], lt, Tn)

@shot('s09')
def s09(u, lt, Tn):
    return run([
        lambda k, st: SSH(k, st, (((3.0, 2.8, 10.0), (-2.4, 2.0, -2.0), 48), ((.4, 2.4, 7.5), (-2.4, 1.8, -2.0), 42)), .85, k, (), None, pan1('AT THE', 'FENCE', None, RED, 'WAITING', 54), (-2.4, 5.6, -1.5), (460, 150), RED),
        lambda k, st: SSH(k, st, (((-.2, 3.0, 4.6), (-2.77, 2.7, -.6), 30), ((-1.0, 3.0, 3.6), (-2.77, 2.7, -.6), 26)), 1.0, 1.0, (), None, None, None, (480, 150), (255, 140, 40), [('COAL EYES GLOW', (255, 140, 40))], dof=(4.0, .07)),
        lambda k, st: SSH(k, st, (((-2.4, 2.2, 6.5), (-2.4, 2.4, -1.5), 50), ((-2.4, 2.3, 5.0), (-2.4, 2.4, -1.5), 44)), 1.0, 1.0, (), None, pan1('ORANGE', 'EMBERS', None, (255, 140, 40), 'HOT', 54), (-2.4, 4.8, -1.5), (460, 150), (255, 140, 40)),
    ], lt, Tn)

@shot('s10')
def s10(u, lt, Tn):
    def mine(k, st, z0, z1, arms=1.0): return dict(x=-2.4, z=lerp(z0, z1, ease(cl(k))), yaw=0.0, arms=arms, step=CUR[0], eyes=0.0)
    return run([
        lambda k, st: SSH(k, st, (((-4.6, 1.8, 4.0), (-2.4, 1.4, -.9), 42), ((-3.6, 1.8, 2.8), (-2.4, 1.4, -.9), 36)), 1.0, 1.0, (), mine(k, st, .6, -1.9, .3), pan1('MY SNOWMAN', 'WALKS', None, GRN, 'ALIVE', 54), (-2.4, 4.4, -1.3), (460, 150), GRN),
        lambda k, st: SSH(k, st, (((-2.4, 1.4, 2.4), (-2.4, 1.5, -2.2), 40), ((-2.4, 1.5, 1.0), (-2.4, 1.5, -2.2), 34)), 1.0, 1.0, (), mine(1, st, -1.9, -1.9, 1.0), None, None, (460, 150), GRN, [('ARMS WIDE', GRN)]),
        lambda k, st: SSH(k, st, (((-5.5, 3.2, 3.5), (-2.4, 2.6, -1.9), 42), ((-5.0, 3.0, 2.8), (-2.4, 2.6, -1.9), 38)), 1.0, 1.0, (), mine(1, st, -1.9, -1.9, 1.0), pan1('LIKE A', 'GUARD', None, GRN, 'DOOR', 54), (-2.4, 4.6, -1.9), (460, 150), GRN),
    ], lt, Tn)

@shot('s11')
def s11(u, lt, Tn):
    m = dict(x=-2.4, z=-1.9, yaw=0.0, arms=1.0)
    return run([
        lambda k, st: SSH(k, st, (((-2.4, 1.0, 5.5), (-2.4, 1.6, -2.0), 52), ((-2.4, 1.2, 3.6), (-2.4, 1.6, -2.0), 44)), 1.0, 1.0, (), m, pan1('KNOCK', 'KNOCK', None, RED, 'SOFT', 70), (-2.4, 4.8, -1.5), (440, 170), RED),
        lambda k, st: RSH(k, st, (RW, RW2), 1.0, 1.0, (otto_at((-1.4, 0, 1.2), .4, SCARED, eyes='wide', mouth=.2), lou_at((1.2, 0, 1.4), -.5, SCARED, eyes='wide')), None, pan1('COLD', 'PATIENT', None, CYAN, 'ALL NIGHT', 44), (0, 7.0, -2.5), (500, 150), CYAN),
        lambda k, st: SSH(k, st, (((-4.6, 3.0, 3.0), (-2.4, 2.4, -1.9), 38), ((-4.0, 2.9, 2.2), (-2.4, 2.4, -1.9), 32)), 1.0, 1.0, (), m, None, None, (460, 150), RED, [('LIKE THEY HAVE ALL NIGHT', RED)]),
        lambda k, st: RSH(k, st, (((-1.2, 2.6, 3.4), (-1.4, 2.5, 1.0), 30), ((-1.2, 2.55, 2.4), (-1.4, 2.5, 1.0), 24)), 1.0, 1.0, (otto_at((-1.4, 0, 1.0), .2, SCARED, eyes='wide', mouth=.1),), None, None, None, (480, 150), RED),
    ], lt, Tn)

@shot('s12')
def s12(u, lt, Tn):
    return run([
        lambda k, st: RSH(k, st, (((-.4, 1.0, 4.4), (.6, .6, .8), 36), ((-.2, .9, 3.4), (.6, .6, .8), 30)), 1.0, 1.0, (lou_at((.8, 0, .8), -.3, pz(armL=(1.2, .4, 1.8), armR=(1.2, .4, 1.8), head=(.35, 0, 0), torso=(.5, 0)), eyes='wide'),), None, pan1('LOU HIDES', 'UNDER THE BED', None, YEL, 'SCARED', 36), (.8, 2.8, .8), (500, 150), YEL),
        lambda k, st: RSH(k, st, (((-1.4, 2.4, 3.0), (-1.4, 2.4, 0), 28), ((-1.4, 2.45, 2.0), (-1.4, 2.4, 0), 22)), 1.0, 1.0, (otto_at((-1.4, 0, .9), 0, SCARED, eyes='wide', mouth=0.0),), None, None, None, (480, 150), CYAN, [('I HOLD MY BREATH', CYAN)]),
        lambda k, st: SSH(k, st, WCW, 1.0, 1.0, (), dict(x=-2.4, z=-1.9, arms=1.0), pan1('...', 'SILENCE', None, CYAN, 'QUIET', 60), (-2.4, 6.4, -2.0), (460, 150)),
    ], lt, Tn)

@shot('s13')
def s13(u, lt, Tn):
    m = dict(x=-2.4, z=-1.9, melt=.9, arms=.0)
    G = lambda k, st, cams, pan=None, pa=None, ch=None, pc=CYAN, mm=m, who_=(): SSH(k, st, cams, 1.0, 0.0, who_, mm, pan, pa, (460, 150), pc, ch, gone=1.0, dof=(9, .05), dawn=.9)
    return run([
        lambda k, st: G(k, st, (((-2.4, 1.6, 5.6), (-2.4, 1.2, -2.4), 50), ((-2.4, 1.7, 4.4), (-2.4, 1.2, -2.4), 44)), None, None, [('SUNRISE', YEL)], YEL, dict(x=-2.4, z=-1.9, melt=.0, arms=.0), (otto_at((-2.4, 0, -2.0), math.pi, REST, brow=.3),)),
        lambda k, st: G(k, st, (((-.5, 2.6, 4.6), (-2.4, .2, -1.2), 44), ((-1.4, 2.4, 3.6), (-2.4, .2, -1.2), 38)), pan1('12 PUDDLES', '12', None, CYAN, 'ONLY', 90), (-2.4, 3.2, -1.2), None, CYAN),
        lambda k, st: G(k, st, (((-3.0, 2.6, 3.6), (-4.8, .3, -.6), 40), ((-3.6, 2.4, 3.0), (-4.8, .3, -.6), 34)), pan1('A SCARF', 'LEFT', None, RED, 'RED', 54), (-4.8, 2.6, -.6), None, RED),
        lambda k, st: G(k, st, (((.8, 2.6, 3.6), (-1.3, .3, -.5), 40), ((.2, 2.4, 3.0), (-1.3, .3, -.5), 34)), pan1('A TOP HAT', 'LEFT', None, YEL, 'BLACK', 54), (-1.3, 2.6, -.5), None, YEL),
        lambda k, st: G(k, st, (((-1.6, .9, 1.0), (-2.4, .25, -1.9), 36), ((-2.0, .7, .2), (-2.4, .25, -1.9), 28)), None, None, [('MINE: STILL SMILING', GRN)], GRN, dict(x=-2.4, z=-1.9, melt=1.0, arms=.0)),
    ], lt, Tn)

@shot('s14')
def s14(u, lt, Tn):
    m = dict(x=-2.4, z=-1.9, melt=1.0)
    return run([
        lambda k, st: SSH(k, st, (((-2.4, 1.2, 2.6), (-2.4, .3, -1.9), 38), ((-2.4, .8, 1.6), (-2.4, .3, -1.9), 30)), 1.0, 0.0, (), m, pan1('HE STOOD GUARD', 'ALL NIGHT', None, GRN, 'HERO', 40), (-2.4, 3.2, -1.9), (500, 150), GRN, gone=1.0, dof=(7, .06), dawn=.9),
        lambda k, st: SSH(k, st, (((-3.6, 1.8, 3.8), (-2.4, 1.4, -2.0), 44), ((-3.0, 1.8, 2.8), (-2.4, 1.4, -2.0), 38)), 1.0, 0.0, (otto_at((-2.6, 0, .6), -.2, REST, smile=1, talk=True),), m, None, None, (460, 150), GRN, [('THE SUN TOOK HIM', RED)], gone=1.0, dawn=.9),
        lambda k, st: SSH(k, st, (((5.0, 6.0, 9.0), (-2.4, 1.0, -1.9), 40), ((2.0, 5.0, 7.0), (-2.4, .6, -1.9), 36)), 1.0, 0.0, (), m, pan1('BETWEEN', 'THEM AND US', None, CYAN, 'GUARD', 40), (-2.4, 3.6, -1.9), (500, 150), CYAN, gone=1.0, dawn=.9),
    ], lt, Tn)

@shot('s15')
def s15(u, lt, Tn):
    m = dict(x=-2.4, z=-1.9, melt=1.0)
    return run([
        lambda k, st: SSH(k, st, (((-7.0, 1.9, 3.2), (-9.3, 1.6, -1.9), 42), ((-7.8, 1.9, 2.0), (-9.4, 1.6, -1.9), 34)), 1.0, 0.0, (('pepper', (-9.4, 0, -2.0), .3, gest(st, [(0, REST), (.1, WAVE)]), dict(smile=1, talk=True)),), m, None, None, (460, 150), YEL, [('NICE SNOWMAN', YEL)], gone=1.0, dawn=.9),
        lambda k, st: SSH(k, st, (((-9.0, 2.0, 1.2), (-9.4, 1.7, -2.0), 34), ((-9.3, 2.0, .3), (-9.4, 1.7, -2.0), 28)), 1.0, 0.0, (('pepper', (-9.4, 0, -2.0), .1, REST, dict(smile=1, talk=True)),), m, pan1('MRS. PEPPER', 'WAVES', None, RED, 'PORCH', 54), (-9.4, 4.6, -1.8), (460, 150), RED, gone=1.0, dawn=.9),
    ], lt, Tn)

@shot('s16')
def s16(u, lt, Tn):
    m = dict(x=-2.4, z=-1.9, melt=1.0)
    return run([
        lambda k, st: SSH(k, st, (((-8.6, 2.6, 2.8), (-9.4, 2.4, -2.0), 32), ((-9.0, 2.6, 1.6), (-9.4, 2.4, -2.0), 26)), 1.0, 0.0, (('pepper', (-9.4, 0, -2.0), .1, gest(st, [(0, REST), (.1, SHOCK)]), dict(eyes='wide', mouth=.4)),), m, None, None, (460, 150), RED, [('WAIT...', RED)], gone=1.0, dawn=.9, dof=(6, .06)),
        lambda k, st: SSH(k, st, (((-5.5, 2.6, 5.0), (-9.0, .3, .6), 42), ((-6.5, 2.2, 3.4), (-9.0, .2, .6), 34)), 1.0, 0.0, (), m, pan1('WHERE IS', 'MINE?', None, RED, 'GONE', 70), (-9.0, 3.4, .6), (460, 180), RED, gone=1.0, dawn=.9),
    ], lt, Tn)

@shot('s17')
def s17(u, lt, Tn):
    m = dict(x=-1.4, z=-.4, build=1.0, yaw=.3)
    def cta(P):
        P.header('COMMENT', YEL, 'YOU DECIDE', YEL)
        P.text(P.w / 2, 80, 'WOULD YOU BUILD', 22, WHT, 'mm', 'xb'); P.text(P.w / 2, 112, 'ANOTHER ONE?', 26, YEL, 'mm', 'black')
        P.rr((30, 128, P.w - 30, 168), 10, fill=(255, 255, 255, 12), ol=CYAN + (255,), wd=1.6)
        P.text(46, 148, 'Tell me in the comments' + ('|' if (CUR[0] * 2) % 1 < .5 else ''), 16, (200, 220, 255), 'lm', 'semi')
    return run([
        lambda k, st: SSH(k, st, (((-3.4, 2.0, 4.8), (-1.6, 1.4, -.4), 44), ((-2.6, 1.9, 3.8), (-1.6, 1.4, -.4), 38)), 0.0, 0.0, (otto_at((-2.3, 0, .8), .2, gest(st, [(0, REST), (.1, TALKY(st))]), talk=True, smile=1),), m, None, None, (460, 150), GRN, [('TONIGHT', RED), ('ANOTHER ONE', YEL)]),
        lambda k, st: SSH(k, st, (((-.4, 1.6, 3.4), (-1.4, 1.5, -.4), 34), ((-.8, 1.7, 2.4), (-1.4, 1.5, -.4), 28)), 0.0, 0.0, (), m, None, None, (460, 150), RED, [('IT WATCHES', RED)]),
        lambda k, st: SSH(k, st, (((-3.0, 2.0, 5.2), (-2.0, 1.8, 0), 42), ((-2.4, 1.9, 4.2), (-2.2, 1.8, 0), 36)), 0.0, 0.0, (otto_at((-2.2, 0, .6), 0, gest(st, [(0, REST), (.1, WAVE)]), talk=True, smile=1),), m, cta, (-2.2, 4.4, .6), (520, 200), YEL),
        lambda k, st: SSH(k, st, WCW, 0.0, 0.0, (otto_at((-2.2, 0, .8), 0, gest(st, [(0, REST), (.1, WAVE)]), talk=True, smile=1),), m, cta, (-2.2, 4.6, .6), (520, 200), YEL),
    ], lt, Tn)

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
    ROLL[0] = {'s04': .04, 's05': .05, 's06': .05, 's07': .04, 's08': .06, 's09': .06, 's10': .05, 's11': .07, 's12': .05, 's14': .03}.get(n, 0.0) * (1 if int(lt * 1.2) % 2 == 0 else -1)
    img = SH[n](min(lt / T_, 1.0), lt, T_)
    tr = TRANS.get(n)
    if tr and lt < TR_LEN[tr]:
        k = lt / TR_LEN[tr]
        if tr == 'whip': img = whip(img, k, 1)
        elif tr == 'whipL': img = whip(img, k, -1)
        elif tr == 'zoom': img = zoompunch(img, k)
    return img
