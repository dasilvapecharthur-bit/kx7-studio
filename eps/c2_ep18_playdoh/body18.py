# ================================================================== ep18 Play-Doh (v5 "PERCER"): cast, props, sets, shots
from sets_v3 import _cyl
import mine_sets as MS
import fanta_sets as F
from sets_v3 import pendant
PM.CAST.update({
 'joe':   dict(skin='#f0c8a8', hair='#5a3a22', top='#3a4a6a', pants='#2e3240', shoes='#1a1a20', glasses=False, hairstyle='wavy', beard=None, tie='#c8302a', tuck=True, h=.98, w=.96, jaw=.98, seed=1801),
 'noah':  dict(skin='#e4b494', hair='#c8c8cc', top='#e8e4d8', pants='#4a4440', shoes='#2a1e16', glasses='round', hairstyle='slick', beard=None, detail='crew', sleeves='rolled', h=1.0, w=1.06, jaw=1.06, seed=1802),
 'kay':   dict(skin='#f0c8a4', hair='#8a4a22', top='#d84a6a', pants='#3a3a5a', shoes='#2a1e1a', glasses=False, hairstyle='long', beard=None, detail='crew', trim='#f4f0e4', h=.94, w=.9, jaw=.9, seed=1803),
 'boss':  dict(skin='#e4b898', hair='#9a9aa0', top='#22242c', pants='#22242c', shoes='#101014', glasses=True, hairstyle='slick', beard=None, tie='#2a6ad8', tuck=True, belly=1.1, h=1.02, w=1.04, jaw=1.06, seed=1804),
 'host':  dict(skin='#f0c4a0', hair='#e8e8ec', top='#c8202a', pants='#2a2a3a', shoes='#101014', glasses=False, hairstyle='slick', beard='full', bcol='#f0f0f0', detail='crew', h=1.02, w=1.1, jaw=1.08, seed=1805),
 'kc1':   dict(skin='#c89070', hair='#1a1410', top='#ffcf2a', pants='#2a3a6a', shoes='#e8e8ea', glasses=False, hairstyle='curly', beard=None, detail='crew', h=.7, w=.84, jaw=.86, seed=1806),
 'kc2':   dict(skin='#f0c8a4', hair='#c8903a', top='#3aa0e8', pants='#3a3a44', shoes='#d8282a', glasses=False, hairstyle='long', beard=None, detail='crew', h=.68, w=.82, jaw=.86, seed=1807),
 'kidnow':  dict(skin='#c89070', hair='#1a1410', top='#ff7a1a', pants='#2a3a6a', shoes='#e8e8ea', glasses=False, hairstyle='curly', beard=None, detail='hoodie', h=.8, w=.86, jaw=.88, seed=710),
 'kidnow2': dict(skin='#f0c8a4', hair='#5a3a1e', top='#3aa0e8', pants='#3a3a44', shoes='#d8282a', glasses=False, hairstyle='long', beard=None, detail='hoodie', h=.78, w=.84, jaw=.86, seed=711),
})
PH.update(joe=.3, noah=1.4, kay=2.2, boss=.8, host=1.7, kc1=.5, kc2=1.9, kidnow=.6, kidnow2=1.9)
DOUGH = ('#ff5a8a', '#3a8aff', '#ffd23a', '#3ac86a', '#ff8a2a')
BEIGE = '#e8dcc0'

# ---------------- textures
def _wallpaper(soot):
    W_, H_ = 1024, 780; im = Image.new('RGB', (W_, H_), (246, 236, 214)); d = ImageDraw.Draw(im)
    for x in range(0, W_, 64):
        d.rectangle((x, 0, x + 10, H_), fill=(226, 200, 170))
        for y in range(20 + (x // 64 % 2) * 40, H_, 80):
            d.ellipse((x + 28, y, x + 46, y + 18), fill=(214, 96, 92)); d.ellipse((x + 33, y + 18, x + 41, y + 34), fill=(110, 160, 110))
    if soot:
        lay = Image.new('L', (W_, H_), 0); g = ImageDraw.Draw(lay); rng = random.Random(5)
        for _ in range(110):
            cx, cy, r = rng.uniform(0, W_), rng.uniform(0, H_ * .8), rng.uniform(60, 170)
            g.ellipse((cx - r, cy - r * .7, cx + r, cy + r * .7), fill=int(rng.uniform(215, 255)))
        g.rectangle((0, 0, W_, 160), fill=235)
        from PIL import ImageFilter
        lay = lay.filter(ImageFilter.GaussianBlur(14))
        dark = Image.new('RGB', (W_, H_), (52, 48, 46))
        im = Image.composite(dark, im, lay)
    return im
def _tex(kind):
    if kind in ('soot', 'clean'): return _wallpaper(kind == 'soot')
    if kind == 'news':
        W_, H_ = 600, 800; im = Image.new('RGB', (W_, H_), (236, 232, 218)); d = ImageDraw.Draw(im)
        d.text((W_ / 2, 60), 'THE DAILY NEWS', font=fnt(56, 'black'), fill=(30, 30, 34), anchor='mm')
        d.line((30, 100, W_ - 30, 100), fill=(30, 30, 34), width=5)
        d.text((W_ / 2, 170), 'KIDS CRAFTS', font=fnt(70, 'black'), fill=(30, 30, 34), anchor='mm')
        d.text((W_ / 2, 240), 'WITH WALLPAPER', font=fnt(54, 'black'), fill=(30, 30, 34), anchor='mm')
        d.text((W_ / 2, 300), 'CLEANER!', font=fnt(54, 'black'), fill=(190, 30, 40), anchor='mm')
        d.rectangle((60, 350, 300, 560), fill=(150, 146, 140))
        for y in range(360, 760, 26): d.line((320, y, W_ - 40, y), fill=(120, 120, 124), width=8)
        for y in range(590, 760, 26): d.line((60, y, 300, y), fill=(120, 120, 124), width=8)
        return im
    W_, H_ = 1280, 720
    im = Image.new('RGB', (W_, H_)); d = ImageDraw.Draw(im)
    for y in range(H_):
        k = y / H_; d.line((0, y, W_, y), fill=(int(255 - 40 * k), int(190 - 60 * k), int(60 + 30 * k)))
    if kind == 'kidstv':
        for j, c in enumerate(DOUGH):
            d.ellipse((140 + j * 210, 420, 300 + j * 210, 560), fill=tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)))
        d.text((W_ / 2, 200), "KIDS' TV", font=fnt(170, 'black'), fill=(255, 255, 255), anchor='mm', stroke_width=10, stroke_fill=(120, 30, 40))
        d.ellipse((60, 40, 140, 120), fill=(230, 30, 40)); d.text((210, 82), 'ON AIR', font=fnt(56, 'black'), fill=(255, 255, 255), anchor='mm')
    elif kind == 'chart':
        im = Image.new('RGB', (W_, H_), (244, 240, 228)); d = ImageDraw.Draw(im)
        d.text((W_ / 2, 80), 'SALES', font=fnt(100, 'black'), fill=(40, 40, 44), anchor='mm')
        pts = [(120, 220), (360, 240), (600, 300), (840, 470), (1100, 650)]
        d.line(pts, fill=(210, 30, 40), width=26); d.polygon([(1150, 690), (1050, 660), (1120, 590)], fill=(210, 30, 40))
    elif kind == 'up':
        im = Image.new('RGB', (W_, H_), (244, 240, 228)); d = ImageDraw.Draw(im)
        d.text((W_ / 2, 80), 'SALES', font=fnt(100, 'black'), fill=(40, 40, 44), anchor='mm')
        pts = [(120, 650), (360, 600), (600, 480), (840, 330), (1100, 170)]
        d.line(pts, fill=(40, 170, 80), width=26); d.polygon([(1150, 130), (1040, 160), (1110, 240)], fill=(40, 170, 80))
    elif kind == 'kutol':
        im = Image.new('RGB', (W_, 240), (30, 40, 70)); d = ImageDraw.Draw(im)
        d.text((W_ / 2, 120), 'KUTOL PRODUCTS · CINCINNATI', font=fnt(80, 'black'), fill=(240, 210, 120), anchor='mm')
    elif kind == 'abc':
        im = Image.new('RGB', (W_, H_), (34, 70, 52)); d = ImageDraw.Draw(im)
        d.text((W_ / 2, 260), 'A B C', font=fnt(220, 'black'), fill=(236, 236, 226), anchor='mm')
        d.text((W_ / 2, 520), '1 2 3', font=fnt(160, 'black'), fill=(250, 220, 120), anchor='mm')
    return im
def tex(kind): return stimg('ep18_' + kind, lambda: _tex(kind))
def scr(kind): return tex(kind)
def strip_tex(L):
    q = max(1, int(round(L * 20))); x0 = int(2.75 * 103.4); y0 = int((8.4 - 2.87) * 95.1)
    return stimg('ep18_strip%03d' % q, lambda: _wallpaper(False).crop((x0, y0, x0 + max(4, int(q / 20 * 103.4)), y0 + 51)))

# ---------------- props
def dough(S, p, col=BEIGE, s=1.0, squish=0.0):
    S.rs.ell(V(*p), V(.11 * (1 + squish), .09 * (1 - squish * .6), .1) * s, M(col, .15))
def can(S, p, s=1.0, col='#ffd23a', lid='#e02a2a', open_=False, fill=None):
    """generic yellow dough can (no logo), base point p"""
    S.rs.cvx(V(*p), _cyl(.12 * s, .26 * s, 14), M(col, .3))
    S.rs.cvx(V(p[0], p[1] + .02 * s, p[2]), _cyl(.122 * s, .04 * s, 14), M('#f4f0e4', .4))
    if open_:
        S.rs.ell(V(p[0], p[1] + .26 * s, p[2]), V(.1, .05, .1) * s, M(fill or DOUGH[1], .15))
    else:
        S.rs.cvx(V(p[0], p[1] + .26 * s, p[2]), _cyl(.128 * s, .06 * s, 14), M(lid, .4))
def pin(S, h, side, kind, s=1.0, col=None):
    p = hand(h, side, (0, 0, .08 + (.12 * s if kind in ('can', 'canopen') else 0)))
    if kind == 'dough': dough(S, p, col or BEIGE, s)
    elif kind == 'can': can(S, (p[0], p[1] - .12 * s, p[2]), s)
    elif kind == 'canopen': can(S, (p[0], p[1] - .12 * s, p[2]), s, open_=True, fill=col)
    elif kind == 'cloth': S.rs.box(V(*p), V(.12, .09, .03) * s, M('#5ab0e8', .1))
def news(S, c, R=None, s=1.0):
    stbox(S, c, (.3 * s, .4 * s, .006), '#ffffff', tex('news'), R=R, em=.2)
def held_news(S, h, s=1.0):
    a = np.asarray(hand(h, 'r', (0, 0, .06))); b = np.asarray(hand(h, 'l', (0, 0, .06)))
    m = (a + b) / 2; news(S, (m[0], m[1] + .2 * s, m[2] + .03), None, s)

HOLDB = pz(armR=(2.3, .2, .5), handR='grab', head=(-.15, .1, 0), armL=(.4, .3, .6), handL='open')

def PAPERP(nm, pos, yaw=0.0, y=1.85, s=1.0):
    P = pz(handR='grab', handL='grab', head=(-.05, 0, 0))
    P = I.reach(nm, pos, yaw, P, 'r', (pos[0] + .27 * s, y, pos[2] + .42))
    return I.reach(nm, pos, yaw, P, 'l', (pos[0] - .27 * s, y, pos[2] + .42))
def HUGP(nm, pos, yaw=0.0):
    P = pz(handR='grab', handL='grab', head=(-.1, 0, 0))
    P = I.reach(nm, pos, yaw, P, 'r', (pos[0] + .3, 1.3, pos[2] + .48))
    return I.reach(nm, pos, yaw, P, 'l', (pos[0] - .3, 1.3, pos[2] + .48))
def HUGP2(nm, pos, yaw=0.0):
    P = pz(handR='grab', handL='grab', head=(-.1, 0, 0))
    P = I.reach(nm, pos, yaw, P, 'r', (pos[0] + .25, 1.5, pos[2] + .5))
    return I.reach(nm, pos, yaw, P, 'l', (pos[0] - .25, 1.5, pos[2] + .5))
def mic(S, h, side='r'):
    a = np.asarray(hand(h, side, (0, 0, .04)))
    S.rs.cap(V(*(a + V(0, -.12, 0))), V(*(a + V(0, .1, 0))), .03, M('#1a1a20', .6))
    S.rs.ell(V(*(a + V(0, .17, 0))), V(.065, .08, .065), M('#3a3a42', .8))
    sbox(S, tuple(a + V(0, .02, .035)), (.05, .04, .005), '#2a6ad8', .3)
def hand(h, side='r', off=(0, 0, 0)):
    return tuple(np.asarray(h['hand_' + side], np.float32) + h['R_' + side] @ V(*off))
def ST(P, st): return padd(P, I.settle(st, 0))
def flashes(S, t, n=10, z=-1.0, w=6.0, seed=3):
    rng = random.Random(seed)
    for i in range(n):
        ph = rng.uniform(0, 1); on = ((t * rng.uniform(1.4, 2.6) + ph) % 1) < .12
        if on:
            p = (rng.uniform(-w / 2, w / 2), rng.uniform(1.6, 2.4), z + rng.uniform(-.5, .5))
            S.rs.ell(V(*p), V(.12, .12, .12), M('#ffffff', .1, 3.0)); _al(S, p, '#ffffff', .8, 2.5)

# ---------------- sets
def stage91(S, t=0.0, kind='ps', crowd=True):
    """bright tech-show stage: giant screen (kind), truss with spotlights + beams, podium, banners, glossy floor;
    audience heads + phone/camera flashes in the dark FOREGROUND edges"""
    def back():
        sbox(S, (0, 4.5, -4.6), (9, 4.5, .2), '#14182a', .1)
        stbox(S, (0, 4.4, -4.35), (3.6, 2.05, .05), '#ffffff', scr(kind), em=1.15)
        sbox(S, (0, 4.4, -4.42), (3.75, 2.2, .04), '#2a2e3a', .5)
        for sx in (-1, 1):
            sbox(S, (sx * 5.6, 4.0, -4.3), (.9, 3.2, .05), ('#2a5ad8', '#d83a3a')[sx > 0], .3, em=.35)
            for k in range(6): sbox(S, (sx * 5.6, 1.5 + k * .9, -4.25), (.7, .04, .02), '#ffffff', .2, em=.6)
        sbox(S, (0, 8.4, -2.5), (8.5, .12, .12), '#3a3a44', .6)
        for k in range(7):
            x = -6 + k * 2
            S.rs.cvx(V(x, 8.2, -2.5), _cyl(.18, .35, 8, .12), M('#22222a', .6), Rx(.5))
            S.rs.ell(V(x, 8.05, -2.3), V(.12, .06, .12), M(('#fff2d0', '#a8d8ff', '#ffb0e0')[k % 3], .2, 2.0))
        sbox(S, (0, .25, -1.0), (8, .25, 3.6), '#1a1c26', .7)
    snc(S, back)
    for k, x in enumerate((-4, -1.3, 1.3, 4)):
        add_beam(S, (x, 8.0, -2.3), (x * .3, 0.5, .2), .15, 1.6, ('#fff2d0', '#a8d8ff', '#ffb0e0', '#fff2d0')[k], .35)
    _al(S, (0, 4.4, -3.0), '#9ac0ff', 1.6, 6.0)
    sbox(S, (2.6, 1.1, -1.4), (.38, .62, .3), '#2a2e3a', .5); sbox(S, (2.6, 1.75, -1.3), (.42, .04, .34), '#3a3e4a', .5, R=Rx(.3))
    sbox(S, (2.6, 1.2, -1.09), (.3, .2, .01), '#ffffff', .2, em=.5)
    if crowd:
        rng = random.Random(4)
        for k in range(14):
            x = -4.2 + (k % 7) * 1.4 + rng.uniform(-.2, .2); z = 3.4 + (k // 7) * .8
            S.rs.ell(V(x, 2.3 + rng.uniform(-.1, .15), z), V(.38, .45, .38), M('#0c0c14', .1))
        flashes(S, t, 8, 3.2, 8.0)
def stage_ground():
    a = r3.hexc('#22263a'); b = r3.hexc('#1c2032')
    def f(x, z):
        k = ((np.floor(x / 1.2) + np.floor(z / 1.2)) % 2) == 0
        col = np.where(k[:, None], a[None], b[None])
        g = np.exp(-(x ** 2) / 6 - ((z + .5) ** 2) / 4)[:, None]
        col = col * (1 + 1.4 * g * r3.hexc('#a8c0ff')[None] * .6)
        return col.astype(np.float32)
    return f
def crowd91(S, t=0.0, cheer=1.0):
    """reverse angle: the audience seen from the stage (rows of people facing +z), camera flashes"""
    def f():
        sbox(S, (0, 4.5, -6.5), (10, 4.5, .2), '#10121e', .1)
        for k in range(5): sbox(S, (-6 + k * 3, 6.5, -6.2), (1.0, .3, .05), '#ffd23a', .2, em=.5)
    snc(S, f)
    rng = random.Random(7)
    def rows():
        for r in range(3):
            for k in range(9):
                x = -4.5 + k * 1.2 + (r % 2) * .6; z = -1.8 - r * 1.3; y = .3 * r
                sbox(S, (x, .5 + y, z - .35), (.45, .5 + y, .05), '#2a2e44', .3)
                hb = .1 * cheer * abs(math.sin(t * 6 + k + r))
                S.rs.ell(V(x, 2.05 + y + hb, z), V(.33, .4, .3), M(rng.choice(('#3a2a20', '#1a1412', '#8a5a32', '#c8a060')), .1))
                S.rs.ell(V(x, 1.35 + y + hb, z), V(.42, .5, .3), M(rng.choice(('#3a5a8a', '#8a3a3a', '#3a7a5a', '#6a5a8a', '#c89a3a')), .1))
    snc(S, rows)
    flashes(S, t, 14, -2.5, 9.0, 5)
    for k, x in enumerate((-3, 0, 3)): add_beam(S, (x, 8, 1.5), (x, 0, -2.5), .2, 1.8, '#fff2d0', .25)
    _al(S, (0, 4, 1), '#ffe0c0', 1.2, 6)
def STG(c, lt, kind='ps', crowd=True, shake=0.0):
    S = V3.scene_v3(c, NIGHT, shake=shake, lt=lt); night_light(S); S.look = dict(base='night', bg=.25, expo=1.0)
    stage91(S, lt, kind, crowd); return S
def stgd(S, dof=None): return done(S, stage_ground(), dof)
def CRW(c, lt, cheer=1.0):
    S = V3.scene_v3(c, NIGHT, lt=lt); night_light(S); S.look = dict(base='night', bg=.25, expo=1.0); crowd91(S, lt, cheer); return S
def crwd(S, dof=None): return done(S, stage_ground(), dof)
_ob = CL.Painter.big
def _big(s_, x, y, txt, sz=64, col=WHT, anchor='mm', glow=None):
    while sz > 14 and s_.tlen(txt, sz) > s_.w - 40: sz -= 2
    return _ob(s_, x, y, txt, sz, col, anchor, glow)
CL.Painter.big = _big
def hooktext(img, lines, lt, col=YEL, y=.17, settle=True):
    H_, W_ = img.shape[:2]; k = W_ / 720.0
    pil = Image.fromarray(img).convert('RGBA'); lay = Image.new('RGBA', pil.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    s = 1.0 + (.06 * math.exp(-lt * 6) if settle else 0) + .012 * math.sin(lt * 5)
    yy = H_ * y
    for j, (txt, c) in enumerate(lines):
        fz = int(92 * k * s)
        while fnt(fz, 'black').getlength(txt) > W_ * .9: fz -= 4
        f = fnt(fz, 'black'); st_ = max(8, fz // 10)
        d.text((W_ / 2 + 5 * k, yy + 8 * k), txt, font=f, fill=(0, 0, 0, 170), anchor='mm', stroke_width=st_, stroke_fill=(0, 0, 0, 170))
        d.text((W_ / 2, yy), txt, font=f, fill=c + (255,), anchor='mm', stroke_width=st_, stroke_fill=(12, 10, 28, 255))
        yy += fz * 1.12
    return np.array(Image.alpha_composite(pil, lay).convert('RGB'))



# ---------------- sets
def home50(S, t=0.0, soot=True, swipe=0.0, stove=True, heater=False):
    """bright 1950s living room: floral wallpaper (sooty or clean), window onto a sunny suburb, coal stove or gas heater, sofa"""
    V4.window_wall(S, -4.4, [(-4.8, 4.4, 1.5, 1.8)], col='#e8dcc0', frame='#f4efe4', curtains='#d84a4a', glare=False, motes_t=t)
    V4.side_walls(S, '#d8c8a8'); V4.ceiling(S, 8.6, '#f0e8d8')
    V4.outside_suburb(S, -6.0, t)
    def deco():
        stbox(S, (2.55, 4.3, -4.17), (4.95, 4.1, .004), '#ffffff', tex('soot' if soot else 'clean'), em=.06)
        stbox(S, (-7.15, 4.3, -4.17), (.85, 4.1, .004), '#ffffff', tex('soot' if soot else 'clean'), em=.06)
        sbox(S, (5.2, 5.4, -4.12), (.7, .5, .03), '#8a6a3a', .4); sbox(S, (5.2, 5.4, -4.09), (.58, .38, .01), '#6a9ac8', .2)
    snc(S, deco)
    if swipe > 0:
        L_ = .4 + .65 * swipe
        stbox(S, (.88 + L_ / 2, 2.6, -4.158), (L_ / 2, .27, .003), '#ffffff', strip_tex(L_), em=.08)
    if stove:
        sbox(S, (-2.3, .8, -3.75), (.55, .8, .4), '#1e1e22', .5)
        sbox(S, (-2.3, .6, -3.34), (.28, .2, .01), '#ff7a20', .1, em=1.3 + .4 * math.sin(t * 9))
        S.rs.cap(V(-2.3, 1.6, -3.75), V(-2.3, 3.6, -3.75), .12, M('#2a2a2e', .5)); S.rs.cap(V(-2.3, 3.6, -3.75), V(-2.3, 3.6, -4.2), .12, M('#2a2a2e', .5))
        _al(S, (-2.3, 1.0, -3.0), '#ff8a30', .4, 2.4)
        sbox(S, (-1.4, .25, -3.6), (.25, .25, .25), '#3a3a3e', .4)
        for j in range(5): S.rs.ell(V(-1.5 + .07 * j, .55, -3.6 + .05 * (j % 2)), V(.08, .06, .08), M('#141416', .6))
    if heater:
        sbox(S, (-2.3, .55, -3.9), (.8, .55, .22), '#f4f2ec', .3)
        for j in range(7): sbox(S, (-2.9 + j * .2, .55, -3.66), (.05, .45, .02), '#d8d6d0', .3)
        for j in range(6): S.rs.ell(V(-2.8 + j * .2, .16, -3.64), V(.05, .08, .03), M('#5aa8ff', .1, 1.4))
    sbox(S, (5.0, .5, -3.3), (1.6, .5, .55), '#2a8a7a', .2); sbox(S, (5.0, 1.3, -3.75), (1.6, .55, .15), '#2a8a7a', .2)
    for sx in (-1, 1): sbox(S, (5.0 + sx * 1.6, .8, -3.3), (.15, .3, .55), '#24786a', .2)
    F.SX.plant(S, (-6.4, 0, -3.0), 1.4, seed=8)
    pendant(S, (0, 8.6, -1.4), 1.0, 1.0, '#ffe8c0', 3.4, '#c8402a')
def home_ground(): return V4.rug_ground(('#9a7a58', '#927250'), ('#c8402a', '#f0d8a0'), rx=(-3.0, 3.0), rz=(-1.6, 2.6))
def HM(c, lt, soot=True, swipe=0.0, stove=True, heater=False, shake=0.0):
    S = V4.scene_int(c, lt, shake=shake); S.look = dict(V4.LOOK_INT, expo=(1.08 if soot else 0.80)); home50(S, lt, soot, swipe, stove, heater); return S
def hmd(S, dof=None): return done(S, home_ground(), dof)

def office50(S, t=0.0, kind='chart'):
    """Kutol office 1950s: window wall on the industrial town, KUTOL sign, sales chart, desk with dough cans"""
    V4.window_wall(S, -4.4, [(-4.4, 4.6, 1.6, 2.2)], col='#4a5262', frame='#d8d0c0', curtains='#3a4a6a', glare=False, motes_t=t)
    V4.side_walls(S, '#424a58'); V4.ceiling(S, 8.8, '#2e3440')
    F._ruhr(S, -6.0, t)
    def deco():
        stbox(S, (.6, 6.1, -4.12), (2.2, .4, .02), '#ffffff', tex('kutol'), em=.35)
        sbox(S, (2.6, 4.6, -4.16), (1.12, .68, .03), '#2a2a30', .4)
        stbox(S, (2.6, 4.6, -4.11), (1.02, .58, .01), '#ffffff', tex(kind), em=.2)
        V4.dress_shelf(S, (6.2, 1.5, -4.0), 1.4, 5, 3, '#4a2e1e')
        for j in range(4): can(S, (5.4 + j * .5, 3.05, -4.0), .9)
    snc(S, deco)
    sbox(S, (0, .62, -2.3), (1.6, .62, .5), '#3a2a22', .3)
    sbox(S, (0, 1.25, -2.3), (1.7, .04, .58), '#5a3a2a', .4)
    F.V3.rotary_phone(S, (-1.1, 1.29, -2.3), .3, '#18181e')
    for j, x in enumerate((.6, 1.0)): can(S, (x, 1.29, -2.4), .8, col='#e8dcc0', lid='#3a4a6a')
    dough(S, (.0, 1.37, -2.2), BEIGE, 1.0)
    pendant(S, (0, 8.8, -1.4), 1.0, 1.0, '#ffe0b0', 3.4, '#2a2a30')
    F.SX.plant(S, (-6.4, 0, -3.2), 1.5, seed=7)
def office_ground(): return V4.rug_ground(('#4a4238', '#443c32'), ('#2a3a5a', '#c8a040'), rx=(-3.0, 3.0), rz=(-1.2, 2.4))
def OF5(c, lt, kind='chart', shake=0.0):
    S = V4.scene_int(c, lt, shake=shake); S.look = dict(V4.LOOK_INT, expo=.9); office50(S, lt, kind); return S
def ofd(S, dof=None): return done(S, office_ground(), dof)

TB = (0, 0, -1.9)     # class table centre (top y .82)
def class50(S, t=0.0, blobs=True):
    """bright nursery school classroom: two windows onto the suburb, blackboard ABC, low table with dough blobs, cubbies, paper garland"""
    V4.window_wall(S, -4.4, [(-4.8, 4.4, 1.4, 1.8), (4.8, 4.4, 1.4, 1.8)], col='#f0dc90', frame='#ffffff', curtains='#4a9ae8', glare=False, motes_t=t)
    V4.side_walls(S, '#e8d080'); V4.ceiling(S, 8.6, '#fff8e8')
    V4.outside_suburb(S, -6.0, t)
    def deco():
        sbox(S, (0, 4.6, -4.17), (1.95, 1.15, .03), '#8a5a2a', .4)
        stbox(S, (0, 4.6, -4.12), (1.8, 1.0, .01), '#ffffff', tex('abc'), em=.1)
        for j in range(9):
            x = -7.2 + j * 1.8
            if abs(x) < 2.4: continue
            sbox(S, (x, 7.2 - .25 * math.sin(j), -4.1), (.25, .3, .01), ('#ff5a8a', '#3a8aff', '#ffd23a', '#3ac86a')[j % 4], .2, em=.1)
        for j in range(4):
            sbox(S, (-7.0 + j * .9, .8, -4.0), (.4, .8, .3), ('#c83a3a', '#3a7ac8', '#e8b83a', '#3a9a5a')[j], .3)
    snc(S, deco)
    sbox(S, (TB[0], .8, TB[2]), (1.7, .04, .55), '#d8a060', .3)
    for sx in (-1, 1):
        for sz in (-1, 1): sbox(S, (TB[0] + sx * 1.55, .4, TB[2] + sz * .45), (.05, .4, .05), '#a87038', .3)
    if blobs:
        for j, x in enumerate((-1.2, -.6, .5, 1.2)):
            dough(S, (x, .9, TB[2] + (.15 if j % 2 else -.1)), BEIGE, 1.1 + .2 * (j % 2), .3)
        S.rs.ell(V(.0, .87, TB[2] + .2), V(.22, .05, .1), M(BEIGE, .15))
    for x in (-2.6, 2.6): pendant(S, (x, 8.6, -1.4), 1.0, 1.0, '#fff0d0', 4.0, '#e8e0d0')
def class_ground(): return V4.rug_ground(('#c8b898', '#c0b090'), ('#e84a4a', '#4a8ae8'), rx=(-3.2, 3.2), rz=(-1.2, 2.6))
def CL5(c, lt, blobs=True):
    S = V4.scene_int(c, lt); S.look = dict(V4.LOOK_INT, expo=.95); class50(S, lt, blobs); return S
def cld(S, dof=None): return done(S, class_ground(), dof)

def KN(c, lt):
    S = V4.scene_int(c, lt); S.look = dict(V4.LOOK_INT, expo=.95); MS.kids_now(S, lt)
    for j, x in enumerate((-1.6, -1.0, 1.1, 1.7)): can(S, (x, 0, -1.3 + .3 * (j % 2)), 1.1, col=('#ffd23a', '#ff5a8a', '#3a8aff', '#3ac86a')[j])
    for j, x in enumerate((-.5, .5)): dough(S, (x, .1, 1.6), DOUGH[j + 2], 1.4, .4)
    return S
def knd(S, dof=None): return done(S, MS.kids_ground(), dof)

# ---------------- hook (frame 0 / loop)
K0 = (-.48, 0, .7)        # kid in the foreground, holding an open can
M0 = (.55, 0, -3.45)     # mom at the wall, rubbing soot off with a dough ball
def MOMRUB(lt, sw, pos=M0, yaw=PI - .3):
    tip = (1.0 + .65 * sw, 2.6 + .07 * math.sin(lt * 11), -4.08)
    P = pz(handL='grab', armR=(.5, .3, .7), handR='open', head=(.1, -.25, 0), torso=(.12, 0))
    return I.reach('mom50', pos, yaw, P, 'l', tip)
def hook_shot(lt, k, hook=True, c=None, tl=None):
    """FRAME 0 / LOOP: bright 1950s living room, sooty floral wallpaper; mom rubs a clean stripe into the soot with a pink
    dough ball; in the foreground a kid stares at camera, shocked, holding an open yellow can of dough"""
    c = c or cam(k, ((-.3, 2.15, 3.05), (-.15, 2.3, -2.4), 46), ((-.42, 2.1, 2.75), (-.2, 2.35, -2.4), 45), pb=1.0)
    sw = .3 + .7 * cl(lt / 2.8)
    S = HM(c, lt, True, sw)
    h = guy(S, 'mom50', M0, PI - .3, P=MOMRUB(lt, sw), expr='happy')
    pin(S, h, 'l', 'dough', 1.1, DOUGH[0])
    P = pz(armR=(1.2, .1, 1.1), handR='grab', armL=(1.0, .7, 1.7), handL='point', head=(-.12, -.3, .05), shrug=.8, lean=(-.06, 0.))
    h2 = guy(S, 'kc1', K0, .12, P=P, expr='shock', mouth=.7, eyes='wide', blink=0.0)
    pin(S, h2, 'r', 'canopen', 1.0, DOUGH[1])
    img = hmd(S, dof=(2.4, .05))
    if hook: img = hooktext(img, [('MADE TO', WHT), ('CLEAN WALLS?!', YEL)], lt if tl is None else tl, y=.11, settle=False)
    return img

# ================================================================== s01 This toy was made to clean your dirty walls. Seriously.
@shot('s01')
def s01(u, lt, Tn):
    t1 = Wd('s01', 'seriously', 2.4) - .1
    kk = cl(lt / max(Tn, .1))
    if lt < t1: return hook_shot(lt, kk)
    img = hook_shot(lt, kk, hook=False)
    return hooktext(img, [('SERIOUSLY.', YEL)], lt - t1, y=.11, settle=True)

# ================================================================== s02 A soap company in Cincinnati, Kutol, sells a soft dough that rubs coal soot off wallpaper.
NO = (-.4, 0, -1.2)
@shot('s02')
def s02(u, lt, Tn):
    t1 = Wd('s02', 'sells', 2.4) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((-.2, 3.8, 5.6), (.2, 3.6, -2.0), 46), ((-.1, 3.6, 4.8), (.2, 3.6, -2.0), 44), pb=1.0); S = OF5(c, lt, 'up')
        P = pz(armR=(1.3, .1, 1.0), handR='grab', armL=(.9, .4, 1.3), handL='open', head=(-.05, -.15, 0))
        h = guy(S, 'noah', NO, .25, P=ST(P, st), expr='happy', talk=True)
        pin(S, h, 'r', 'dough', 1.2)
        img = ofd(S)
        return datehit(img, 'CINCINNATI', st - .02, .3, YEL, 1.3)
    sw = .25 + .5 * cl(st / sd)
    c = cam(k, ((-.6, 3.0, .6), (.9, 2.6, -4.1), 46), ((-.3, 2.95, .1), (.9, 2.6, -4.1), 44), pb=1.0)
    S = HM(c, lt, True, sw)
    h = guy(S, 'mom50', M0, PI - .3, P=MOMRUB(lt, sw), expr='happy')
    pin(S, h, 'l', 'dough', 1.1)
    img = hmd(S, dof=(3.2, .05))
    return holo(img, S, (1.0, 4.6, -3.6), pan_big('', 'WALL CLEANER', None, YEL, WHT, '', None, 84), (460, 120), k=st / .12, col=YEL, top=10)

# ================================================================== s03 Back then, millions of homes burn coal. Business is great.
DD = (-1.0, 0, -2.2)
@shot('s03')
def s03(u, lt, Tn):
    t1 = Wd('s03', 'business', 1.9) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((-2.6, 3.0, 2.6), (-1.6, 2.2, -3.4), 44), ((-2.2, 2.9, 2.0), (-1.7, 2.2, -3.4), 42), pb=1.0)
        S = HM(c, lt, True, 0.0)
        P = pz(handR='grab', armL=(.5, .3, .7), head=(.15, .5, 0), torso=(.25, 0))
        DD3 = (-1.35, 0, -2.75)
        P = I.reach('dad50', DD3, -.9, P, 'r', (-1.95, .85, -3.2))
        h = guy(S, 'dad50', DD3, -.9, P=P, expr='nervous', look=(-.4, -.4))
        pin(S, h, 'r', 'dough', .7, '#141416')
        img = hmd(S, dof=(3.0, .05))
        return holo(img, S, (-2.0, 4.6, -3.4), pan_big('', 'COAL = SOOT', None, ORG, WHT, '', None, 84), (440, 120), k=st / .12, col=ORG, top=10)
    c = two(k, 6.8, 0, 2.9, 42, -1.0, 0); S = OF5(c, lt, 'up')
    for nm, pp, yy, P in I.handshake('boss', 'noah', (0, 0, -1.0), st):
        guy(S, nm, pp, yy, P=P, expr='laugh')
    img = ofd(S)
    return holo(img, S, (0, 4.4, -1.0), pan_big('', '$$$', None, GRN, GRN, '', None, 110), (300, 130), k=(st - .35) / .1, col=GRN, top=10)

# ================================================================== s04 Then homes switch to gas heating. No more soot.
@shot('s04')
def s04(u, lt, Tn):
    t1 = Wd('s04', 'no', 1.5) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((-2.4, 3.0, 2.4), (-1.8, 2.0, -3.6), 44), ((-2.1, 2.9, 1.9), (-1.9, 2.0, -3.6), 42), pb=1.0)
        S = HM(c, lt, False, 0.0, stove=False, heater=True)
        P = pz(handR='point', armL=(.4, .3, .6), head=(.1, .3, 0), torso=(.2, 0))
        P = I.reach('dad50', DD, -.7, P, 'r', (-1.8, .9, -3.6))
        guy(S, 'dad50', DD, -.7, P=P, expr='happy')
        img = hmd(S, dof=(3.0, .05))
        return holo(img, S, (-2.2, 4.4, -3.5), pan_big('', 'GAS HEAT', None, CYAN, WHT, '', None, 96), (400, 120), k=st / .12, col=CYAN, top=10)
    c = ccu(M0, k, .3, y=2.8, ty=.1); S = HM(c, lt, False, 0.0, stove=False, heater=True)
    h = guy(S, 'mom50', M0, .15, P=ST(pz(armR=(1.0, .3, 1.3), handR='grab', armL=(1.0, .3, 1.3), handL='open', head=(-.1, -.2, 0), shrug=.8), st), expr='nervous', talk=True)
    pin(S, h, 'r', 'dough', 1.1)
    img = hmd(S, dof=(2.7, .05))
    return holo(img, S, (M0[0], 4.1, M0[2]), pan_big('', 'NO SOOT', None, RED, RED, '', None, 100), (360, 120), k=st / .1, col=RED, top=10)

# ================================================================== s05 And new vinyl wallpaper? You just wipe it with water.
def MOMWIPE(lt, pos=M0, yaw=PI - .3):
    tip = (.95 + .25 * math.sin(lt * 5), 2.6 + .1 * math.cos(lt * 5), -4.08)
    P = pz(handR='grab', armL=(.5, .3, .7), handL='open', head=(.1, .25, 0), torso=(.12, 0))
    return I.reach('mom50', pos, yaw, P, 'r', tip)
@shot('s05')
def s05(u, lt, Tn):
    t1 = Wd('s05', 'water', 2.2) + .05
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((-1.0, 3.1, 1.8), (.9, 2.7, -4.1), 44), ((-.6, 3.0, 1.2), (.9, 2.7, -4.1), 42), pb=1.0)
        S = HM(c, lt, False, 0.0, stove=False, heater=True)
        h = guy(S, 'mom50', M0, PI - .3, P=MOMWIPE(lt), expr='happy')
        pin(S, h, 'r', 'cloth', 1.0)
        img = hmd(S, dof=(5.0, .05))
        return holo(img, S, (1.0, 4.7, -3.8), pan_big('', 'VINYL', None, CYAN, CYAN, '', None, 110), (340, 130), k=st / .12, col=CYAN, top=10)
    c = ccu(M0, k, -.3, y=2.8, ty=.1); S = HM(c, lt, False, 0.0, stove=False, heater=True)
    h = guy(S, 'mom50', M0, -.1, P=ST(pz(armR=(1.6, .3, .6), handR='grab', armL=(.4, .3, .6), head=(-.1, .2, .05)), st), expr='laugh', talk=True)
    pin(S, h, 'r', 'cloth', 1.0)
    img = hmd(S, dof=(2.7, .05))
    return holo(img, S, (M0[0], 4.1, M0[2]), pan_big('', 'JUST WATER', None, CYAN, WHT, '', None, 90), (420, 120), k=(st - .3) / .12, col=CYAN, top=10)

# ================================================================== s06 Sales crash. The company is heading down the drain.
BO = (.9, 0, -1.2)
@shot('s06')
def s06(u, lt, Tn):
    t1 = Wd('s06', 'the', 1.0) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((2.4, 4.2, 1.0), (2.6, 4.5, -4.1), 40), ((2.5, 4.4, .4), (2.6, 4.5, -4.1), 38), pb=1.0)
        S = OF5(c, lt, 'chart', shake=.03 * max(0, 1 - st * 3))
        img = ofd(S)
        return holo(img, S, (2.6, 5.9, -4.0), pan_big('', 'SALES CRASH', None, RED, RED, '', None, 90), (440, 120), k=st / .1, col=RED, top=10)
    c = ccu(BO, k, .3, y=1.9, ty=.05, d0=2.9, d1=2.6); S = OF5(c, lt, 'chart')
    P = I.kneel_sad(lt); P['head'] = (-.15, 0, 0)
    guy(S, 'boss', BO, -.2, P=P, expr='sad')
    img = ofd(S, dof=(2.6, .05))
    return bubble(img, S, (BO[0], 2.7, BO[2]), 'DOWN THE DRAIN', k=st / .08, col=RED, sz=40)

# ================================================================== s07 Young Joe McVicker is sent in to save it.
JO = (-.6, 0, -1.0)
@shot('s07')
def s07(u, lt, Tn):
    t1 = Wd('s07', 'sent', 1.1) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((-.6, 3.3, 5.8), (0, 2.6, -2.0), 46), ((-.4, 3.1, 5.0), (0, 2.6, -2.0), 44), pb=1.0); S = OF5(c, lt, 'chart')
        a = I.walk(st, 0, .7, (-2.6, 0, -1.3), JO, .4)
        guy(S, 'joe', a[0], a[1], P=a[2], expr='determined')
        P = I.kneel_sad(lt); guy(S, 'boss', (1.0, 0, -1.35), -.4, P=P, expr='sad')
        img = ofd(S)
        return holo(img, S, (JO[0], 4.6, JO[2]), pan_big('', 'JOE', None, YEL, YEL, '', None, 110), (300, 130), k=st / .12, col=YEL, top=10)
    c = ccu(JO, k, -.3, y=2.75, ty=.1); S = OF5(c, lt, 'chart')
    guy(S, 'joe', JO, .3, P=ST(pz(armR=(2.3, .3, 1.3), handR='fist', armL=(.3, .3, .6), handL='fist', head=(-.1, 0, 0)), st), expr='determined', talk=True)
    img = ofd(S, dof=(2.7, .05))
    return holo(img, S, (JO[0], 4.1, JO[2]), pan_big('', 'SAVE IT', None, GRN, GRN, '', None, 100), (360, 120), k=(st - .3) / .1, col=GRN, top=10)

# ================================================================== s08 Then his sister-in-law Kay, a nursery school teacher, reads a weird tip: kids can make crafts with wallpaper cleaner.
KY = (.2, 0, -.4)
@shot('s08')
def s08(u, lt, Tn):
    t1 = Wd('s08', 'reads', 2.6) - .1; t2 = Wd('s08', 'kids', 4.0) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = cam(k, ((-.8, 3.2, 5.0), (0, 2.6, -1.6), 46), ((-.5, 3.0, 4.2), (0, 2.6, -1.6), 44), pb=1.0); S = CL5(c, lt)
        guy(S, 'kay', KY, .15, P=ST(pz(armR=(1.0, .4, 1.4), handR='open', armL=(.5, .3, .7), head=(-.05, -.15, 0)), st), expr='happy', talk=True)
        img = cld(S)
        return holo(img, S, (KY[0], 4.4, KY[2]), pan_big('', 'KAY · TEACHER', None, PINK, WHT, '', None, 80), (460, 120), k=st / .12, col=PINK, top=10)
    if i == 1:
        c = ccu(KY, k, .3, y=2.8, ty=.1, d0=3.2, d1=2.8); S = CL5(c, lt)
        h = guy(S, 'kay', KY, 0.0, P=ST(PAPERP('kay', KY, 0.0, 1.72), st), expr='neutral', look=(0, -.4))
        held_news(S, h)
        return cld(S, dof=(2.8, .05))
    c = ccu(KY, k, -.3, y=2.75, ty=.1, d0=2.7, d1=2.4); S = CL5(c, lt)
    h = guy(S, 'kay', KY, 0.0, P=ST(PAPERP('kay', KY, 0.0, 1.6), st), expr='shock', eyes='wide', mouth=.5)
    held_news(S, h)
    img = cld(S, dof=(2.6, .05))
    return holo(img, S, (KY[0], 4.1, KY[2]), pan_big('', 'CRAFTS?!', None, YEL, YEL, '', None, 100), (380, 120), k=st / .1, col=YEL, top=10)

# ================================================================== s09 She tries it in class. The kids won't give it back.
@shot('s09')
def s09(u, lt, Tn):
    t1 = Wd('s09', 'the', 1.2) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((.3, 3.4, 4.2), (0, 1.6, -1.9), 46), ((.2, 3.2, 3.5), (0, 1.6, -1.9), 44), pb=1.0); S = CL5(c, lt)
        for nm, pp, yy, P in I.group_jump(['kc1', 'kc2'], (0, 0, -.7), st, .15, gap=1.1, h=.5):
            guy(S, nm, pp, yy, P=P, expr='laugh')
        h = guy(S, 'kay', (0, 0, -2.95), 0.0, P=ST(HOLDB, st), expr='laugh')
        pin(S, h, 'r', 'dough', 1.3, BEIGE)
        img = cld(S)
        return holo(img, S, (0, 4.0, -1.0), pan_big('', 'THEY LOVE IT', None, GRN, GRN, '', None, 90), (440, 120), k=st / .12, col=GRN, top=10)
    c = two(k, 6.4, 0, 2.6, 42, -.4, .25); S = CL5(c, lt)
    P = pz(handR='grab', handL='grab', head=(.05, .2, 0), torso=(-.05, 0))
    P = I.reach('kc2', (-.7, 0, -.5), .3, P, 'r', (-.62, 1.35, -.08)); P = I.reach('kc2', (-.7, 0, -.5), .3, P, 'l', (-.82, 1.35, -.08))
    guy(S, 'kc2', (-.7, 0, -.5), .3, P=P, expr='angry')
    dough(S, (-.72, 1.35, -.02), BEIGE, 1.6)
    guy(S, 'kay', (.95, 0, -.9), -.4, P=ST(pz(armR=(1.3, -.1, .3), handR='open', armL=(.4, .3, .6), head=(-.1, .2, 0)), st), expr='laugh', talk=True)
    img = cld(S)
    return bubble(img, S, (-.7, 2.6, -.5), 'MINE!', k=(st - .2) / .08, col=YEL, sz=46)

# ================================================================== s10 Joe turns it into a toy and picks a name: Rainbow Modeling Compound. Catchy.
@shot('s10')
def s10(u, lt, Tn):
    t1 = Wd('s10', 'rainbow', 2.2) - .1; t2 = Wd('s10', 'catchy', 3.8) - .05
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = ccu(JO, k, .3, y=2.75, ty=.1); S = OF5(c, lt, 'up')
        h = guy(S, 'joe', JO, .2, P=ST(I.reach('joe', JO, .2, pz(handR='grab', armL=(.3, .3, .6), head=(-.1, .1, 0)), 'r', (JO[0] + .38, 2.55, JO[2] + .45)), st), expr='happy', talk=True)
        pin(S, h, 'r', 'canopen', 1.2, BEIGE)
        img = ofd(S, dof=(2.7, .05))
        return holo(img, S, (JO[0], 4.1, JO[2]), pan_big('', 'A TOY!', None, GRN, GRN, '', None, 100), (340, 120), k=st / .1, col=GRN, top=10)
    if i == 1:
        c = two(k, 6.6, 0, 2.9, 42, -.9, .25); S = OF5(c, lt, 'up')
        h = guy(S, 'joe', JO, .3, P=ST(pz(armR=(1.6, .6, 1.6), handR='open', armL=(1.6, .6, 1.6), handL='open', head=(-.15, 0, 0)), st), expr='excited', talk=True)
        guy(S, 'noah', (1.1, 0, -1.2), -.4, P=pz(armL=(.4, .3, .6), armR=(.4, .3, .6), head=(0, -.3, 0)), expr='neutral', look=(-.6, 0))
        img = ofd(S)
        return holo(img, S, (0, 4.6, -1.0), pan_big('', 'RAINBOW MODELING COMPOUND', None, YEL, YEL, '', None, 70), (560, 130), k=st / .12, col=YEL, top=10)
    c = ccu((1.1, 0, -1.2), k, -.3, y=2.8, ty=.1); S = OF5(c, lt, 'up')
    guy(S, 'noah', (1.1, 0, -1.2), -.2, P=ST(pz(armL=(.4, .3, .6), armR=(.4, .3, .6), head=(0, .1, 0)), st), expr='neutral', look=(0, 0))
    img = ofd(S, dof=(2.7, .05))
    return bubble(img, S, (1.1, 3.6, -1.2), 'CATCHY.', k=st / .08, col=CYAN, sz=46)

# ================================================================== s11 Kay and her husband say: nope. Call it Play-Doh.
RB = (1.0, 0, -.9)
@shot('s11')
def s11(u, lt, Tn):
    t1 = Wd('s11', 'call', 1.6) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = two(k, 6.6, 0, 2.9, 42, -.6, .1); S = CL5(c, lt)
        for nm, pp, yy in (('kay', (-.8, 0, -.7), .25), ('dad50', RB, -.25)):
            P = pz(armL=(.4, .3, .6), armR=(1.4, .1, .3), handR='point', head=(0, .35 * math.sin(lt * 9), 0))
            guy(S, nm, pp, yy, P=P, expr='smug')
        img = cld(S)
        return bubble(img, S, (0, 3.6, -.8), 'NOPE.', k=(st - .2) / .08, col=RED, sz=50)
    c = ccu((-.8, 0, -.7), k, .3, y=2.75, ty=.1); S = CL5(c, lt)
    guy(S, 'kay', (-.8, 0, -.7), .1, P=ST(pz(armR=(2.6, .3, .3), handR='point', armL=(.4, .3, .6), head=(-.15, 0, 0)), st), expr='excited', talk=True)
    img = cld(S, dof=(2.7, .05))
    return holo(img, S, (-.8, 4.1, -.7), pan_big('', 'PLAY-DOH', None, YEL, YEL, '', None, 110), (420, 140), k=(st - .2) / .1, col=YEL, top=10)

# ================================================================== s12 Then Joe makes a deal with Captain Kangaroo, a giant kids' TV star: show it on air, keep two percent of sales.
HO = (-.15, 0, -.6)
@shot('s12')
def s12(u, lt, Tn):
    t1 = Wd('s12', 'show', 3.2) - .1; t2 = Wd('s12', 'keep', 4.9) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = cam(k, ((.3, 3.1, 4.6), (.1, 2.8, -1.4), 44), ((.2, 3.0, 3.6), (.1, 2.8, -1.4), 42), pb=1.0); S = STG(c, lt, 'kidstv', False)
        h = guy(S, 'host', HO, .1, P=ST(I.reach('host', HO, .1, pz(handR='grab', armL=(1.0, .6, 1.6), handL='open', head=(-.1, -.1, 0)), 'r', (HO[0] + .4, 2.55, HO[2] + .45)), st), expr='laugh', talk=True)
        pin(S, h, 'r', 'canopen', 1.2, DOUGH[0])
        img = stgd(S, dof=(3.0, .05))
        return holo(img, S, (HO[0], 4.6, HO[2]), pan_big('', 'KIDS TV STAR', None, YEL, WHT, '', None, 84), (440, 120), k=st / .12, col=YEL, top=10)
    if i == 1:
        c = cam(k, ((0, 3.0, 5.2), (0, 2.2, -2.5), 46), ((0, 2.9, 4.4), (0, 2.2, -2.5), 44), pb=1.0); S = CRW(c, lt, 1.0)
        for nm, pp, yy, P in I.group_jump(['kc1', 'kc2'], (0, 0, .4), st, .1, gap=1.0, h=.6):
            guy(S, nm, pp, yy, P=P, expr='laugh')
        img = crwd(S)
        return holo(img, S, (0, 5.0, -2.0), pan_big('', 'ON AIR', None, RED, RED, '', None, 110), (360, 130), k=st / .12, col=RED, top=10)
    c = two(k, 6.6, 0, 2.9, 42, -.6, 0); S = STG(c, lt, 'kidstv', False)
    for nm, pp, yy, P in I.handshake('joe', 'host', (0, 0, -.6), st):
        guy(S, nm, pp, yy, P=P, expr='laugh')
    img = stgd(S)
    return holo(img, S, (0, 4.4, -.6), pan_big('', '2% OF SALES', None, GRN, GRN, '', None, 96), (440, 120), k=(st - .3) / .12, col=GRN, top=10)

# ================================================================== s13 Sales explode. Nearly three million dollars in one year.
@shot('s13')
def s13(u, lt, Tn):
    t1 = Wd('s13', 'nearly', 1.0) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((2.4, 4.2, 1.0), (2.6, 4.5, -4.1), 40), ((2.5, 4.4, .4), (2.6, 4.5, -4.1), 38), pb=1.0); S = OF5(c, lt, 'up')
        img = ofd(S)
        return holo(img, S, (2.6, 5.9, -4.0), pan_big('', 'BOOM!', None, GRN, GRN, '', None, 110), (320, 130), k=st / .1, col=GRN, top=10)
    c = two(k, 7.8, 0, 2.9, 44, -.6, 0); S = OF5(c, lt, 'up')
    for nm, pp, yy, P in I.group_jump(['noah', 'joe', 'boss'], (0, 0, -.7), st, .15, gap=1.0):
        guy(S, nm, pp, yy, P=P, expr='laugh')
    I.money_burst(S, (0, -.3, -2.3), st, .2)
    img = ofd(S)
    return holo(img, S, (0, 4.8, -.7), pan_big('', '$3 MILLION', None, GRN, GRN, '', None, 100), (440, 130), k=(st - .3) / .12, col=GRN, top=10)

# ================================================================== s14 Today, more than two billion cans sold. Hasbro even trademarked its smell.
KA = (-.8, 0, -.4); KB = (.9, 0, -.6)
@shot('s14')
def s14(u, lt, Tn):
    t1 = Wd('s14', 'hasbro', 2.0) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((-.3, 3.2, 5.6), (0, 2.0, -1.2), 46), ((-.2, 3.0, 4.6), (0, 2.0, -1.2), 44), pb=1.0); S = KN(c, lt)
        h = guy(S, 'kidnow', KA, .3, P=ST(HOLDB, st), expr='laugh')
        pin(S, h, 'r', 'canopen', 1.2, DOUGH[2])
        h2 = guy(S, 'kidnow2', KB, -.3, P=ST(pz(armR=(1.3, .1, 1.0), handR='grab', armL=(1.0, .6, 1.6), handL='open'), st), expr='happy')
        pin(S, h2, 'r', 'dough', 1.4, DOUGH[0])
        for r_ in range(4):
            for j in range(4 - r_): can(S, (-.45 + .3 * j + .15 * r_, .36 * r_, -2.2), 1.1, col=DOUGH[(j + r_) % 5])
        img = knd(S)
        return holo(img, S, (0, 4.4, -.6), pan_big('', '2 BILLION CANS', None, YEL, YEL, '', None, 84), (460, 120), k=st / .12, col=YEL, top=10)
    c = ccu(KA, k, .3, y=2.3, ty=-.1, d0=2.6, d1=2.2); S = KN(c, lt)
    P = pz(handR='grab', armL=(.4, .3, .6), head=(.3, 0, 0))
    P = I.reach('kidnow', KA, .2, P, 'r', (KA[0] + .05, 2.0, KA[2] + .38))
    h = guy(S, 'kidnow', KA, .2, P=P, expr='happy', eyes='closed')
    pin(S, h, 'r', 'canopen', 1.1, DOUGH[2])
    img = knd(S, dof=(2.3, .05))
    return holo(img, S, (KA[0], 3.5, KA[2]), pan_big('', 'ITS SMELL ™', None, PINK, PINK, '', None, 90), (420, 120), k=(st - .3) / .12, col=PINK, top=10)

# ================================================================== s15 Two billion cans, its own smell... and it all started because this toy... -> LOOP to frame 0
@shot('s15')
def s15(u, lt, Tn):
    t1 = Wd('s15', 'and', 2.4) - .05
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = two(k, 7.0, 0, 2.8, 44, -.4, 0); S = KN(c, lt)
        for nm, pp, yy, P in I.group_jump(['kidnow', 'kidnow2'], (0, 0, -.6), st, .1, gap=1.6):
            guy(S, nm, pp, yy, P=P, expr='laugh')
        I.confetti(S, (0, 0, -.6), st, .1)
        img = knd(S)
        return holo(img, S, (0, 4.2, -.6), pan_big('', 'TRUE STORY', None, GRN, GRN, '', None, 96), (440, 120), k=st / .12, col=GRN, top=10)
    kk = cl(st / sd)
    c = cam(kk, ((-.1, 2.25, 3.5), (-.09, 2.3, -2.4), 47), ((-.27, 2.17, 3.1), (-.15, 2.32, -2.4), 46), pb=1.0)
    return hook_shot(lt - Tn, 0.0, hook=(Tn - lt < .55), c=c, tl=0.0)
