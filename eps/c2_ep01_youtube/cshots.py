"""Origin Story ep1 — How was YouTube created? Low-poly blocky 3D, night office, holographic panels."""
import json, math, random, sys, cv2
sys.path.insert(0, '/home/claude/c2e1')
from c2lib import *
import motionlib as ML
from PIL import Image, ImageDraw, ImageFilter

VOICE = '/home/claude/c2e1/voice.wav'
TIM = json.load(open('/home/claude/c2e1/timing.json'))
SHT = TIM['shots']; DUR = TIM['dur']; WORDS = TIM['words']; TT = TIM['title']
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
def cam(u, *keys):
    """eased path through camera keys (pos, tgt, fov) + subtle handheld float"""
    n = len(keys) - 1
    if n == 0: p, g, f = keys[0]
    else:
        x = cl(u, 0, .99999) * n; i = int(x); k = ease(x - i) if n > 1 else ease(x)
        a, b = keys[i], keys[i + 1]
        p = tuple(lerp(a[0][j], b[0][j], k) for j in range(3)); g = tuple(lerp(a[1][j], b[1][j], k) for j in range(3)); f = lerp(a[2], b[2], k)
    t = CUR[0]
    p = (p[0] + .03 * math.sin(t * .9), p[1] + .02 * math.sin(t * 1.3), p[2])
    return (p, g, f)
FOUND = dict(chad=(-1.5, 0, .4), steve=(0, 0, .8), jawed=(1.5, 0, .4))
SPEAK = {}
def guy(S, nm, pos=None, yaw=None, P=None, talk=False, ph=0.0, **kw):
    pos = pos or FOUND[nm]
    if yaw is None: yaw = {'chad': .3, 'steve': 0.0, 'jawed': -.3}.get(nm, 0.0)
    base = padd(P if P is not None else REST, idle(CUR[0], ph))
    mo = kw.pop('mouth', None)
    if mo is None: mo = mouth(1.2) if talk else 0.0
    bl = kw.pop('blink', None)
    if bl is None: bl = blink(sum(map(ord, nm)))
    return blocky(S, nm, pos, yaw, base, mouth=mo, blink=bl, **kw)
def head_pt(nm, pos=None, up=3.0):
    p = pos or FOUND[nm]; return (p[0], p[1] + up, p[2])
def done(S, gfn=None, dof=(8.0, .08)):
    img = out(S, gfn or floor_office(), dof=dof)
    return sat(img, 1.12)
def scene(c, env=None, roll=0.0, shake=0.0):
    return sc(c, env or NIGHT, roll=roll, shake=shake, lt=CUR[0])

# ---- 2D panel contents
RED = (255, 70, 90); PINK = (255, 90, 160); GRN = (90, 230, 120); YEL = (255, 215, 60); WHT = (255, 255, 255)
def heart(d, cx, cy, r, col):
    d.ellipse((cx - r, cy - r * .9, cx, cy + r * .1), fill=col); d.ellipse((cx, cy - r * .9, cx + r, cy + r * .1), fill=col)
    d.polygon([(cx - r * .97, cy - r * .25), (cx + r * .97, cy - r * .25), (cx, cy + r * 1.05)], fill=col)
def playbtn(d, cx, cy, w, col=(255, 40, 50)):
    h = w * .7
    d.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), int(h * .28), fill=col + (255,))
    d.polygon([(cx - w * .12, cy - h * .25), (cx - w * .12, cy + h * .25), (cx + w * .2, cy)], fill=(255, 255, 255, 255))
def P_text(lines, cols=None, szs=None, icon=None):
    def f(d, w, h, pan):
        n = len(lines); y0 = h / 2 - (n - 1) * 30 + (25 if icon else 0)
        if icon: icon(d, w, h)
        for i, l in enumerate(lines):
            sz = (szs or [44] * n)[i]; col = (cols or [WHT] * n)[i]
            ctext(d, (w / 2, y0 + i * 60), l, sz, col + (255,))
    return f
def P_counter(label, val, col=WHT, sub=None, lc=CYAN):
    def f(d, w, h, pan):
        ctext(d, (w / 2, 45), label, 26, lc + (255,))
        ctext(d, (w / 2, h / 2 + 15), val, 74 if len(val) < 9 else 52, col + (255,))
        if sub: ctext(d, (w / 2, h - 38), sub, 24, (200, 220, 255, 255))
    return f
def P_wave(d, w, h, pan, t, amp=1.0, y=None, col=CYAN):
    y = y or h / 2; n = 28
    for i in range(n):
        a = (.25 + .75 * abs(math.sin(t * 9 + i * 1.7) * math.sin(t * 3.3 + i * .6))) * amp
        x = 30 + i * (w - 60) / n
        d.rectangle((x, y - a * h * .22, x + 6, y + a * h * .22), fill=col + (255,))

# ------------------------------------------------------------------ s00 title
@shot('s00')
def s00(u, lt, Tn):
    c = cam(u, ((0, 3.4, 13.0), (0, 3.0, -8), 50), ((0, 2.6, 7.5), (0, 2.4, -8), 40))
    S = scene(c)
    office(S, lt)
    for nm in FOUND: guy(S, nm, P=pz(head=(-.25, 0, 0)), look=(0, 1))
    img = done(S, dof=(14.0, .15))
    img = (img.astype(np.float32) * .55).astype(np.uint8)
    # big title: slam in with overshoot, bass hit at .25
    k = lt / .28
    s = 2.4 - 1.4 * back(k) if k < 1 else 1.0 + .03 * math.sin(lt * 6)
    sh = 10 * math.exp(-max(0, lt - .28) * 9) if lt > .28 else 0
    pil = Image.fromarray(img).convert('RGBA'); lay = Image.new('RGBA', pil.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    lines = [('HOW WAS', WHT, 84), ('YOUTUBE', (255, 50, 60), 116), ('CREATED?', WHT, 84)]
    cy = 600
    for i, (txt, col, sz) in enumerate(lines):
        fz = int(sz * s); f = font(fz)
        y = cy + (i - 1) * 118 * s + math.sin(lt * 50 + i) * sh
        x = 360 + math.cos(lt * 47 + i) * sh
        d.text((x + 6, y + 10), txt, font=f, fill=(0, 0, 0, 170), anchor='mm', stroke_width=max(6, fz // 11), stroke_fill=(0, 0, 0, 170))
        d.text((x, y), txt, font=f, fill=col + (255,), anchor='mm', stroke_width=max(6, fz // 11), stroke_fill=(10, 14, 40, 255))
    gl = lay.filter(ImageFilter.GaussianBlur(14))
    ga = np.array(gl).astype(np.float32); ga[..., :3] = np.array(CYAN, np.float32); ga[..., 3] *= .6
    pil = Image.alpha_composite(pil, Image.fromarray(ga.astype(np.uint8)))
    pil = Image.alpha_composite(pil, lay)
    img = np.array(pil.convert('RGB'))
    if lt < .12: img = (img.astype(np.float32) * (lt / .12)).astype(np.uint8)
    if .28 < lt < .4: img = np.clip(img.astype(np.float32) + 160 * (1 - (lt - .28) / .12), 0, 255).astype(np.uint8)
    img = chips(img, [('ORIGIN STORY', CYAN), ('EP. 1', YEL)], y=.74)
    return img

# ------------------------------------------------------------------ s01 hook: dating app -> flopped
@shot('s01')
def s01(u, lt, Tn):
    c = cam(u, ((0.6, 2.4, 9.0), (0, 2.6, 0), 40), ((-.4, 2.1, 7.2), (0, 2.5, 0), 38))
    S = scene(c, shake=.04 if lt > Wd('s01', 'flopped', 4.3) else 0)
    office(S, lt)
    tf = Wd('s01', 'flopped', 4.3)
    flop = lt > tf
    guy(S, 'chad', P=SLUMP if flop else pz(armR=(1.0, .2, 1.0)), eyes='normal')
    guy(S, 'steve', P=FACEPALM if flop else CHEER, smile=0 if flop else 1)
    guy(S, 'jawed', P=SHRUG if flop else pz(armL=(1.0, .2, 1.0)), brow=-.5 if flop else .3)
    img = done(S)
    def pan(d, w, h, p):
        playbtn(d, w * .3, h * .45, 120)
        heart(d, int(w * .68), int(h * .4), 50, PINK + (255,))
        ctext(d, (w / 2, h - 50), 'DATING APP?', 38, WHT + (255,))
    img = holo(img, S, head_pt('steve', up=3.2), pan, (430, 270), k=(lt - .2) / .35)
    if flop:
        k = (lt - tf) / .18
        pil = Image.fromarray(img).convert('RGBA'); lay = Image.new('RGBA', pil.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        s = 2 - back(k); f = font(int(92 * s))
        d.text((360, 470), 'FLOPPED', font=f, fill=RED + (255,), anchor='mm', stroke_width=8, stroke_fill=(30, 0, 10, 255))
        lay = lay.rotate(-9, center=(360, 470))
        img = np.array(Image.alpha_composite(pil, lay).convert('RGB'))
    return img

# ------------------------------------------------------------------ s02 meet the founders
ROLE = dict(chad=('CHAD', 'DESIGNER', PINK), steve=('STEVE', 'CODER', GRN), jawed=('JAWED', 'SYSTEMS NERD', YEL))
@shot('s02')
def s02(u, lt, Tn):
    tc, ts, tj = Wd('s02', 'chad', 2.0), Wd('s02', 'steve', 3.8), Wd('s02', 'jawed', 5.6)
    who = 'pay' if lt < tc - .1 else ('chad' if lt < ts - .1 else ('steve' if lt < tj - .1 else 'jawed'))
    if who == 'pay':
        c = cam(lt / max(tc, .1), ((0, 2.5, 10.5), (0, 2.0, 0), 42), ((0, 2.3, 9.2), (0, 2.0, 0), 40))
    else:
        p = FOUND[who]; t0 = {'chad': tc, 'steve': ts, 'jawed': tj}[who]; t1 = {'chad': ts, 'steve': tj, 'jawed': Tn}[who]
        k = (lt - t0) / max(t1 - t0, .1)
        side = {'chad': -.9, 'steve': .7, 'jawed': .9}[who]
        c = cam(k, ((p[0] + side, 2.6, p[2] + 5.2), (p[0], 2.5, p[2]), 36), ((p[0] + side * .3, 2.5, p[2] + 4.3), (p[0], 2.55, p[2]), 34))
    S = scene(c)
    office(S, lt)
    for nm in FOUND:
        t0 = {'chad': tc, 'steve': ts, 'jawed': tj}[nm]
        if lt > t0 - .1 and lt < t0 + 1.2: P = wave(lt)
        elif who == 'pay': P = pz(armL=(.3, .1, 1.4), armR=(.3, .1, 1.4))
        else: P = REST
        guy(S, nm, P=P, smile=.8 if lt > t0 else .2, ph={'chad': 0, 'steve': 1, 'jawed': 2}[nm])
    img = done(S)
    if who == 'pay':
        img = holo(img, S, (0, 3.2, .8), P_text(['3 EX-PAYPAL', 'GUYS'], [CYAN, WHT], [44, 44]), (420, 200), k=(lt - .15) / .35)
        img = chips(img, [('2005', CYAN)])
    else:
        n, r, col = ROLE[who]; t0 = {'chad': tc, 'steve': ts, 'jawed': tj}[who]
        def pan(d, w, h, p):
            ctext(d, (w / 2, 62), n, 58, WHT + (255,)); ctext(d, (w / 2, 140), r, 34, col + (255,))
        img = holo(img, S, head_pt(who, up=3.15), pan, (380, 200), k=(lt - t0 + .05) / .3)
        img = chips(img, [('EX-PAYPAL', CYAN), ('2005', YEL)])
    return img

# ------------------------------------------------------------------ s03 pizzeria
def pizzeria_ext(S, lt):
    # building facade facing +z at z=-4
    S.rs.box(V(0, 4.5, -4.5), V(5.5, 4.5, .5), M('#4a2f3a'))
    S.rs.box(V(0, 9.1, -4.4), V(5.7, .15, .6), M('#2a1a22'))
    # shop window downstairs (warm)
    S.rs.box(V(-1.2, 1.5, -3.98), V(2.4, 1.1, .03), M('#ffcf7a', .2, 1.1))
    S.rs.box(V(2.8, 1.3, -3.98), V(.7, 1.3, .03), M('#3a2026'))
    # striped awning
    for i in range(10):
        S.rs.box(V(-3.4 + i * .76, 3.05, -3.6), V(.38, .08, .55), M('#e8322f' if i % 2 == 0 else '#f6f0e4', .2), Rx(-.35))
    # neon sign
    S.box(V(0, 3.9, -3.9), V(2.0, .45, .06), None, '#ffffff', tex=world.img_tex,
          tp={'img': np.asarray(world.textimg(['PIZZA'], size=(512, 128), bg='#2a0a12', fg='#ff4a6a', border='#ff4a6a', fs=96).convert('RGBA'), np.float32) / 255}, emissive=1.0 + .25 * (math.sin(lt * 11) > .7))
    # upstairs office windows (cyan glow) with blocky silhouettes
    for x in (-2.6, 0, 2.6):
        S.rs.box(V(x, 6.2, -3.98), V(1.0, 1.2, .03), M('#5ad8ff', .2, .9))
        S.rs.box(V(x, 6.2, -3.94), V(1.08, .06, .05), M('#1a1018'))
    # street + lamp
    lamp_post(S, 4.6, -1.0, 1.0, 4.2)
def street_g(): return plaza_fn('#262a44', '#22263e', '#262a44', ext=1000, size=1.6)
@shot('s03')
def s03(u, lt, Tn):
    tdiet = Wd('s03', 'diet', 2.0) - .25
    if lt < tdiet:
        k = lt / tdiet
        c = cam(k, ((0, 1.4, 15.5), (0, 3.6, -4), 52), ((1.0, 2.6, 12.5), (0, 5.2, -4), 50))
        S = scene(c); S.L.sun_col = S.L.sun_col * .6
        plate(S, 'city', (0, 9, -20), 16, 16 * 1.28, k=1.0)
        pizzeria_ext(S, lt)
        img = done(S, street_g(), dof=(10.0, .1))
        img = holo(img, S, (0, 7.6, -3.9), P_text(['OFFICE'], [CYAN], [40]), (300, 110), k=(lt - .3) / .3, dy=-20)
        img = holo(img, S, (0, 2.8, -3.8), P_text(['PIZZERIA'], [(255, 120, 80)], [36]), (300, 100), k=(lt - .9) / .3, dy=60, beam=False)
        return img
    k = (lt - tdiet) / max(Tn - tdiet, .1)
    c = cam(k, ((2.4, 2.7, 6.6), (1.4, 2.2, 0), 44), ((1.2, 2.6, 6.0), (1.3, 2.3, 0), 42))
    S = scene(c)
    office(S, lt, pizza=True)
    chew = abs(math.sin(lt * 9))
    guy(S, 'steve', (.3, 0, .2), .4, P=pz(armR=(1.6, .1, 2.0), head=(.0, .2, 0)), mouth=.25 + .35 * chew)
    guy(S, 'jawed', (2.6, 0, .4), -.5, P=pz(armL=(1.6, .1, 2.0)), mouth=.2 + .4 * abs(math.sin(lt * 8 + 1)))
    # pizza slices in hands (approx near head)
    for p in ((.55, 2.45, .65), (2.35, 2.45, .85)):
        S.rs.box(V(*p), V(.2, .02, .14), M('#f0b040', .2), Rz(.3) @ Ry(.5))
        S.rs.box(V(p[0], p[1] + .025, p[2]), V(.17, .01, .11), M('#e04030', .2), Rz(.3) @ Ry(.5))
    img = done(S)
    img = holo(img, S, (1.9, 2.2, -1.2), P_text(['DIET:', '100% PIZZA'], [WHT, (255, 140, 60)], [34, 44]), (360, 170), k=(lt - tdiet - .1) / .3)
    return img

# ------------------------------------------------------------------ s04 Tune In, Hook Up
@shot('s04')
def s04(u, lt, Tn):
    c = cam(u, ((-.8, 2.3, 8.6), (0, 2.6, 0), 40), ((.5, 2.6, 7.4), (0, 2.8, 0), 38))
    S = scene(c)
    office(S, lt)
    tu = Wd('s04', 'upload', 2.5)
    guy(S, 'chad', P=talkp(lt), talk=True)
    guy(S, 'steve', P=CHEER if lt > tu else pz(armL=(.8, .3, 1.2)), smile=1)
    guy(S, 'jawed', P=THINK, look=(-.5, .5))
    img = done(S)
    def pan(d, w, h, p):
        heart(d, w / 2, 70, 42, PINK + (255,))
        ctext(d, (w / 2, 150), 'TUNE IN,', 46, WHT + (255,)); ctext(d, (w / 2, 205), 'HOOK UP', 46, PINK + (255,))
        if lt > tu:
            ctext(d, (w / 2, 262), 'UPLOAD VIDEO  =  FIND LOVE', 22, CYAN + (255,))
    img = holo(img, S, head_pt('steve', up=3.2), pan, (440, 300), k=(lt - .1) / .35)
    if lt > tu: img = chips(img, [('DATING SITE', PINK), ('VIDEO', CYAN)])
    return img

# ------------------------------------------------------------------ s05 Valentine's launch
@shot('s05')
def s05(u, lt, Tn):
    tr, ta, te = Wd('s05', 'romantic', 1.6), Wd('s05', 'ambitious', 2.4), Wd('s05', 'empty', 3.3)
    c = cam(u, ((0, 2.8, 10.0), (0, 2.6, 0), 44), ((0, 2.4, 8.2), (0, 2.5, 0), 40))
    S = scene(c)
    office(S, lt)
    empty = lt > te
    guy(S, 'chad', P=SHRUG if empty else wave(lt), smile=0 if empty else 1)
    guy(S, 'steve', P=pz(armL=(1.2, .2, 1.4), armR=(1.2, .2, 1.4)) if not empty else SLUMP, smile=0 if empty else 1)
    guy(S, 'jawed', P=CHEER if not empty else SHRUG, smile=0 if empty else .8)
    # heart confetti before "empty"
    if not empty:
        rng = random.Random(4)
        for i in range(40):
            x = rng.uniform(-4, 4); y = 6 - ((lt * 1.6 + rng.uniform(0, 6)) % 6); z = rng.uniform(-1, 2)
            S.rs.box(V(x, y, z), V(.08, .08, .02), M('#ff5a9a', .3, .8), Rz(lt * 3 + i) @ Ry(i))
    img = done(S)
    def pan(d, w, h, p):
        ctext(d, (w / 2, 45), 'LAUNCH DAY', 26, CYAN + (255,))
        heart(d, w / 2 - 95, 120, 30, PINK + (255,))
        ctext(d, (w / 2 + 30, 115), 'FEB 14', 56, WHT + (255,))
        ctext(d, (w / 2, 190), '2005', 34, (200, 220, 255, 255))
    img = holo(img, S, head_pt('steve', up=3.2), pan, (380, 230), k=(lt - .1) / .35)
    it = [(n, col) for n, col, t_ in (('ROMANTIC', PINK, tr), ('AMBITIOUS', YEL, ta), ('EMPTY', RED, te)) if lt > t_]
    if it: img = chips(img, it)
    return img

# ------------------------------------------------------------------ s06 zero users + Craigslist $20
@shot('s06')
def s06(u, lt, Tn):
    tc = Wd('s06', 'offered', 1.5) - .1
    if lt < tc:
        c = cam(lt / tc, ((-2.2, 2.0, 2.0), (-2.2, 1.5, -1.7), 40), ((-2.2, 1.8, 1.3), (-2.2, 1.55, -1.7), 36))
    else:
        c = cam((lt - tc) / (Tn - tc), ((1.6, 2.6, 7.0), (0, 2.6, 0), 40), ((-.8, 2.4, 6.6), (0, 2.7, 0), 38))
    S = scene(c)
    office(S, lt)
    guy(S, 'chad', (-2.2, 0, .1), PI, P=TYPE)
    guy(S, 'steve', P=talkp(lt) if lt > tc else REST, talk=lt > tc)
    guy(S, 'jawed', P=pz(armR=(1.3, -.1, .6)) if lt > tc else REST)
    img = done(S)
    if lt < tc:
        img = holo(img, S, (-2.2, 2.3, -1.7), P_counter('USERS', '0', RED, 'since Feb 14'), (360, 230), k=(lt - .05) / .3, dy=-30)
    else:
        def pan(d, w, h, p):
            d.rounded_rectangle((20, 18, w - 20, 64), 10, fill=(90, 40, 130, 255))
            ctext(d, (w / 2, 41), 'craigslist  >  jobs', 22, WHT + (255,))
            ctext(d, (w / 2, 125), '$20', 80, GRN + (255,))
            ctext(d, (w / 2, 200), 'to upload a dating video', 24, WHT + (255,))
            ctext(d, (w / 2, 240), '(women only, LA area)', 18, (180, 200, 240, 255))
        img = holo(img, S, head_pt('steve', up=3.2), pan, (430, 270), k=(lt - tc) / .35)
        img = chips(img, [('0 USERS', RED), ('$20 OFFER', GRN)])
    return img

# ------------------------------------------------------------------ s07 nobody took it
@shot('s07')
def s07(u, lt, Tn):
    to = Wd('s07', 'ouch', 2.2)
    c = cam(u, ((0, 1.9, 7.4), (0, 2.6, 0), 40), ((0, 1.8, 6.2), (0, 2.6, .2), 38))
    S = scene(c, shake=.05 if lt > to else 0)
    office(S, lt)
    guy(S, 'chad', P=SLUMP); guy(S, 'steve', P=SLUMP if lt < to else FACEPALM); guy(S, 'jawed', P=pz(head=(.3, -.3, 0)), brow=-.6)
    # tumbleweed (blocky) rolling across floor
    x = lerp(-5, 5, lt / Tn)
    S.rs.box(V(x, .35, 1.8), V(.3, .3, .3), M('#9a7a4a', .1), Rz(-lt * 4) @ Ry(.4))
    S.rs.box(V(x, .35, 1.8), V(.26, .34, .26), M('#b08c56', .1), Rz(-lt * 4 + .8) @ Rx(.6))
    img = done(S)
    img = holo(img, S, head_pt('steve', up=3.2), P_counter('TAKERS', '0', RED, '$20 still unclaimed'), (360, 220), k=(lt - .05) / .3)
    if lt > to:
        img = bubble(img, S, head_pt('steve', up=2.95), 'OUCH.', k=(lt - to) / .25, sz=44, col=RED)
    return img

# ------------------------------------------------------------------ s08 drop love: upload ANY video
@shot('s08')
def s08(u, lt, Tn):
    td = Wd('s08', 'dropped', .6); tr = Wd('s08', 'rule', 2.4)
    c = cam(u, ((1.2, 2.2, 7.8), (0, 2.7, 0), 40), ((-.6, 1.9, 6.6), (0, 2.9, 0), 40))
    S = scene(c)
    office(S, lt)
    guy(S, 'chad', P=pz(armR=(1.4, .3, .4)) if lt < tr else CHEER)
    guy(S, 'steve', P=POINT if lt > tr else talkp(lt), talk=lt < tr, smile=1 if lt > tr else 0)
    guy(S, 'jawed', P=CHEER if lt > tr else REST, smile=1 if lt > tr else 0)
    img = done(S)
    if lt < tr:
        def pan(d, w, h, p):
            k = cl((lt - td) / .4)
            heart(d, w / 2 - 40 * k, h / 2, 60, PINK + (255,))
            if k > 0:
                d.polygon([(w / 2 - 6, h / 2 - 60), (w / 2 + 14, h / 2 - 10), (w / 2 - 10, h / 2 + 20), (w / 2 + 6, h / 2 + 70), (w / 2 + 60 * k, h / 2 + 70), (w / 2 + 60 * k, h / 2 - 60)], fill=(8, 16, 40, 255))
                ctext(d, (w / 2, h - 30), 'LOVE: DELETED', 26, RED + (255,))
        img = holo(img, S, head_pt('steve', up=3.2), pan, (380, 240), k=(lt - .05) / .3)
    else:
        def pan(d, w, h, p):
            ctext(d, (w / 2, 45), 'NEW RULE', 26, CYAN + (255,))
            playbtn(d, w / 2, 125, 120)
            ctext(d, (w / 2, 215), 'UPLOAD ANY VIDEO', 34, WHT + (255,))
        img = holo(img, S, head_pt('steve', up=3.2), pan, (430, 260), k=(lt - tr) / .3)
        img = chips(img, [('ANY VIDEO', GRN), ('FREE', CYAN)])
    return img

# ------------------------------------------------------------------ zoo
DAY = dict(sky=('#5fb0ff', '#dff1ff'), sun=(-.5, .75, .45), sun_col='#fff2dc', amb_col='#9ab4d8', fog=.004, fogc='#cfe6ff')
def tree(S, x, z, s=1.0):
    S.rs.box(V(x, 1.0 * s, z), V(.18 * s, 1.0 * s, .18 * s), M('#6a4428'))
    S.rs.box(V(x, 2.5 * s, z), V(.9 * s, .8 * s, .9 * s), M('#3f9a4a', .05), Ry(.5))
    S.rs.box(V(x + .2 * s, 3.3 * s, z), V(.6 * s, .55 * s, .6 * s), M('#4cb057', .05), Ry(1.1))
def elephant(S, p, yaw=0.0, lt=0.0, s=1.0):
    Yw = Ry(yaw); O = V(*p)
    def Wp(q): return O + Yw @ (V(*q) * s)
    g = '#8c92a6'; g2 = '#7a8094'
    S.rs.box(Wp((0, 2.2, 0)), V(1.1, .9, 1.6) * s, M(g, .05), Yw)
    for sx in (-1, 1):
        for sz in (-1, 1):
            ph = math.sin(lt * 2 + sx + sz * 2) * .05
            S.rs.box(Wp((sx * .65, .75, sz * 1.0 + ph)), V(.32, .75, .32) * s, M(g2, .05), Yw)
    hb = Wp((0, 2.7, 1.85)); Rh = Yw @ Rx(.1 * math.sin(lt * 1.2))
    S.rs.box(hb, V(.75, .7, .55) * s, M(g, .05), Rh)
    for sx in (-1, 1):
        S.rs.box(hb + Rh @ V(sx * .95, .05, -.2) * s, V(.35, .6, .06) * s, M('#9aa0b4', .05), Rh @ Ry(sx * (.5 + .25 * math.sin(lt * 4 + sx))))
        S.rs.box(hb + Rh @ V(sx * .35, .2, .56) * s, V(.07, .08, .02) * s, M('#141418', .3), Rh)
        S.rs.box(hb + Rh @ V(sx * .4, -.35, .6) * s, V(.05, .05, .25) * s, M('#f4efe0', .2), Rh @ Rx(.5))
    # trunk: chain of boxes, swaying — REALLY long
    q = hb + Rh @ V(0, -.25, .55) * s; R = Rh @ Rx(.25)
    for i in range(9):
        R = R @ Rx(.12 + .1 * math.sin(lt * 2.2 - i * .5)) @ Rz(.06 * math.sin(lt * 1.7 - i * .4))
        L = .26 * s
        S.rs.box(q + R @ V(0, -L / 2, 0), V(.2 - i * .012, L / 2 + .01, .2 - i * .012) * s, M(g, .05), R)
        q = q + R @ V(0, -L, 0)
def zoo_set(S, lt, x0=0.0):
    for i in range(14): S.rs.box(V(-7 + i * 1.1, .6, 2.6), V(.05, .6, .05), M('#6a4a2a'))
    S.rs.box(V(0, 1.05, 2.6), V(7.5, .05, .05), M('#6a4a2a')); S.rs.box(V(0, .5, 2.6), V(7.5, .05, .05), M('#6a4a2a'))
    for x, z, s in ((-5, -6, 1.3), (5.5, -5, 1.5), (-2, -10, 1.8), (3, -12, 2.0), (-8, -3, 1.1), (8, -2, 1.2), (0, -15, 2.2)): tree(S, x, z, s)
    S.rs.box(V(0, 2, -22), V(30, 3, 1), M('#7dbb6a', .05))
    # sign
    S.box(V(-4.2, 2.2, 3.0), V(1.3, .4, .06), None, '#ffffff', tex=world.img_tex,
          tp={'img': np.asarray(world.textimg(['SAN DIEGO ZOO'], size=(512, 128), bg='#2f6a3a', fg='#fff6d0', border='#1f4a2a', fs=48).convert('RGBA'), np.float32) / 255})
    S.rs.box(V(-4.2, 1.0, 3.0), V(.06, 1.0, .06), M('#5a3a20'))
def zoo_g(): return plaza_fn('#8fcf6a', '#86c562', '#8fcf6a', ext=1000, size=2.5)
def camcorder(S, p, R):
    S.rs.box(V(*p), V(.12, .12, .2), M('#202024', .5), R)
    S.rs.box(V(*p) + R @ V(0, 0, .25), V(.07, .07, .06), M('#40404a', .6), R)
    S.rs.box(V(*p) + R @ V(.13, .05, .05), V(.01, .07, .1), M('#3a8aff', .3, .8), R)
    S.rs.box(V(*p) + R @ V(-.06, .14, -.1), V(.03, .02, .03), M('#ff2020', .3, 1.0 if (CUR[0] * 2) % 1 < .6 else .1), R)
@shot('s09')
def s09(u, lt, Tn):
    te = Wd('s09', 'elephants', 3.0); tp = Wd('s09', 'points', 2.2) - .2
    x = lerp(-3.5, -.6, ease(min(lt / tp, 1)))
    jp = (x, 0, 4.2)
    if lt < tp:
        c = cam(lt / tp, ((-6.5, 2.0, 9.0), (x, 2.0, 3.5), 44), ((-4.5, 2.2, 9.6), (x + 1, 2.2, 3), 44))
    else:
        k = (lt - tp) / (Tn - tp)
        c = cam(k, ((-2.8, 4.3, 10.8), (1.0, 2.0, -2.0), 40), ((-2.2, 4.1, 10.0), (1.2, 2.2, -2.2), 38))
    S = scene(c, DAY)
    zoo_set(S, lt)
    elephant(S, (1.3, 0, -2.5), -.5, lt)
    elephant(S, (4.6, 0, -5.5), -.9, lt + 1.3, .85)
    filming = lt > tp
    P = FILM if filming else padd(walkp(lt), pz(armR=(.4, .1, 1.0)))
    yaw = PI * .9 if filming else PI * .55
    guy(S, 'jawed', jp, yaw, P=P, ph=2)
    Rj = Ry(yaw)
    camcorder(S, tuple(V(*jp) + Rj @ V(.0, 2.55, .55)) if filming else tuple(V(*jp) + Rj @ V(.55, 1.45, .3)), Rj)
    img = done(S, zoo_g(), dof=(7.0, .08))
    img = chips(img, [('APRIL 23, 2005', CYAN), ('SAN DIEGO ZOO', GRN)])
    if filming:
        img = holo(img, S, (.2, 3.9, 2.0), lambda d, w, h, p: (d.ellipse((24, 30, 50, 56), fill=(255, 40, 40, 255) if (lt * 2) % 1 < .6 else (90, 20, 20, 255)), ctext(d, (w / 2 + 14, 43), 'REC', 30, WHT + (255,))), (200, 86), k=(lt - tp) / .25, beam=False, center=(.76, .2))
    return img

@shot('s10')
def s10(u, lt, Tn):
    tn = Wd('s10', 'nineteen', 3.0); th = Wd('s10', 'history', 4.8)
    jp = (-.6, 0, 4.2)
    if lt < tn:
        # front close-up of Jawed talking, elephant behind
        c = cam(lt / tn, ((-1.9, 2.8, 10.4), (-.4, 2.6, 3.6), 34), ((-1.4, 2.9, 9.6), (-.2, 2.7, 3.4), 34))
    else:
        c = cam((lt - tn) / (Tn - tn), ((2.8, 2.2, 8.4), (0, 2.6, 0), 44), ((1.2, 3.4, 9.2), (0, 2.4, 0), 46))
    S = scene(c, DAY)
    zoo_set(S, lt)
    elephant(S, (1.3, 0, -2.5), -.5, lt + 5)
    guy(S, 'jawed', jp, .25, P=padd(pz(armR=(.9, .4, 1.3), armL=(1.2, .2, 1.4)), dict(head=(0, .1 * math.sin(lt * 2), 0))), talk=True, smile=.3)
    img = done(S, zoo_g(), dof=(6.0, .08))
    if lt < tn:
        img = bubble(img, S, (-.6, 3.25, 4.2), '"...really, really,\nreally long trunks"', k=(lt - .2) / .3, sz=30)
    else:
        sec = min(19, int((lt - tn) / (Tn - tn) * 26))
        img = holo(img, S, (0, 5.4, -1.0), P_counter('VIDEO LENGTH', '0:%02d' % sec, WHT, 'Me at the zoo'), (360, 210), k=(lt - tn) / .3)
        if lt > th: img = chips(img, [('HISTORY', YEL)])
    return img

# ------------------------------------------------------------------ s11 first video ever (player panel)
@shot('s11')
def s11(u, lt, Tn):
    c = cam(u, ((0, 2.4, 7.6), (0, 2.9, 0), 40), ((.4, 2.1, 6.4), (0, 3.0, 0), 40))
    S = scene(c)
    office(S, lt)
    guy(S, 'chad', P=pz(head=(-.25, .2, 0)), look=(.3, 1), eyes='wide')
    guy(S, 'steve', P=pz(head=(-.3, 0, 0)), look=(0, 1), eyes='wide', smile=.6)
    guy(S, 'jawed', P=pz(armR=(2.0, .3, .6), head=(-.2, -.2, 0)), smile=1)
    img = done(S)
    tn = Wd('s11', 'editing', 1.6); tt = Wd('s11', 'thumbnail', 2.4); ts = Wd('s11', 'smash', 3.3)
    def pan(d, w, h, p):
        d.rectangle((20, 20, w - 20, 200), fill=(20, 60, 30, 255))
        d.rectangle((20, 140, w - 20, 200), fill=(60, 110, 50, 255))
        # tiny elephant in the player
        d.rectangle((150, 80, 260, 150), fill=(140, 146, 166, 255)); d.rectangle((240, 60, 300, 120), fill=(140, 146, 166, 255))
        d.rectangle((285, 110, 300, 175), fill=(140, 146, 166, 255))
        pr = cl(lt / Tn)
        d.rectangle((20, 205, w - 20, 211), fill=(90, 90, 110, 255)); d.rectangle((20, 205, 20 + (w - 40) * pr, 211), fill=(255, 40, 50, 255))
        ctext(d, (30, 240), 'Me at the zoo', 30, WHT + (255,), anchor='lm')
        ctext(d, (30, 278), 'jawed  •  0:19', 20, (190, 200, 230, 255), anchor='lm')
    img = holo(img, S, head_pt('steve', up=3.2), pan, (440, 300), k=(lt - .05) / .35)
    it = [('VIDEO #1', YEL)]
    for n, t_ in (('NO EDITING', tn), ('NO THUMBNAIL', tt)):
        if lt > t_: it.append((n, RED))
    img = chips(img, it[-3:])
    return img

# ------------------------------------------------------------------ s12 everything gets uploaded
def cat3d(S, p, lt, yaw=0.0):
    Yw = Ry(yaw); O = V(*p); g = '#f0a040'
    S.rs.box(O + Yw @ V(0, .32, 0), V(.18, .14, .32), M(g), Yw)
    S.rs.box(O + Yw @ V(0, .48, .36), V(.16, .14, .13), M(g), Yw)
    for sx in (-1, 1):
        S.rs.box(O + Yw @ V(sx * .1, .66, .36), V(.04, .05, .03), M(g), Yw)
        S.rs.box(O + Yw @ V(sx * .07, .5, .49), V(.025, .03, .01), M('#101010'), Yw)
        for sz in (-1, 1): S.rs.box(O + Yw @ V(sx * .11, .1, sz * .22 + .05 * math.sin(lt * 14 + sx + sz)), V(.04, .1, .04), M(g), Yw)
    S.rs.box(O + Yw @ V(0, .5, -.4), V(.03, .2, .03), M(g), Yw @ Rx(.5 + .3 * math.sin(lt * 5)))
@shot('s12')
def s12(u, lt, Tn):
    tc, tf, td = Wd('s12', 'cats', 2.2), Wd('s12', 'fails', 3.0), Wd('s12', 'birthday', 4.2) - .3
    c = cam(u, ((-1.6, 3.2, 9.0), (-.6, 2.0, -.6), 46), ((.9, 3.2, 9.4), (.4, 2.0, -.3), 46))
    S = scene(c)
    office(S, lt)
    guy(S, 'chad', (-1.1, 0, .6), .2, P=CHEER if lt > tc else TALK, smile=1)
    guy(S, 'steve', (1.0, 0, .9), -.1, P=pz(armR=(1.3, .2, .4)) if lt < tf else CHEER, smile=1)
    guy(S, 'jawed', (2.6, 0, .3), -.4, P=wave(lt), smile=1)
    if lt > tc:
        cat3d(S, (lerp(-3.4, -1.0, cl((lt - tc) / 2.5)), 1.0, -1.25), lt, PI / 2)
    img = done(S)
    up = cl(lt / .4)
    def u_pan(lbl, col, art):
        def f(d, w, h, p):
            art(d, w, h); ctext(d, (w / 2, h - 30), lbl, 28, col + (255,))
        return f
    def a_up(d, w, h):
        d.polygon([(w / 2, 30), (w / 2 - 50, 90), (w / 2 + 50, 90)], fill=CYAN + (255,)); d.rectangle((w / 2 - 18, 90, w / 2 + 18, 140), fill=CYAN + (255,))
    def a_cat(d, w, h):
        d.ellipse((w / 2 - 55, 40, w / 2 + 55, 140), fill=(240, 160, 64, 255))
        d.polygon([(w / 2 - 55, 70), (w / 2 - 40, 20), (w / 2 - 15, 50)], fill=(240, 160, 64, 255)); d.polygon([(w / 2 + 55, 70), (w / 2 + 40, 20), (w / 2 + 15, 50)], fill=(240, 160, 64, 255))
        for sx in (-1, 1): d.ellipse((w / 2 + sx * 25 - 8, 75, w / 2 + sx * 25 + 8, 95), fill=(20, 20, 20, 255))
    def a_fail(d, w, h):
        d.rectangle((w / 2 - 70, 120, w / 2 + 70, 135), fill=(160, 160, 180, 255))
        d.ellipse((w / 2 - 20, 30, w / 2 + 20, 70), fill=(240, 200, 160, 255)); d.line((w / 2, 70, w / 2 + 40, 115), fill=(80, 160, 255, 255), width=14)
        ctext(d, (w / 2 + 60, 50), '!!', 40, RED + (255,))
    def a_dog(d, w, h):
        d.rectangle((w / 2 - 60, 95, w / 2 + 60, 140), fill=(255, 140, 180, 255)); d.rectangle((w / 2 - 60, 88, w / 2 + 60, 98), fill=(255, 240, 240, 255))
        for i in range(3): d.rectangle((w / 2 - 30 + i * 30 - 3, 60, w / 2 - 30 + i * 30 + 3, 90), fill=(120, 200, 255, 255)); d.ellipse((w / 2 - 30 + i * 30 - 6, 46, w / 2 - 30 + i * 30 + 6, 60), fill=(255, 200, 60, 255))
    img = holo(img, S, (-1.1, 3.1, .6), u_pan('UPLOAD', CYAN, a_up), (220, 190), k=up, center=(.5, .25))
    if lt > tc: img = holo(img, S, (-1.6, 3.3, -1.2), u_pan('CATS', YEL, a_cat), (230, 200), k=(lt - tc) / .3, center=(.24, .42))
    if lt > tf: img = holo(img, S, (1.0, 3.3, .9), u_pan('FAILS', RED, a_fail), (230, 200), k=(lt - tf) / .3, center=(.76, .42))
    if lt > td: img = holo(img, S, (2.6, 3.3, .3), u_pan("DOG'S BIRTHDAY", PINK, a_dog), (300, 200), k=(lt - td) / .3, center=(.5, .25))
    return img

# ------------------------------------------------------------------ s13 a million views a day
@shot('s13')
def s13(u, lt, Tn):
    tm = Wd('s13', 'million', 2.4)
    c = cam(u, ((0, 1.4, 6.8), (0, 3.0, 0), 44), ((0, 1.7, 8.6), (0, 3.2, 0), 46))
    S = scene(c, shake=.04 if lt > tm else 0)
    office(S, lt)
    big = lt > tm
    guy(S, 'chad', P=CHEER if big else pz(head=(-.3, 0, 0)), smile=1 if big else .3, eyes='wide' if big else 'normal', look=(0, 1))
    guy(S, 'steve', P=padd(CHEER, dict(bob=.25 * abs(math.sin(lt * 7)))) if big else pz(head=(-.3, 0, 0)), smile=1, eyes='wide', look=(0, 1))
    guy(S, 'jawed', P=CHEER if big else pz(head=(-.3, 0, 0)), smile=1 if big else .3, look=(0, 1))
    img = done(S)
    k = cl(lt / (tm + .3)); v = int(1000000 * (k ** 3)) if not big else 1000000 + int((lt - tm) * 23457)
    img = holo(img, S, head_pt('steve', up=3.25), P_counter('VIEWS PER DAY', '{:,}'.format(v), GRN if big else WHT, 'Sept 2005'), (430, 230), k=(lt - .05) / .3)
    if big: img = chips(img, [('1M+ / DAY', GRN), ('GROWING', CYAN)])
    return img

# ------------------------------------------------------------------ s14 Google knocks: $1.65B
def door(S, lt, open_=0.0, knock=0.0):
    S.rs.box(V(5.0, 2.3, 1.2), V(.75, 2.3, .1), M('#ffe0b0', .1, 1.3))
    S.rs.box(V(5.0, 4.75, 1.25), V(.95, .15, .14), M('#2a2f55')); S.rs.box(V(4.15, 2.3, 1.25), V(.12, 2.4, .14), M('#2a2f55')); S.rs.box(V(5.85, 2.3, 1.25), V(.12, 2.4, .14), M('#2a2f55'))
    R = Ry(-open_ * 1.4) @ Rz(.01 * knock)
    S.rs.box(V(4.3, 2.2, 1.32) + R @ V(.7, 0, 0), V(.7, 2.2, .06), M('#8a5a3a', .2), R)
    S.rs.box(V(4.3, 2.2, 1.25) + R @ V(1.25, 0, .1), V(.06, .06, .06), M('#e0c060', .6), R)
@shot('s14')
def s14(u, lt, Tn):
    tk = Wd('s14', 'knocked', 1.0); tp = Wd('s14', 'price', 2.3); tb = Wd('s14', 'billion', 3.9)
    op = cl((lt - tk - .5) / .5)
    if lt < tp:
        c = cam(lt / tp, ((.6, 2.6, 10.0), (3.6, 2.4, 1.2), 46), ((1.4, 2.6, 9.0), (3.8, 2.4, 1.2), 44))
    else:
        c = cam((lt - tp) / (Tn - tp), ((2.0, 2.8, 10.6), (2.0, 2.6, .6), 48), ((2.0, 2.4, 9.4), (2.0, 2.8, .6), 46))
    S = scene(c, shake=.06 if lt > tb else 0)
    office(S, lt, pizza=False)
    door(S, lt, op, math.sin(lt * 40) if tk < lt < tk + .8 else 0)
    cx = lerp(5.6, 3.6, ease((lt - tk - .7) / 1.0)) if op > .5 else 5.6
    if op > .3:
        walking = tk + .7 < lt < tk + 1.7
        guy(S, 'ceo', (cx, 0, 1.6), -PI / 2 + .3 if walking else -.6, P=walkp(lt) if walking else (talkp(lt) if lt > tp else REST), smile=.6)
    guy(S, 'chad', (.2, 0, .7), .5, P=SHOCK if lt > tb else pz(head=(0, .5, 0)), eyes='wide' if lt > tb else 'normal')
    guy(S, 'steve', (1.2, 0, .1), .6, P=SHOCK if lt > tb else pz(head=(0, .4, 0)), eyes='wide' if lt > tb else 'normal', mouth=.8 if lt > tb else 0)
    guy(S, 'jawed', (2.2, 0, -.5), .4, P=SHOCK if lt > tb else REST, eyes='wide' if lt > tb else 'normal')
    img = done(S)
    if tk < lt < tk + .9:
        img = bubble(img, S, (4.4, 3.6, 1.3), 'KNOCK KNOCK', k=(lt - tk) / .2, sz=34, col=YEL)
    if lt > tp:
        bv = 0 if lt < tb else 1.65
        def pan(d, w, h, p):
            ctext(d, (w / 2, 42), 'GOOGLE OFFER', 26, CYAN + (255,))
            ctext(d, (w / 2, 125), '$1,650,000,000' if lt > tb else '$ ? ? ?', 50, GRN + (255,))
            ctext(d, (w / 2, 200), 'SOLD  •  OCT 2006', 24, WHT + (255,))
        img = holo(img, S, (cx, 3.3, 1.6), pan, (440, 240), k=(lt - tp) / .3)
        if lt > tb: img = chips(img, [('1.65 BILLION', GRN), ('IN STOCK', YEL)])
    return img

# ------------------------------------------------------------------ s15 never made a profit
@shot('s15')
def s15(u, lt, Tn):
    c = cam(u, ((1.0, 2.6, 10.0), (2.2, 2.5, .6), 44), ((1.8, 2.4, 9.0), (2.4, 2.6, .6), 42))
    S = scene(c)
    office(S, lt, pizza=False); door(S, lt, 1.0)
    guy(S, 'ceo', (3.6, 0, 1.6), -.6, P=SHRUG, smile=.8)
    guy(S, 'steve', (1.0, 0, .2), .7, P=pz(armL=(.6, .3, 1.8), armR=(.6, .3, 1.8)), eyes='wide', smile=.3)
    guy(S, 'jawed', (2.0, 0, -.4), .3, P=THINK, look=(.5, 0))
    img = done(S)
    img = holo(img, S, (1.2, 3.3, .4), P_counter('PROFIT SO FAR', '$0', RED, 'not one dollar'), (380, 220), k=(lt - .1) / .3)
    return img

# ------------------------------------------------------------------ s16 recap: pull out through the window
@shot('s16')
def s16(u, lt, Tn):
    c = cam(u, ((0, 2.6, 6.5), (0, 2.6, 0), 42), ((0, 3.6, 10.5), (0, 3.0, -2), 52))
    S = scene(c)
    office(S, lt)
    for i, nm in enumerate(FOUND): guy(S, nm, P=padd(CHEER, dict(bob=.15 * abs(math.sin(lt * 6 + i)))), smile=1, ph=i)
    img = done(S)
    ta, tp, tt = .0, Wd('s16', 'pizzeria', 1.6) - .3, Wd('s16', 'internet\'s', 2.6, ) - .2
    def p1(d, w, h, p): heart(d, w / 2, 70, 34, PINK + (255,)); d.line((w / 2 - 50, 30, w / 2 + 50, 120), fill=RED + (255,), width=10); ctext(d, (w / 2, h - 30), 'FLOP', 24, RED + (255,))
    def p2(d, w, h, p):
        d.pieslice((w / 2 - 50, 20, w / 2 + 50, 120), 60, 120, fill=(240, 176, 64, 255)); d.pieslice((w / 2 - 50, 20, w / 2 + 50, 120), 230, 310, fill=(240, 176, 64, 255))
        d.polygon([(w / 2, 125), (w / 2 - 45, 30), (w / 2 + 45, 30)], fill=(240, 176, 64, 255)); d.ellipse((w / 2 - 12, 50, w / 2 + 4, 66), fill=(220, 60, 50, 255)); ctext(d, (w / 2, h - 30), 'PIZZERIA', 24, (255, 150, 70, 255))
    def p3(d, w, h, p): playbtn(d, w / 2, 75, 110); ctext(d, (w / 2, h - 30), "INTERNET'S TV", 22, CYAN + (255,))
    img = holo(img, S, None, p1, (190, 170), k=(lt - ta) / .3, center=(.2, .25))
    if lt > tp: img = holo(img, S, None, p2, (190, 170), k=(lt - tp) / .3, center=(.5, .25))
    if lt > tt: img = holo(img, S, None, p3, (210, 170), k=(lt - tt) / .3, center=(.8, .25))
    return img

# ------------------------------------------------------------------ s17 end: film an elephant + comment CTA
@shot('s17')
def s17(u, lt, Tn):
    tw = Wd('s17', 'what', 3.4)
    jp = (-.8, 0, 3.6)
    c = cam(u, ((-4.6, 2.6, 8.6), (.2, 2.4, 1.0), 46), ((-2.0, 2.8, 9.4), (-.3, 2.6, 1.6), 44))
    S = scene(c, DAY)
    zoo_set(S, lt)
    elephant(S, (1.4, 0, -1.6), -.4, lt + 9)
    yj = .2 if lt > tw else 2.74
    guy(S, 'jawed', jp, yj, P=wave(lt) if lt > tw else FILM, smile=1)
    if lt <= tw: camcorder(S, tuple(V(*jp) + Ry(yj) @ V(0, 2.55, .55)), Ry(yj))
    img = done(S, zoo_g(), dof=(7.0, .08))
    if lt > tw:
        def pan(d, w, h, p):
            ctext(d, (w / 2, 48), 'WHAT SHOULD WE', 30, WHT + (255,)); ctext(d, (w / 2, 92), 'EXPLAIN NEXT?', 40, YEL + (255,))
            d.rounded_rectangle((40, 130, w - 40, 185), 14, outline=CYAN + (255,), width=3)
            ctext(d, (64, 158), 'Tell me in the comments' + ('|' if (lt * 2) % 1 < .5 else ''), 22, (200, 220, 255, 255), anchor='lm')
        img = holo(img, S, (-.8, 3.4, 3.6), pan, (440, 210), k=(lt - tw) / .35)
    else:
        img = chips(img, [('FILM AN ELEPHANT', GRN)])
    return img

# ------------------------------------------------------------------ transitions + frame
TRANS = {}
_TR = ['whip', 'zoom', 'whipL', 'zoom']
for _i, (_n, _s) in enumerate(ORDER):
    if _i: TRANS[_n] = _TR[_i % 4]
TR_LEN = {'whip': .18, 'whipL': .18, 'zoom': .2}
def at(t):
    i = 0
    for j, (n, s) in enumerate(ORDER):
        if s <= t + 1e-6: i = j
    st = ORDER[i][1]; en = ORDER[i + 1][1] if i + 1 < len(ORDER) else DUR
    return ORDER[i][0], (t - st), en - st
def frame(t):
    CUR[0] = t
    n, lt, T_ = at(t)
    img = SH[n](min(lt / T_, 1.0), lt, T_)
    tr = TRANS.get(n)
    if tr and lt < TR_LEN[tr]:
        k = lt / TR_LEN[tr]
        if tr == 'whip': img = whip(img, k, 1)
        elif tr == 'whipL': img = whip(img, k, -1)
        elif tr == 'zoom': img = zoompunch(img, k)
    return img
