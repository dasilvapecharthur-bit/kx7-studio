# ================================================================== ep27 Samsung: started by selling dried fish (v5)
import lego_sets as LG
SUNENV = dict(V3.TROPIC, sun=(.42, .78, .45))
def cypress(S, x, z, h=5.5):
    S.rs.ell(V(x, h * .55, z), V(.55, h * .5, .55), M('#2a5a2e', .05))
    S.rs.cap(V(x, 0, z), V(x, .6, z), .12, M('#4a3020', .2))
def hills(S, z=-26.0):
    def f():
        for k in range(6):
            x = -30 + k * 12
            S.rs.ell(V(x, -2.0, z - (k % 2) * 4), V(9.0, 7.0 + (k % 3), 4.0), M(('#6a9a4a', '#5a8e42', '#7aa452')[k % 3], .03))
        for k in range(8): cypress(S, -18 + k * 5.2, z + 6 + (k % 2), 4.0 + (k % 3))
    snc(S, f)
def yard16(S, t=0.0, car=True, tr=True, hood=1.0):
    """bright Italian factory courtyard 1960s: ochre facade with windows + gate, cypresses + hills behind, cobbles"""
    def back():
        sbox(S, (0, 3.0, -6.2), (12, 3.0, .25), '#e2b264', .05)
        sbox(S, (0, 6.1, -6.0), (12.2, .18, .45), '#b8603a', .1)
        for x in (-8.4, -5.6, 5.6, 8.4):
            for y in (2.1, 4.5):
                sbox(S, (x, y, -5.93), (.75, .8, .03), '#5a7a9a', .7, em=.05)
                sbox(S, (x, y, -5.9), (.04, .8, .04), '#f4ecd8', .2); sbox(S, (x, y, -5.9), (.75, .04, .04), '#f4ecd8', .2)
                sbox(S, (x, y - .86, -5.85), (.85, .06, .1), '#f4ecd8', .2)
        sbox(S, (0, 2.0, -5.95), (2.0, 2.0, .05), '#7a5236', .3)
        S.rs.cvx(V(0, 4.0, -5.95), _cyl(2.0, .06, 16), M('#e8c888', .1), Rx(PI / 2))
        sbox(S, (0, 4.75, -5.88), (1.6, .3, .04), '#f4ecd8', .2)
        for x in (-3.2, 3.2): S.rs.cap(V(x, 0, -5.7), V(x, 5.6, -5.7), .05, M('#2a2a2e', .5))
        for x, c in ((-3.2, '#2a8a3a'), (3.2, '#c82a2a')): sbox(S, (x + .4, 5.2, -5.7), (.4, .28, .01), c, .2)
        for k in range(5): cypress(S, -11 + k * 5.5, -9.0, 6.0 + (k % 2))
    snc(S, back)
    hills(S)
    if tr: tractor(S, (-3.0, 0, -2.6), .5, '#2a62c8', 1.15)
    if car: sportscar(S, (1.9, 0, -3.3), -.35, '#d81e1e', hood, 1.0)
def yard_ground():
    a = r3.hexc('#c8b49a'); b = r3.hexc('#b8a48a')
    def f(x, z):
        n = _hash(np.floor(x / .9), np.floor(z / .6), 7.0)
        col = np.where((n < .5)[:, None], a[None], b[None]) * (.92 + .1 * n)[:, None]
        return col.astype(np.float32)
    return f
from sets_c2 import _hash
def YD(c, lt, **kw):
    S = V3.scene_v3(c, SUNENV, lt=lt, look='day'); S.look = dict(base='day', expo=1.12, amb=.72); yard16(S, lt, **kw); return S
def ydd(S, dof=None): return done(S, yard_ground(), dof)

SBLUE = '#1e3ea8'
PM.CAST.update({
 'lee':  dict(skin='#ecc8a0', hair='#141210', top='#4a3a2a', pants='#2a2420', shoes='#1e1612', glasses=False, hairstyle='slick', beard=None, detail='crew', tie='#8a2a2a',
              tuck=True, h=.98, w=1.0, jaw=1.0, seed=2701),
 'kun':  dict(skin='#f0cfa8', hair='#1a1614', top='#2a2e3a', pants='#24242c', shoes='#1e1612', glasses=False, hairstyle='slick', beard=None, detail='crew', tie='#2a5ab8',
              tuck=True, h=1.0, w=1.04, jaw=1.06, seed=2702),
 'wk1':  dict(skin='#eec8a2', hair='#1a1410', top='#5a7a9a', pants='#3a3a44', shoes='#1e1612', glasses=False, hairstyle='wavy', beard=None, detail='crew',
              h=.98, w=.98, jaw=.98, seed=2703),
 'wk2':  dict(skin='#e8c09a', hair='#241a14', top='#5a7a9a', pants='#3a3a44', shoes='#1e1612', glasses=False, hairstyle='slick', beard=None, detail='crew',
              h=1.02, w=1.02, jaw=1.0, seed=2704),
 'eng':  dict(skin='#ecc4a0', hair='#1e1812', top='#c8c4b8', pants='#3a3a44', shoes='#1e1612', glasses=False, hairstyle='wavy', beard=None, detail='crew', tie='#3a5a8a',
              tuck=True, h=.96, w=.98, jaw=.98, seed=2705),
})
PH.update(lee=.4, kun=1.0, wk1=1.6, wk2=.7, eng=1.3)

# ---------------- textures
_old26 = _tex26
def _bwtv():
    im = Image.new('RGB', (400, 300), (40, 40, 44)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 400, 300), fill=(150, 150, 150)); d.ellipse((140, 50, 260, 170), fill=(225, 225, 225))
    d.rectangle((120, 170, 280, 300), fill=(90, 90, 90))
    for y in range(0, 300, 6): d.line((0, y, 400, y), fill=(120, 120, 120), width=1)
    return im
def _upchart():
    W_, H_ = 600, 340; im = Image.new('RGB', (W_, H_), (240, 236, 224)); d = ImageDraw.Draw(im)
    d.text((W_ / 2, 40), 'PHONES SOLD', font=fnt(44, 'black'), fill=(30, 40, 80), anchor='mm')
    d.line([(60, 305), (170, 290), (260, 250), (360, 190), (460, 130), (550, 70)], fill=(30, 160, 60), width=12)
    return im
def _tex26(kind):
    if kind == 'ss': return SX._sign_img('SAMSUNG ELECTRONICS', (1280, 240), (30, 62, 168), (250, 250, 250), fs=72, border=(250, 250, 250))
    if kind == 'gumi': return SX._sign_img('SAMSUNG · GUMI FACTORY', (1280, 240), (30, 62, 168), (250, 250, 250), fs=70, border=(250, 250, 250))
    if kind == 'store': return SX._sign_img('SAMSUNG · DAEGU 1938', (1280, 240), (120, 40, 30), (255, 220, 120), fs=78, border=(255, 220, 120))
    if kind == 'qf': return SX._sign_img('QUALITY FIRST', (1280, 240), (200, 30, 30), (250, 250, 250), fs=110, border=(250, 250, 250))
    if kind == 'bw': return _bwtv()
    if kind == 'up': return _upchart()
    return _old26(kind)
def _scr26(kind):
    if kind == 'kutol': return tex26(SIGN[0])
    if kind in ('wall', 'crash', 'up', 'bw'): return tex26(kind)
    return tex(kind)

# ---------------- props
def dfish(S, p, R=None, s=1.0, hang=True):
    """dried fish hanging by its tail from point p (tail up), flat side to camera"""
    R = np.eye(3) if R is None else R; O = V(*p)
    for a in (.55, -.55): S.rs.box(O + R @ V(.03 * (1 if a > 0 else -1) * s, -.01 * s, 0), V(.055, .03, .008) * s, M('#7a5a32', .3), R @ Rz(a))
    S.rs.ell(O + R @ V(0, -.06 * s, 0), V(.03, .05, .016) * s, M('#8a8274', .4))
    S.rs.ell(O + R @ V(0, -.24 * s, 0), V(.08, .19, .024) * s, M('#a8a090', .45))
    S.rs.ell(O + R @ V(.035 * s, -.24 * s, .004 * s), V(.04, .17, .024) * s, M('#5e5a54', .4))
    S.rs.ell(O + R @ V(-.025 * s, -.37 * s, .022 * s), V(.018, .018, .008) * s, M('#141418', .6))
def hfish(S, h, side='r', s=1.0):
    a = np.asarray(hand(h, side, (0, .02, .06))); dfish(S, (a[0], a[1] + .02, a[2] + .02), None, s)
def fishline(S, x0, x1, y, z, n=7, s=.9):
    def f():
        S.rs.cap(V(x0, y, z), V(x1, y, z), .01, M('#c8b48a', .2))
        for j in range(n): dfish(S, (x0 + (x1 - x0) * (j + .5) / n, y, z), Ry(.3 * (j % 3 - 1)), s)
    snc(S, f)
def noodles(S, p, s=1.0):
    S.rs.box(V(p[0], p[1] + .05 * s, p[2]), V(.2, .05, .06) * s, M('#e2c88e', .3)); S.rs.box(V(p[0], p[1] + .05 * s, p[2]), V(.03, .055, .065) * s, M('#c8282a', .3))
def sphone(S, h, side='r', s=1.0):
    a = np.asarray(hand(h, side, (0, .08, .07)))
    sbox(S, (a[0], a[1] + .1 * s, a[2] + .03), (.075 * s, .15 * s, .012 * s), '#18181c', .7)
    sbox(S, (a[0], a[1] + .1 * s, a[2] + .03 + .014 * s), (.066 * s, .138 * s, .002), '#5aa8f0', .3, em=.9)
def oldphone(S, p, R=None, s=1.0, scr='#8ab83a'):
    R = np.eye(3) if R is None else R; O = V(*p)
    S.rs.box(O, V(.05, .11, .025) * s, M('#3a3a40', .5), R)
    S.rs.box(O + R @ V(0, .05 * s, .026 * s), V(.035, .025, .003) * s, M(scr, .3, .4 if scr == '#8ab83a' else 0.0), R)
    for j in range(3): S.rs.box(O + R @ V(0, (-.02 - .025 * j) * s, .026 * s), V(.035, .008, .003) * s, M('#7a7a82', .5), R)
    S.rs.cap(O + R @ V(.03 * s, .11 * s, 0), O + R @ V(.03 * s, .18 * s, 0), .008 * s, M('#1a1a1e', .5))
def hphone(S, h, side='r', s=1.0, scr='#8ab83a'):
    a = np.asarray(hand(h, side, (0, .08, .07))); oldphone(S, (a[0], a[1] + .1 * s, a[2] + .03), None, s, scr)
def sledge(S, h, side='r', up=True):
    a = (np.asarray(hand(h, 'r', (0, 0, 0))) + np.asarray(hand(h, 'l', (0, 0, 0)))) / 2
    d = np.array((.55, .65, -.5)) if up else np.array((-.1, -.35, .75)); d = d / np.linalg.norm(d)
    b = a + d * .85; e = a - d * .12
    S.rs.cap(V(*e), V(*b), .035, M('#a8743a', .3))
    S.rs.ell(V(*b), V(.2, .12, .12), M('#4a4a52', .8))
def band(S, h):
    if 'head' not in h: return
    hd = np.asarray(h['head']); S.rs.ell(V(hd[0], hd[1] + .3, hd[2]), V(.26, .045, .26), M('#f4f4f4', .3))
    stbox(S, (hd[0], hd[1] + .3, hd[2] + .25), (.17, .04, .01), '#ffffff', tex26('qf'), em=.3)
PILE = (.0, 0, -3.0)
def pile(S, p=PILE, n=190, r=1.6):
    def f():
        rng = random.Random(27)
        for j in range(n):
            u = rng.random(); rr = r * u ** .6; a = rng.uniform(0, 2 * PI)
            x = p[0] + math.cos(a) * rr; z = p[2] + math.sin(a) * rr * .6; y = (1 - rr / r) ** .8 * 1.7 + rng.uniform(0, .1)
            R = Ry(rng.uniform(0, PI)) @ Rx(rng.uniform(-1.4, 1.4))
            if j % 6 == 0: S.rs.box(V(x, y + .1, z), V(.2, .1, .16), M('#d8d4c8', .4), R)        # fax machine
            else: oldphone(S, (x, y + .1, z), R, 1.6)
    snc(S, f)
def tvset(S, p, k=1.0):
    sbox(S, (p[0], p[1] + .32, p[2]), (.42, .32, .3), '#6a4a2a', .4)
    stbox(S, (p[0] - .06, p[1] + .34, p[2] + .31), (.3, .24, .01), '#ffffff', tex26('bw'), em=.6 * k)
    for j in range(2): S.rs.ell(V(p[0] + .31, p[1] + .45 - j * .16, p[2] + .31), V(.04, .04, .02), M('#c8c8c8', .6))
    for sx in (-1, 1): S.rs.cap(V(p[0] + sx * .1, p[1] + .64, p[2]), V(p[0] + sx * .35, p[1] + 1.05, p[2]), .01, M('#c8c8d0', .8))

# ---------------- sets
def _deskdeck(S, p, s=1.0, col=None, lid=None, open_=False, fill=None): oldphone(S, (p[0], p[1] + .03, p[2]), Rx(-PI / 2), 1.2)
def _fshoe(S, p, s=1.0, col=None, R=None):
    for j in range(3): oldphone(S, (p[0] - .12 + j * .12, p[1] + .03, p[2]), Rx(-PI / 2), 1.1)
def _flast(S, p, col=None): sbox(S, (p[0], p[1] + .12, p[2]), (.18, .12, .14), '#d8d4c8', .4)
def _ftex(kind): return tex26('gumi') if kind == 'sign' else tex24(kind)
def SHOP(c, lt, expo=.92):
    S = V4.scene_int(c, lt); S.look = dict(V4.LOOK_INT, expo=expo); CS.store26(S, lt, False, False)
    snc(S, lambda: stbox(S, (0, 6.6, -4.06), (2.55, .5, .02), '#ffffff', tex26('store'), em=.4))
    fishline(S, -2.3, 2.3, 3.55, -3.3, 9, .95)
    fishline(S, -6.0, -3.2, 3.2, -3.85, 5, .8); fishline(S, 3.2, 6.0, 3.2, -3.85, 5, .8)
    def cnt():
        for j in range(4): noodles(S, (-2.0 + j * .45, 1.47, -2.5), 1.0)
        for j in range(3): dfish(S, (.6 + j * .35, 1.9, -2.55), Rz(PI / 2 - .2), .9)
        for (x, z) in ((-2.6, -1.1), (2.6, -1.2)):
            sbox(S, (x, .35, z), (.45, .35, .35), '#8a5a32', .3)
            for j in range(4): dfish(S, (x - .3 + j * .2, .72, z), Rz(PI / 2) @ Rx(-PI / 2), .8)
    snc(S, cnt)
    _al(S, (0, 5.5, 1.5), '#fff0d8', .65, 9); _al(S, (-3, 4, -1), '#ffe0b0', .5, 6)
    return S
def shopd(S, dof=None): return done(S, CS.wood_floor(), dof)
def YARD(c, lt, burn=0.0, expo=1.12, qf=True):
    S = V3.scene_v3(c, SUNENV, lt=lt, look='day'); S.look = dict(base='day', expo=expo, amb=.72); yard16(S, lt, car=False, tr=False)
    if qf: snc(S, lambda: stbox(S, (0, 4.75, -5.8), (1.8, .34, .02), '#ffffff', tex26('qf'), em=.3))
    pile(S)
    if burn > 0:
        LG.fire(S, (PILE[0], .4, PILE[2]), lt, 1.4 * burn, 1.6, 3, 9)
        _al(S, (PILE[0], 1.6, PILE[2] + 1.0), '#ff8a30', 1.1 * burn, 8)
    return S

# ---------------- hook (frame 0 / loop): Lee holds up a dried fish in his 1938 shop, a modern guy shocked behind with a smartphone
C0 = (-.35, 0, .55); P0 = (.80, 0, -.35)
def LHOLD(lt):
    P = pz(handR='grab', armL=(1.2, .5, 1.5), handL='point', head=(-.12, -.15, .05), shrug=.4, lean=(-.04, 0.))
    return I.reach('lee', C0, .2, P, 'r', (C0[0] + .5, 2.95, C0[2] + .5))
def GHOLD(lt):
    P = pz(handR='grab', armL=(1.6, .6, 1.2), handL='open', head=(-.1, .15, 0), shrug=.6)
    return I.reach('tr', P0, -.35, P, 'r', (P0[0] - .12, 1.9, P0[2] + .6))
def hook_shot(lt, k, hook=True, c=None, tl=None):
    c = c or cam(k, ((-.05, 2.6, 3.8), (.05, 2.4, -2.4), 46), ((-.12, 2.56, 3.45), (.05, 2.42, -2.4), 45), pb=1.0)
    S = SHOP(c, lt, expo=1.0)
    hc = guy(S, 'lee', C0, .2, P=LHOLD(lt), expr='excited', mouth=.5, blink=0.0); hfish(S, hc, 'r', 1.5)
    hp = guy(S, 'tr', P0, -.35, P=GHOLD(lt), expr='shock', eyes='wide', mouth=.6, blink=0.0); sphone(S, hp, 'r', 1.3)
    img = shopd(S, dof=(3.4, .05))
    if hook: img = hooktext(img, [('SAMSUNG SOLD', WHT), ('DRIED FISH?!', YEL)], lt if tl is None else tl, y=.11, settle=False)
    return img

# s01 Samsung started by selling... dried fish.
@shot('s01')
def s01(u, lt, Tn):
    return hook_shot(lt, cl(lt / max(Tn, .1)))

# s02 Yes, the company that made the phone in your pocket... sold fish.
K0 = (0, 0, -.4)
@shot('s02')
def s02(u, lt, Tn):
    t1 = Wd('s02', 'sold', 2.4) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = ccu(K0, k, .3, y=2.6, ty=.0); S = KN24(c, lt)
        P = I.reach('tr', K0, 0.0, pz(handR='grab', armL=(.5, .3, .8), head=(.15, 0, 0)), 'r', (K0[0] + .3, 1.85, K0[2] + .45))
        h = guy(S, 'tr', K0, 0.0, P=P, expr='happy', mouth=.3); sphone(S, h, 'r', 1.3)
        img = kn24d(S, dof=(2.6, .05))
        return holo(img, S, (0, 4.0, -.4), pan_big('', 'YOUR PHONE', None, CYAN, WHT, '', None, 96), (440, 120), k=st / .1, col=CYAN, top=10)
    c = cam(k, ((.1, 3.0, 2.6), (0, 2.4, -3.3), 44), ((.0, 2.9, 2.0), (0, 2.4, -3.3), 42), pb=1.0); S = SHOP(c, lt)
    img = shopd(S, dof=(3.4, .05))
    return holo(img, S, (0, 4.4, -3.3), pan_big('', 'FISH.', None, YEL, YEL, '', None, 100), (360, 130), k=st / .08, col=YEL, top=10)

# s03 Korea. 1938. Lee Byung-chul opens a tiny shop with forty workers.
@shot('s03')
def s03(u, lt, Tn):
    t1 = Wd('s03', 'opens', 2.0) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((.0, 3.4, 6.6), (0, 2.4, -2.0), 48), ((.0, 3.0, 5.6), (0, 2.4, -2.0), 46), pb=1.0); S = SHOP(c, lt)
        guy(S, 'lee', (-.9, 0, -.2), .3, P=ST(pz(armR=(2.2, .5, .9), handR='point', head=(-.15, .2, 0)), st), expr='happy', talk=True)
        img = shopd(S)
        return datehit(img, 'KOREA 1938', st - .02, .3, YEL, 1.4)
    c = two(k, 6.8, 0, 2.6, 44, -.4, 0); S = SHOP(c, lt)
    for nm, pp, yy, P in I.handshake('lee', 'wk1', (0, 0, -.4), st):
        guy(S, nm, pp, yy, P=P, expr='happy')
    guy(S, 'wk2', (1.35, 0, -1.6), -.4, P=ST(pz(armR=(2.6, .5, .5), handR='open', head=(-.1, -.2, 0)), st), expr='laugh')
    img = shopd(S)
    return holo(img, S, (0, 4.5, -.4), pan_big('', '40 WORKERS', None, YEL, YEL, '', None, 100), (420, 130), k=st / .08, col=YEL, top=10)

# s04 Dried fish. Groceries. Noodles. He calls it Samsung: three stars.
LC = (.3, 0, .2)
def LCP(lt, side='r'):
    return I.reach('lee', LC, -.1, pz(handR='grab', armL=(1.2, .5, 1.5), handL='point', head=(-.1, -.1, 0)), 'r', (LC[0] + .35, 2.1, LC[2] + .45))
@shot('s04')
def s04(u, lt, Tn):
    t1 = Wd('s04', 'noodles', 1.4) - .1; t2 = Wd('s04', 'he', 2.0) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    c = ccu(LC, (lt / max(Tn, .1)), -.3, y=2.6, ty=.0); S = SHOP(c, lt)
    h = guy(S, 'lee', LC, -.1, P=LCP(lt), expr='excited' if i < 2 else 'laugh', talk=True)
    if i != 1: hfish(S, h, 'r', 1.2)
    elif i == 1: a = hand(h, 'r', (0, .06, .08)); noodles(S, (a[0] + .22, a[1] - .06, a[2] + .05), 1.0)
    img = shopd(S, dof=(2.6, .05))
    if i < 2:
        lw = Wd('s04', 'groceries', .6) - .05
        w = 'DRIED FISH' if (i == 0 and lt < lw) else ('GROCERIES' if i == 0 else 'NOODLES')
        return holo(img, S, (LC[0] - .2, 4.0, LC[2]), pan_big('', w, None, YEL, YEL, '', None, 100), (420, 130), k=st / .08, col=YEL, top=10)
    img = sparkle(img, S, (LC[0], 3.6, LC[2]), st, 10)
    return holo(img, S, (LC[0] - .2, 4.0, LC[2]), pan_big('', 'THREE STARS', None, YEL, YEL, '', None, 96), (440, 130), k=st / .08, col=YEL, top=10)

# s05 Big name for a fish shop.
@shot('s05')
def s05(u, lt, Tn):
    k = cl(lt / max(Tn, .1))
    c = two(k, 6.4, 0, 2.6, 42, -.4, 0); S = SHOP(c, lt)
    h = guy(S, 'lee', (-.7, 0, -.4), .3, P=I.reach('lee', (-.7, 0, -.4), .3, pz(handR='grab', armL=(2.6, .5, .5), handL='open', head=(-.15, .1, 0)), 'r', (-.3, 1.9, .05)), expr='laugh', mouth=.5)
    hfish(S, h, 'r', 1.1)
    guy(S, 'wk1', (.8, 0, -.5), -.4, P=ST(pz(armR=(.9, .3, 1.5), handR='open', armL=(.9, .3, 1.5), handL='open', head=(.1, -.1, 0), shrug=.9), lt), expr='laugh', mouth=.5)
    img = shopd(S)
    return holo(img, S, (0, 4.4, -.4), pan_big('', 'BIG NAME?', None, YEL, YEL, '', None, 110), (400, 130), k=lt / .08, col=YEL, top=10)

# s06 Decades later, Samsung tries electronics. Its first product? A black-and-white TV.
TVP = (.75, 1.29, -2.4)
@shot('s06')
def s06(u, lt, Tn):
    t1 = Wd('s06', 'its', 1.8) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = two(k, 6.6, 0, 2.6, 42, -.4, 0); S = OFC(c, lt, 'up', sign='ss')
        for nm, pp, yy, P in I.handshake('lee', 'eng', (0, 0, -.4), st):
            guy(S, nm, pp, yy, P=P, expr='happy')
        img = ofcd(S)
        return holo(img, S, (0, 4.5, -.4), pan_big('', 'ELECTRONICS', None, CYAN, WHT, '', None, 92), (440, 120), k=st / .1, col=CYAN, top=10)
    c = cam(k, ((.9, 2.45, 1.2), (.55, 1.75, -2.4), 46), ((.75, 2.3, .6), (.55, 1.7, -2.4), 42), pb=1.0); S = OFC(c, lt, 'up', sign='ss', nophone=True)
    tvset(S, TVP)
    img = ofcd(S, dof=(2.4, .05))
    return holo(img, S, (.55, 3.0, -2.4), pan_big('', 'BLACK & WHITE TV', None, WHT, WHT, '', None, 74), (480, 120), k=st / .1, col=CYAN, top=10)

# s07 Then come the phones. And the phones are... bad.
WK = (.3, 0, .2)
def WKP(lt):
    return I.reach('wk1', WK, -.1, pz(handR='grab', armL=(.9, .3, 1.5), handL='open', head=(.1, -.1, 0)), 'r', (WK[0] + .35, 2.0, WK[2] + .45))
@shot('s07')
def s07(u, lt, Tn):
    t1 = Wd('s07', 'and', 1.2) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = two(k, 7.6, 0, 2.6, 46, -.4, 0); S = FAC(c, lt)
        guy(S, 'wk1', (-.7, 0, -.4), .3, P=ST(pz(armR=(2.2, .5, .9), handR='point', head=(-.1, .2, 0)), st), expr='happy', talk=True)
        h = guy(S, 'wk2', (.8, 0, -.5), -.3, P=I.reach('wk2', (.8, 0, -.5), -.3, pz(handR='grab', head=(.05, -.2, 0)), 'r', (.5, 1.9, -.05)), expr='excited'); hphone(S, h, 'r', 1.3)
        img = facd(S)
        return holo(img, S, (0, 4.5, -.4), pan_big('', 'PHONES', None, CYAN, WHT, '', None, 104), (400, 120), k=st / .1, col=CYAN, top=10)
    c = ccu(WK, k, -.3, y=2.6, ty=.0); S = FAC(c, lt)
    h = guy(S, 'wk1', WK, -.1, P=WKP(lt), expr='shock', eyes='wide', mouth=.5); hphone(S, h, 'r', 1.5)
    img = facd(S, dof=(2.6, .05))
    return holo(img, S, (WK[0] - .2, 4.0, WK[2]), pan_big('', 'BAD.', None, RED, RED, '', None, 100), (340, 130), k=st / .08, col=RED, top=10)

# s08 More than one in ten doesn't even work.
@shot('s08')
def s08(u, lt, Tn):
    k = cl(lt / max(Tn, .1))
    c = ccu(WK, .3 + .7 * k, -.3, y=2.6, ty=.0); S = FAC(c, lt, expo=1.0)
    h = guy(S, 'wk1', WK, -.1, P=WKP(lt), expr='sad', mouth=.3); hphone(S, h, 'r', 1.5, scr='#1a1a1e')
    img = facd(S, dof=(2.6, .05))
    return holo(img, S, (WK[0] - .2, 4.0, WK[2]), pan_big('', '1 IN 10 BROKEN', None, RED, RED, '', None, 84), (460, 130), k=lt / .08, col=RED, top=10)

# s09 So the boss, Lee Kun-hee, does something crazy.
KC = (-.3, 0, .2)
@shot('s09')
def s09(u, lt, Tn):
    t1 = Wd('s09', 'does', 1.4) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    c = ccu(KC, cl(lt / max(Tn, .1)), .3, y=2.7, ty=.05); S = OFC(c, lt, 'up', sign='ss')
    if i == 0: P = ST(pz(armR=(.5, .3, .8), armL=(.5, .3, .8), head=(.1, 0, 0)), st); e = 'think'
    else: P = ST(pz(armR=(2.6, .5, .5), handR='fist', armL=(.5, .3, .8), head=(-.15, .1, 0)), st); e = 'excited'
    guy(S, 'kun', KC, .15, P=P, expr=e, talk=True)
    img = ofcd(S, dof=(2.6, .05))
    w = 'LEE KUN-HEE' if i == 0 else 'SOMETHING CRAZY'
    return holo(img, S, (KC[0], 4.1, KC[2]), pan_big('', w, None, YEL, YEL if i else WHT, '', None, 90 if i == 0 else 78), (460, 130), k=st / .08, col=YEL, top=10)

# s10 He piles up a hundred and fifty thousand phones and fax machines in the factory yard.
@shot('s10')
def s10(u, lt, Tn):
    t1 = Wd('s10', 'phones', 1.6) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((-.6, 3.3, 5.2), (-.6, 1.6, -2.4), 50), ((-.4, 2.9, 4.4), (-.5, 1.6, -2.4), 48), pb=1.0); S = YARD(c, lt)
        guy(S, 'kun', (-1.5, 0, -.6), .6, P=ST(pz(armR=(2.0, .5, .9), handR='point', head=(-.1, .3, 0)), st), expr='excited', talk=True)
        img = ydd(S, (4.4, .04))
        return holo(img, S, (0, 3.6, -3.0), pan_big('', '150,000', None, YEL, YEL, '', None, 100), (420, 130), k=st / .08, col=YEL, top=10)
    c = cam(k, ((1.4, 2.2, .2), (0, 1.0, -3.0), 50), ((1.0, 2.0, -.4), (0, .9, -3.0), 46), pb=1.0); S = YARD(c, lt)
    img = ydd(S, (2.4, .05))
    return holo(img, S, (0, 2.8, -3.0), pan_big('', 'PHONES + FAXES', None, WHT, WHT, '', None, 84), (460, 120), k=st / .1, col=CYAN, top=10)

# s11 Thousands of workers watch. Some wear headbands: Quality first.
ROW = [(-1.9, 0, .5), (-.95, 0, .9), (.95, 0, .9), (1.9, 0, .5)]
@shot('s11')
def s11(u, lt, Tn):
    t1 = Wd('s11', 'some', 1.4) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((0, 3.4, 10.5), (0, 2.0, -1.5), 50), ((0, 3.3, 9.6), (0, 2.0, -1.5), 48), pb=1.0); S = YARD(c, lt, qf=False)
        for j, (pp, nm) in enumerate(zip(ROW, ('wk1', 'wk2', 'eng', 'wk1'))):
            guy(S, nm, pp, (-.5 if pp[0] > 0 else .5) + PI, P=ST(pz(armR=(.5, .3, .8), armL=(.5, .3, .8), head=(.1, 0, 0)), st), ph=j * .7)
        img = ydd(S, (5.0, .04))
        return holo(img, S, (0, 4.2, -2.0), pan_big('', 'THOUSANDS WATCH', None, CYAN, WHT, '', None, 80), (480, 120), k=st / .1, col=CYAN, top=10)
    c = two(k, 7.0, 0, 2.9, 44, -.6, 0); c = (c[0], (c[1][0], 3.0, c[1][2]), c[2]); S = YARD(c, lt)
    for nm, pp, yy in (('wk1', (-.95, 0, -.5), .25), ('wk2', (.8, 0, -.6), -.25)):
        P = pz(armL=(2.6, .5, .5), handL='fist', armR=(.5, .3, .8), head=(-.15, 0, 0)) if nm == 'wk1' else pz(armR=(2.6, .5, .5), handR='fist', armL=(.5, .3, .8), head=(-.15, 0, 0))
        h = guy(S, nm, pp, yy, P=ST(P, st), expr='angry', mouth=.5); band(S, h)
    return ydd(S, (6.0, .04))

# s12 Workers smash them with sledgehammers... then the whole pile is set on fire.
SM = (.9, 0, -4.9)
@shot('s12')
def s12(u, lt, Tn):
    t1 = Wd('s12', 'then', 1.8) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        up = (int(st * 2.2) % 2 == 0)
        c = cam(k, ((1.4, 2.8, 2.6), (.6, 2.4, -3.6), 46), ((1.2, 2.7, 1.9), (.6, 2.4, -3.6), 44), pb=1.0); S = YARD(c, lt)
        P = pz(handR='grab', handL='grab', head=(.25 if not up else -.1, .0, 0), lean=(.08 if not up else -.04, 0.))
        tg = (SM[0] + .5, 2.3, SM[2] + .1) if up else (SM[0], 1.55, SM[2] + .6)
        P = I.reach('wk1', SM, -.15, P, 'r', (tg[0] + .06, tg[1], tg[2])); P = I.reach('wk1', SM, -.15, P, 'l', (tg[0] - .06, tg[1] - .05, tg[2]))
        h = guy(S, 'wk1', SM, -.15, P=P, expr='angry' if not up else 'excited', mouth=.5); band(S, h); sledge(S, h, 'r', up)
        img = ydd(S, (3.0, .05))
        if not up: img = sparkle(img, S, (.5, 1.6, -3.4), (st * 2.2) % 1, 8)
        return holo(img, S, (.5, 5.8, -3.6), pan_big('', 'SMASH!', None, RED, RED, '', None, 100), (380, 130), k=st / .08, col=RED, top=10)
    c = cam(k, ((0.0, 3.0, 5.0), (0, 1.4, -3.0), 50), ((0.0, 2.6, 4.0), (0, 1.5, -3.0), 48), pb=1.0); S = YARD(c, lt, burn=cl(st * 1.5, .15, 1.0), expo=.78)
    img = ydd(S, (4.0, .04))
    return holo(img, S, (0, 4.4, -3.0), pan_big('', 'ON FIRE', None, RED, RED, '', None, 100), (380, 130), k=max(0, st - .12) / .08, col=RED, top=10)

# s13 Millions of dollars... burning.
KY = (-.9, 0, .3)
@shot('s13')
def s13(u, lt, Tn):
    k = cl(lt / max(Tn, .1))
    c = cam(k, ((1.3, 3.0, 4.8), (-.5, 2.1, -1.6), 46), ((1.1, 2.9, 4.1), (-.5, 2.1, -1.6), 44), pb=1.0); S = YARD(c, lt, burn=1.0, expo=.74, qf=False)
    guy(S, 'kun', (-.85, 0, -.4), .5, P=ST(pz(armR=(.5, .3, .8), armL=(.5, .3, .8), head=(.05, -.2, 0)), lt), expr='think', mouth=.1)
    img = ydd(S, (2.7, .05))
    return holo(img, S, (-.2, 4.3, -2.4), pan_big('', '$ MILLIONS', None, GRN, GRN, '', None, 110), (420, 130), k=lt / .08, col=GRN, top=10)

# s14 The message is clear: never again.
@shot('s14')
def s14(u, lt, Tn):
    k = cl(lt / max(Tn, .1))
    c = ccu(KY, k, -.4, y=2.7, ty=.05); S = YARD(c, lt, burn=1.0, expo=.74, qf=False)
    guy(S, 'kun', KY, .2, P=ST(pz(armR=(2.6, .5, .5), handR='fist', armL=(.5, .3, .8), head=(-.15, -.1, 0)), lt), expr='angry', talk=True)
    img = ydd(S, (2.7, .05))
    return holo(img, S, (-1.4, 4.0, 0.0), pan_big('', 'NEVER AGAIN', None, YEL, YEL, '', None, 100), (440, 130), k=lt / .08, col=YEL, top=10)

# s15 Defects drop to about two percent. Samsung climbs to number one in Korea.
@shot('s15')
def s15(u, lt, Tn):
    t1 = Wd('s15', 'samsung', 1.8) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = ccu(WK, k, -.3, y=2.6, ty=.0); S = FAC(c, lt)
        h = guy(S, 'wk1', WK, -.1, P=WKP(lt), expr='excited', talk=True); hphone(S, h, 'r', 1.5)
        img = facd(S, dof=(2.6, .05)); img = sparkle(img, S, (WK[0] + .35, 2.3, WK[2] + .45), st, 8)
        return holo(img, S, (WK[0] - .2, 4.0, WK[2]), pan_big('', '2% DEFECTS', None, GRN, GRN, '', None, 100), (420, 130), k=st / .08, col=GRN, top=10)
    c = two(k, 10.6, 0, 2.5, 46, -.5, 0); S = FAC(c, lt)
    for nm, pp, yy, P in I.group_jump(['wk1', 'kun', 'wk2'], (0, 0, -.5), st, .1, gap=1.9, h=.7):
        guy(S, nm, pp, yy, P=P, expr='laugh')
    I.money_burst(S, (0, 0, -3.2), st, .2, 60)
    img = facd(S)
    return holo(img, S, (0, 4.4, -.5), pan_big('', '#1 IN KOREA', None, YEL, YEL, '', None, 100), (440, 130), k=st / .08, col=YEL, top=10)

# s16 Then, in 2012, it passes Nokia: the biggest phone maker on Earth.
@shot('s16')
def s16(u, lt, Tn):
    t1 = Wd('s16', 'the', 2.0, 0) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((2.2, 4.8, -.2), (2.6, 4.6, -4.1), 40), ((2.4, 4.75, -1.0), (2.6, 4.6, -4.1), 38), pb=1.0); S = OFC(c, lt, 'up', sign='ss')
        img = ofcd(S)
        return datehit(img, '2012: PASSES NOKIA', st - .02, .30, YEL, 1.6)
    c = ccu(KC, k, .3, y=2.7, ty=.05); S = OFC(c, lt, 'up', sign='ss')
    guy(S, 'kun', KC, .15, P=ST(pz(armR=(2.6, .5, .5), armL=(2.6, .5, .5), handR='fist', handL='fist', head=(-.2, 0, 0)), st), expr='laugh', mouth=.6)
    I.confetti(S, (0, 0, -2.3), st, .05, 50)
    img = ofcd(S, dof=(2.6, .05))
    return holo(img, S, (KC[0], 4.1, KC[2]), pan_big('', 'BIGGEST ON EARTH', None, GRN, GRN, '', None, 74), (480, 130), k=st / .08, col=GRN, top=10)

# s17 Today, Samsung makes about a fifth of all South Korea's exports.
@shot('s17')
def s17(u, lt, Tn):
    k = cl(lt / max(Tn, .1))
    c = cam(k, ((.3, 2.3, 5.0), (0, 1.9, -.4), 50), ((.1, 2.2, 4.2), (0, 1.95, -.4), 48), pb=1.0); S = KN24(c, lt)
    for nm, pp, yy in (('tb', (-.8, 0, -.4), .3), ('tr', (.85, 0, -.5), -.3)):
        P = I.reach(nm, pp, yy, pz(handR='grab', armL=(.5, .3, .8), head=(.15, 0, 0)), 'r', (pp[0] + (.15 if yy > 0 else -.06), 1.75, pp[2] + .45))
        h = guy(S, nm, pp, yy, P=P, expr='laugh', mouth=.5); sphone(S, h, 'r', 1.2)
    img = kn24d(S, dof=(3.4, .05))
    return holo(img, S, (0, 4.15, -.4), pan_big('', '1/5 OF EXPORTS', None, GRN, GRN, '', None, 84), (480, 130), k=lt / .1, col=GRN, top=10)

# s18 Not bad for a company that burned its own phones... because Samsung started by selling... -> LOOP to frame 0
@shot('s18')
def s18(u, lt, Tn):
    tb = Wd('s18', 'because', 2.4) - .15
    if lt < tb:
        k = cl(lt / max(tb, .1))
        c = cam(k, ((0.0, 3.0, 5.0), (0, 1.4, -3.0), 50), ((0.0, 2.7, 4.3), (0, 1.5, -3.0), 48), pb=1.0); S = YARD(c, lt, burn=1.0, expo=.78)
        img = ydd(S, (4.0, .04))
        return holo(img, S, (0, 4.4, -3.0), pan_big('', 'BURNED HIS OWN PHONES', None, RED, RED, '', None, 64), (500, 120), k=lt / .1, col=RED, top=10)
    st = lt - tb; T2 = max(Tn - tb, .1); kk = cl(st / T2)
    c = cam(kk, ((.05, 2.68, 4.4), (.05, 2.38, -2.4), 47), ((-.05, 2.6, 3.8), (.05, 2.4, -2.4), 46), pb=1.0)
    return hook_shot(lt - Tn, 0.0, hook=(lt > Tn - 1.7), c=c, tl=0.0)
