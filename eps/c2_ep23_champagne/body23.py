# ================================================================== ep23 Champagne / Dom Perignon (v5): cast, props, sets, shots
from sets_v3 import _cyl
GRNB = '#1f4a2a'; FOIL = '#e0b040'; FOAM = '#f6f0dc'; WINE = '#f0d070'
PM.CAST.update({
 'dom':    dict(skin='#ecc0a0', hair='#3a2a1e', top='#3a2a22', pants='#3a2a22', shoes='#1e1612', glasses=False, hairstyle='slick', beard=None, detail='crew',
                h=.98, w=1.04, jaw=1.0, belly=1.08, seed=2301),
 'monk2':  dict(skin='#d8a07a', hair='#6a4a2a', top='#4a3626', pants='#4a3626', shoes='#1e1612', glasses=False, hairstyle='curly', beard='stubble', bcol='#5a3a1e', detail='crew',
                h=.95, w=1.08, jaw=1.06, seed=2302),
 'eng':    dict(skin='#f0c8a4', hair='#c8a060', top='#a8282a', pants='#2a2a34', shoes='#1a1410', glasses=False, hairstyle='wavy', beard='stubble', bcol='#a8843e', tie='#f0e8d8',
                tuck=True, h=1.02, w=1.06, jaw=1.04, seed=2303),
 'eng2':   dict(skin='#e4b494', hair='#2a1c14', top='#2a4a7a', pants='#2a2a34', shoes='#1a1410', glasses=False, hairstyle='curly', beard='full', bcol='#2a1c14', detail='crew',
                h=.98, w=1.1, jaw=1.08, belly=1.1, seed=2304),
 'merret': dict(skin='#ecc4a4', hair='#d8d4cc', top='#22242c', pants='#22242c', shoes='#101014', glasses='round', hairstyle='long', beard=None, tie='#f4f0e8',
                tuck=True, h=1.0, w=1.0, jaw=1.02, seed=2305),
 'widow':  dict(skin='#f0c8a4', hair='#5a3a22', top='#1e1e26', pants='#1e1e26', shoes='#141418', glasses=False, hairstyle='long', beard=None, detail='crew', trim='#f4ecd8',
                h=.92, w=.92, jaw=.9, seed=2306),
 'p1':     dict(skin='#c89070', hair='#1a1410', top='#d8282a', pants='#22223a', shoes='#e8e8ea', glasses=False, hairstyle='curly', beard='stubble', bcol='#1a1410', detail='crew', h=1.0, w=1.0, jaw=1.02, seed=2307),
 'p2':     dict(skin='#f0c8a4', hair='#e0b050', top='#ffd23a', pants='#22223a', shoes='#d8282a', glasses=False, hairstyle='long', beard=None, detail='crew', h=.94, w=.9, jaw=.9, seed=2308),
})
PH.update(dom=.3, monk2=1.2, eng=2.1, eng2=.7, merret=1.5, widow=.9, p1=.4, p2=1.8)

# ---------------- textures
def _tex23(kind):
    if kind == 'abbey':
        return SX._sign_img('ABBAYE  DE  HAUTVILLERS', (1200, 200), (44, 30, 20), (236, 196, 110), fs=76, border=(236, 196, 110))
    if kind == 'eng':
        return SX._sign_img('LONDON  ·  WINE MERCHANT', (1200, 200), (30, 30, 44), (236, 196, 110), fs=76, border=(236, 196, 110))
    if kind == 'house':
        return SX._sign_img('CHAMPAGNE  HOUSE', (1100, 200), (40, 24, 14), (250, 214, 120), fs=84, border=(250, 214, 120))
    if kind == 'rs':
        return SX._sign_img('ROYAL SOCIETY  ·  LONDON', (1100, 200), (30, 20, 24), (240, 200, 120), fs=78, border=(240, 200, 120))
    if kind == 'paper':
        W_, H_ = 360, 480; im = Image.new('RGB', (W_, H_), (244, 236, 214)); d = ImageDraw.Draw(im)
        d.text((W_ / 2, 70), 'WINE', font=fnt(60, 'black'), fill=(40, 30, 24), anchor='mm')
        d.text((W_ / 2, 150), '+ SUGAR', font=fnt(58, 'black'), fill=(160, 40, 30), anchor='mm')
        d.text((W_ / 2, 230), '= FIZZ!', font=fnt(58, 'black'), fill=(40, 90, 50), anchor='mm')
        for j in range(5): d.line((40, 300 + j * 30, W_ - 40 - (j % 2) * 40, 300 + j * 30), fill=(90, 80, 70), width=4)
        return im
    return Image.new('RGB', (8, 8), (255, 255, 255))
def tex23(kind): return stimg('ep23_' + kind, lambda: _tex23(kind))

# ---------------- props (all placed by their BASE point: _cyl grows upward)
def cbottle(S, p, s=1.0, R=None, foil=FOIL, cork=True):
    R = R if R is not None else Ry(0); O = V(*p)
    S.rs.cvx(O, _cyl(.075 * s, .26 * s, 12), M(GRNB, .85, .04), R)
    S.rs.cvx(O + R @ V(0, .26 * s, 0), _cyl(.075 * s, .09 * s, 12, .032 * s), M(GRNB, .85, .04), R)
    S.rs.cvx(O + R @ V(0, .35 * s, 0), _cyl(.032 * s, .09 * s, 10), M(foil, .9, .08), R)
    if cork: S.rs.cvx(O + R @ V(0, .44 * s, 0), _cyl(.034 * s, .035 * s, 10, .03 * s), M('#d8b078', .3), R)
    S.rs.cvx(O + R @ V(0, .1 * s, .002), _cyl(.077 * s, .08 * s, 12), M('#f0e6c8', .2), R)    # label band
def foam(S, a, t, n=16, power=1.0, seed=3):
    """foam jet from point a, rising and arcing forward (white, non-emissive)"""
    rng = random.Random(seed)
    for j in range(n):
        tt = ((t * 1.6 + j / n) % 1.0)
        dx = rng.uniform(-.12, .12); dz = rng.uniform(.05, .25)
        p = V(a[0] + dx * tt * 3 * power, a[1] + (1.3 * tt - .9 * tt * tt) * power, a[2] + dz * tt * 3 * power)
        r = .035 + .05 * tt
        S.rs.ell(p, V(r, r, r), M(FOAM, .15))
def hbottle(S, h, side='r', s=1.0, pop=None, t=0.0, up=False):
    """bottle held in the hand; pop>=0 -> cork gone + foam jet"""
    a = np.asarray(hand(h, side, (0, -.02, .06)))
    if up:   # held upside down (neck down)
        R = Rx(PI); base = (a[0], a[1] + .22 * s, a[2])
    else:
        R = Ry(0); base = (a[0], a[1] - .14 * s, a[2])
    cbottle(S, base, s, R, cork=pop is None)
    if pop is not None and pop >= 0 and not up:
        top = (a[0], a[1] + .32 * s, a[2])
        foam(S, top, t, 18, .7)
        ck = min(pop, 1.2)
        S.rs.cvx(V(top[0] + .3 * ck, top[1] + 1.6 * ck - .8 * ck * ck, top[2] + .4 * ck), _cyl(.034, .04, 10, .03), M('#d8b078', .3))
def flute(S, p, s=1.0, fill=.8):
    O = V(*p)
    S.rs.cvx(O, _cyl(.045 * s, .01 * s, 10), M('#e0eef2', .9))
    S.rs.cap(O, O + V(0, .14 * s, 0), .008 * s, M('#e0eef2', .9))
    S.rs.cvx(O + V(0, .14 * s, 0), _cyl(.025 * s, .2 * s, 10, .042 * s), M('#e0eef2', .9, .04))
    if fill > 0: S.rs.cvx(O + V(0, .15 * s, 0), _cyl(.022 * s, .17 * s * fill, 10, .036 * s), M(WINE, .6, .1))
def hflute(S, h, side='r', s=1.0):
    a = np.asarray(hand(h, side, (0, -.04, .06))); flute(S, (a[0], a[1] - .06 * s, a[2]), s)
def shards(S, c, t, t0, n=14, seed=5):
    """exploding bottle: green shards + foam puff flying out from c"""
    if t < t0: return
    rng = random.Random(seed); k = t - t0
    for j in range(n):
        d = V(rng.uniform(-1, 1), rng.uniform(.2, 1.2), rng.uniform(-.2, 1))
        p = V(*c) + d * (2.2 * k) + V(0, -2.5 * k * k, 0)
        if p[1] < .05: continue
        S.rs.pbox(p, V(.09, .05, .015), M(GRNB, .9), Ry(j + k * 9) @ Rx(j * .7 + k * 7))
    if k < .6:
        r = .2 + .9 * k
        S.rs.ell(V(*c) + V(0, .1, 0), V(r, r * .8, r), M(FOAM, .1))
def barrel23(S, p, s=1.0):
    O = V(*p)
    S.rs.cvx(O, _cyl(.4 * s, .45 * s, 12, .46 * s), M('#7a4a28', .3))
    S.rs.cvx(O + V(0, .45 * s, 0), _cyl(.46 * s, .45 * s, 12, .4 * s), M('#7a4a28', .3))
    for y in (.12, .45, .78): S.rs.cvx(O + V(0, y * s, 0), _cyl(.47 * s if y == .45 else .43 * s, .04 * s, 12), M('#3a3a40', .6))
def wine_rack(S, x, z, w=2.4, rows=4, y0=.5, seed=1, col='#5a3a22'):
    """wall rack, bottles lying with their bases toward camera"""
    rng = random.Random(seed)
    for r in range(rows + 1): sbox(S, (x, y0 + r * .5 - .12, z), (w / 2, .03, .3), col, .2)
    for sx in (-1, 1): sbox(S, (x + sx * w / 2, y0 + rows * .25, z), (.04, rows * .25 + .1, .3), col, .2)
    for r in range(rows):
        for j in range(int(w / .2)):
            if rng.random() < .1: continue
            bx = x - w / 2 + .12 + j * .2; by = y0 + r * .5 + .0
            S.rs.cap(V(bx, by, z + .28), V(bx, by, z - .25), .075, M(GRNB, .85, .03))
            S.rs.ell(V(bx, by, z + .29), V(.05, .05, .01), M('#2e6a3a', .9, .05))
def riddle_rack(S, p, n=5, rows=3, t=0.0):
    """A-frame riddling rack facing camera, bottles neck-in, tilted down"""
    O = V(*p)
    sbox(S, tuple(O + V(0, 1.0, 0)), (.95, 1.0, .05), '#8a5a32', .25)
    for r in range(rows):
        for j in range(n):
            bp = O + V(-.72 + j * .36, .45 + r * .6, .06)
            S.rs.ell(bp, V(.07, .07, .015), M('#3a2a1e', .2))
            S.rs.cap(bp + V(0, 0, .02), bp + V(0, .12, .32), .07, M(GRNB, .85, .03))
            S.rs.ell(bp + V(0, .01, .03), V(.04, .04, .02), M(FOIL, .9, .08))
            S.rs.ell(bp + V(0, .13, .34), V(.055, .055, .02), M('#2e6a3a', .9, .05))
def bubbles_in(S, p, t, n=8):
    for j in range(n):
        tt = (t * .8 + j / n) % 1.0
        S.rs.ell(V(p[0] + .03 * math.sin(j * 2.1), p[1] + .04 + .22 * tt, p[2] + .115), V(.02, .02, .02), M('#ffffff', .2, .15))

# ---------------- set: abbey cellar workroom 1600s (modes abbey / eng / riddle / now)
def cellar23(S, t=0.0, mode='abbey'):
    eng = mode == 'eng'; now = mode == 'now'
    wall = {'abbey': '#6a5038', 'eng': '#5a3a30', 'riddle': '#5e4a3a', 'now': '#3e3040'}[mode]
    V4.window_wall(S, -4.4, [(-4.6, 4.3, 1.4, 2.0), (4.6, 4.3, 1.4, 2.0)], col=wall, frame='#e8e0cc', curtains=None if not now else '#6a2a3a', glare=False, motes_t=t)
    V4.side_walls(S, wall); V4.ceiling(S, 8.8, '#3a3028')
    if eng or now: C._town(S, -6.0, t)
    else: CH._alps_view(S, -6.0)
    def deco():
        if not now:
            wine_rack(S, 0, -4.0, 2.6, 6, .6, 3)
        else:
            for r in range(5):           # gold pyramid of bottles on shelves
                sbox(S, (0, 1.0 + r * .56 - .02, -3.9), (1.25 - r * .22, .02, .3), '#d8a840', .6)
                for j in range(5 - r):
                    cbottle(S, (-.88 + r * .22 + j * .44, 1.0 + r * .56, -3.9), 1.05)
            sbox(S, (0, .5, -3.9), (1.3, .5, .4), '#2a2028', .4)
        stbox(S, (0, 7.5, -4.12), (2.3, .42, .03), '#ffffff', tex23({'abbey': 'abbey', 'eng': 'eng', 'riddle': 'house', 'now': 'house'}[mode]), em=.4)
        for k in range(2):
            barrel23(S, (-7.0 + k * 1.0, 0, -3.2), 1.1); barrel23(S, (6.4 + k * 1.0, 0, -3.2), 1.1)
    snc(S, deco)
    # work table centre: top y 1.3 at z -2.3
    sbox(S, (0, .64, -2.3), (1.4, .64, .45), '#6a4228', .25)
    sbox(S, (0, 1.3, -2.3), (1.5, .04, .52), '#a87a4a', .35)
    if mode == 'riddle': riddle_rack(S, (-4.2, 0, -2.0), t=t)
    if eng: barrel23(S, (-3.6, 0, -1.8), 1.3)
    V4.floor_clutter(S, -7.2, -5.0, -.6, 1.6, 3, 31); V4.floor_clutter(S, 5.2, 7.2, -.6, 1.6, 3, 32)
    lc = '#ffd890' if not now else '#ffe0a0'
    pendant(S, (-1.8, 8.8, -1.2), 1.0, 1.0, lc, 3.8, '#2a3a2a'); pendant(S, (2.0, 8.8, -1.4), 1.0, 1.0, lc, 3.8, '#2a3a2a')
    add_beam(S, (-4.6, 5.0, -4.3), (-1.6, 0, .6), 1.2, 2.2, '#fff0d0', .07)
    add_beam(S, (4.6, 5.0, -4.3), (1.6, 0, .6), 1.2, 2.2, '#fff0d0', .07)
    if now: V4.string_lights(S, (-7.6, 7.9, -4.1), (7.6, 7.9, -4.1), 18, .45, t, cols=('#ffcf6a', '#ffe0a0', '#ff7a5a'))
def cel_ground(mode='abbey'):
    if mode == 'now': return V4.rug_ground(('#4a3a40', '#42343a'), ('#8a2a3a', '#e0b040'), rx=(-3.0, 3.0), rz=(-1.2, 2.4), tile=True)
    return V4.rug_ground(('#8a7a66', '#82725e'), ('#6a3a2a', '#d8b070'), rx=(-3.0, 3.0), rz=(-1.2, 2.4), tile=True)
def CEL(c, lt, mode='abbey', shake=0.0, expo=1.05):
    S = V4.scene_int(c, lt, shake=shake); S.look = dict(V4.LOOK_INT, expo=expo); S._m23 = mode; cellar23(S, lt, mode); return S
def celd(S, dof=None): return done(S, cel_ground(S._m23), dof)
def OFC23(c, lt):
    S = V4.scene_int(c, lt); S.look = dict(V4.LOOK_INT, expo=.95)
    g = C.office.__globals__; old = g['bottle']; g['bottle'] = lambda *a, **k: None
    try: C.office(S, lt)
    finally: g['bottle'] = old
    snc(S, lambda: stbox(S, (0, 6.6, -4.1), (1.95, .4, .02), '#ffffff', tex23('rs'), em=.3))
    return S
def ofc23d(S, dof=None): return done(S, C.office_ground(), dof)
def PARTY(c, lt):
    S = V4.scene_int(c, lt); S.look = dict(V4.LOOK_INT, expo=.95); MS.kids_now(S, lt); return S
def partyd(S, dof=None): return done(S, MS.kids_ground(), dof)
def sheet23(S, h, side='r', s=1.0):
    a = np.asarray(hand(h, side, (0, .1, .07)))
    stbox(S, (a[0], a[1] + .16 * s, a[2] + .02), (.17 * s, .23 * s, .005), '#ffffff', tex23('paper'), em=.12)

# ---------------- hook (frame 0 / loop): Dom big, shocked, bottle popping with a foam jet in his hand
D0 = (-.3, 0, .55)
def DHOLD(lt):
    P = pz(handR='grab', armL=(1.7, .5, 1.4), handL='open', head=(-.12, -.15, .05), shrug=.4, lean=(-.05, 0.))
    return I.reach('dom', D0, .15, P, 'r', (D0[0] + .55, 2.25 + .03 * math.sin(lt * 3), D0[2] + .5))
def hook_shot(lt, k, hook=True, c=None, tl=None, popt=None):
    c = c or cam(k, ((-.05, 2.62, 3.8), (-.1, 2.45, -2.4), 46), ((-.15, 2.58, 3.45), (-.12, 2.47, -2.4), 45), pb=1.0)
    S = CEL(c, lt, expo=1.12)
    h = guy(S, 'dom', D0, .15, P=DHOLD(lt), expr='shock', mouth=.6, eyes='wide', blink=0.0)
    hbottle(S, h, 'r', 1.0, pop=(lt + .6 if popt is None else popt), t=lt + 2.0)
    img = celd(S, dof=(2.6, .05))
    if hook: img = hooktext(img, [('HE HATED', WHT), ('THE BUBBLES?!', YEL)], lt if tl is None else tl, y=.11, settle=False)
    return img

# s01 The monk famous for inventing champagne... actually hated the bubbles.
@shot('s01')
def s01(u, lt, Tn):
    return hook_shot(lt, cl(lt / max(Tn, .1)))

# s02 You've seen it at every party. Two hundred sixty-six million bottles a year.
PA = (-.45, 0, -.5); PB = (.45, 0, -.5)
@shot('s02')
def s02(u, lt, Tn):
    t1 = Wd('s02', 'two', 1.6) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = two(k, 6.4, 0, 2.6, 42, -.5, 0); S = PARTY(c, lt)
        clink = .04 * max(0.0, math.sin(min(st * 2.5, PI)))
        Pa = I.reach('p1', PA, .5, pz(handR='grab', armL=(.5, .3, .8), head=(-.05, .2, 0)), 'r', (-.1 - clink, 2.15, -.25))
        Pb = I.reach('p2', PB, -.5, pz(handL='grab', armR=(.5, .3, .8), head=(-.05, -.2, 0)), 'l', (.1 + clink, 2.15, -.25))
        ha = guy(S, 'p1', PA, .5, P=Pa, expr='laugh'); hb = guy(S, 'p2', PB, -.5, P=Pb, expr='laugh')
        hflute(S, ha, 'r', 1.6); hflute(S, hb, 'l', 1.6)
        I.confetti(S, (0, 0, -1.8), st, .1)
        img = partyd(S)
        return holo(img, S, (0, 4.3, -.5), pan_big('', 'EVERY PARTY', None, YEL, YEL, '', None, 92), (440, 120), k=st / .1, col=YEL, top=10)
    c = cam(k, ((.3, 2.6, 1.4), (0, 2.1, -3.9), 46), ((.0, 2.7, .9), (0, 2.2, -3.9), 44), pb=1.0); S = CEL(c, lt, 'now', expo=1.0)
    img = celd(S, dof=(2.0, .05))
    img = sparkle(img, S, (0, 2.6, -3.7), st, 8)
    return holo(img, S, (0, 4.0, -3.6), pan_big('', '266 MILLION / YEAR', None, YEL, YEL, '', None, 80), (500, 130), k=st / .08, col=YEL, top=10)

# s03 France, the 1600s. A freezing region called Champagne. A monk: Dom Perignon.
DT = (0, 0, -3.15)
@shot('s03')
def s03(u, lt, Tn):
    t1 = Wd('s03', 'a', 2.6, 1) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:   # through the window: snowy hills, then into the cellar
        c = cam(k, ((-1.6, 3.6, 5.6), (-4.6, 4.0, -4.4), 50), ((.1, 3.4, 5.4), (-.3, 2.6, -2.4), 48), pb=1.0); S = CEL(c, lt)
        P = pz(handR='grab', handL='open', head=(.25, 0, 0), torso=(.15, 0))
        P = I.reach('dom', DT, 0.0, P, 'r', (.3, 1.45, -2.4))
        h = guy(S, 'dom', DT, 0.0, P=P, expr='happy'); hbottle(S, h, 'r', .9)
        img = celd(S, dof=(8.5, .02))
        return datehit(img, 'CHAMPAGNE, FRANCE', st - .02, .3, YEL, 1.5)
    c = ccu(D0, k, -.3, y=2.7, ty=.05); S = CEL(c, lt)
    guy(S, 'dom', D0, .1, P=ST(pz(armR=(2.3, .5, .9), handR='open', armL=(.5, .3, .8), head=(-.1, .1, 0)), st), expr='happy', talk=True)
    img = celd(S, dof=(2.6, .05))
    return holo(img, S, (D0[0], 4.1, D0[2]), pan_big('', 'DOM PERIGNON', None, YEL, WHT, '', None, 92), (460, 120), k=st / .1, col=YEL, top=10)

# s04 Winter is so cold, the wine stops fermenting. Then spring comes... and it wakes up. Inside the bottle.
@shot('s04')
def s04(u, lt, Tn):
    t1 = Wd('s04', 'then', 2.4) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = ccu(D0, k, .3, y=2.7, ty=.05); S = CEL(c, lt, expo=.9)
        sh = .04 * math.sin(lt * 40)
        P = pz(armR=(1.0, -.2, 1.9), armL=(1.0, -.2, 1.9), handR='fist', handL='fist', head=(.1, 0, sh), shrug=.9)
        guy(S, 'dom', (D0[0] + sh * .3, 0, D0[2]), .1, P=P, expr='sad', mouth=.2)
        img = celd(S, dof=(2.6, .05))
        return holo(img, S, (D0[0], 4.1, D0[2]), pan_big('', 'FREEZING!', None, CYAN, CYAN, '', None, 100), (420, 130), k=st / .1, col=CYAN, top=10)
    # macro: one bottle on the table, bubbles start rising inside
    c = cam(k, ((0, 2.25, -.1), (0, 1.95, -2.3), 40), ((0, 2.15, -.5), (0, 1.95, -2.3), 36), pb=1.0); S = CEL(c, lt, expo=.85)
    cbottle(S, (0, 1.32, -2.3), 1.2)
    bubbles_in(S, (0, 1.32, -2.3), st, 14)
    img = celd(S, dof=(1.3, .05))
    return holo(img, S, (0, 2.3, -2.3), pan_big('', 'IT WAKES UP', None, YEL, YEL, '', None, 96), (420, 130), k=st / .1, col=YEL, top=10)

# s05 Gas builds up. And... boom. Bottles explode all over the cellar.
M1 = (-1.0, 0, -.6); M2 = (1.0, 0, -.4)
@shot('s05')
def s05(u, lt, Tn):
    tb = Wd('s05', 'boom', 1.5)
    t1 = tb - .15
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((0, 2.25, -.4), (0, 1.95, -2.3), 38), ((0, 2.2, -.8), (0, 1.95, -2.3), 34), pb=1.0)
        S = CEL(c, lt, shake=.015 * k, expo=.85)
        cbottle(S, (0, 1.32 + .01 * math.sin(lt * 30) * k, -2.3), 1.2)
        bubbles_in(S, (0, 1.32, -2.3), st * 3, 16)
        img = celd(S, dof=(1.3, .05))
        return holo(img, S, (0, 2.3, -2.3), pan_big('', 'PRESSURE...', None, RED, WHT, '', None, 90), (420, 130), k=st / .1, col=RED, top=10)
    c = two(k, 8.4, 0, 2.6, 46, -1.0, 0)
    sh = .1 * max(0.0, 1 - st * 2.5)
    S = CEL(c, lt, shake=sh, expo=1.0)
    for j, (x, s0) in enumerate(((-.9, 0.0), (.2, .25), (1.0, .5))):
        shards(S, (x, 2.0 + j * .5, -3.6), st, s0, 16, j + 1)
    cbottle(S, (0, 1.32, -2.3), 1.0) if st < .02 else shards(S, (0, 1.6, -2.3), st, 0.0, 14, 9)
    P1 = pz(armR=(.9, .3, 1.5), handR='open', armL=(.9, .3, 1.5), handL='open', head=(.15, 0, 0), shrug=.9, lean=(.1, 0.))
    guy(S, 'dom', M1, .3, P=P1, expr='shock', eyes='wide', mouth=.8)
    guy(S, 'monk2', M2, -.3, P=P1, expr='shock', eyes='wide', mouth=.8)
    img = celd(S)
    img = I.high_five_flash(img, lt, tb)
    return holo(img, S, (0, 4.4, -.6), pan_big('', 'BOOM!', None, RED, RED, '', None, 120), (340, 140), k=st / .06, col=RED, top=10)

# s06 For French winemakers, bubbles were a fault. A cheap trick.
@shot('s06')
def s06(u, lt, Tn):
    t1 = Wd('s06', 'a', 1.6, 1) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = ccu(D0, k, .3, y=2.7, ty=.05); S = CEL(c, lt)
        h = guy(S, 'dom', D0, .15, P=ST(DHOLD(lt), st), expr='angry', talk=True)
        hbottle(S, h, 'r', 1.0)
        img = celd(S, dof=(2.6, .05))
        return holo(img, S, (D0[0], 4.1, D0[2]), pan_big('', 'BUBBLES = FAULT', None, RED, WHT, '', None, 84), (480, 120), k=st / .1, col=RED, top=10)
    c = two(k, 7.8, 0, 2.6, 44, -.4, 0); S = CEL(c, lt)
    Pa = I.reach('dom', M1, .4, pz(handR='grab', armL=(1.6, .4, 1.4), handL='point', head=(-.05, .2, 0)), 'r', (-.55, 2.0, -.2))
    ha = guy(S, 'dom', M1, .4, P=Pa, expr='angry', talk=True); hbottle(S, ha, 'r', .9)
    guy(S, 'monk2', M2, -.4, P=ST(pz(armR=(.9, .3, 1.6), armL=(.9, .3, 1.6), head=(.1, -.2, 0), shrug=.7), st), expr='think')
    img = celd(S)
    return holo(img, S, (0, 4.4, -.5), pan_big('', 'CHEAP TRICK', None, RED, RED, '', None, 96), (420, 130), k=st / .1, col=RED, top=10)

# s07 So the monk spends years trying to get rid of them. Seriously.
@shot('s07')
def s07(u, lt, Tn):
    t1 = Wd('s07', 'seriously', 1.8) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((.6, 3.4, 5.6), (0, 2.3, -2.4), 48), ((.4, 3.2, 4.8), (0, 2.3, -2.4), 46), pb=1.0); S = CEL(c, lt)
        P = pz(handR='grab', handL='grab', head=(.35, 0, 0), torso=(.2, 0))
        P = I.reach('dom', DT, 0.0, P, 'r', (.22, 1.48, -2.35)); P = I.reach('dom', DT, 0.0, P, 'l', (-.22, 1.48, -2.35))
        guy(S, 'dom', DT, 0.0, P=P, expr='think')
        for j in range(5): cbottle(S, (-1.0 + j * .5 if j != 2 else 9, 1.32, -2.25), .9)
        cbottle(S, (0, 1.32, -2.3), .9)
        img = celd(S)
        img = sweat(img, S, head_pt('dom', DT), st, 1, 2)
        return holo(img, S, (0, 4.4, -2.6), pan_big('', 'FOR YEARS', None, YEL, YEL, '', None, 100), (400, 130), k=st / .1, col=YEL, top=10)
    c = ccu(D0, k, -.3, y=2.7, ty=.05); S = CEL(c, lt)
    guy(S, 'dom', D0, .1, P=ST(pz(armR=(.9, .3, 1.5), handR='open', armL=(.9, .3, 1.5), handL='open', head=(.1, 0, 0), shrug=.9), st), expr='sad', mouth=.3)
    img = celd(S, dof=(2.6, .05))
    return hooktext(img, [('SERIOUSLY.', YEL)], st, y=.11, settle=True)

# s08 Meanwhile, the English buy this wine in barrels and bottle it themselves.
E0 = (-2.4, 0, -.9)
@shot('s08')
def s08(u, lt, Tn):
    t1 = Wd('s08', 'and', 1.8) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((-1.6, 3.6, 6.2), (-2.6, 2.4, -2.0), 50), ((-2.0, 3.3, 5.2), (-2.6, 2.3, -2.0), 48), pb=1.0); S = CEL(c, lt, 'eng')
        P = I.reach('eng', E0, .6, pz(handR='grab', armL=(.5, .3, .8), head=(-.05, .2, 0)), 'r', (E0[0] + .45, 1.75, E0[2] + .35))
        h = guy(S, 'eng', E0, .6, P=P, expr='happy', talk=True); hbottle(S, h, 'r', .9)
        img = celd(S)
        return datehit(img, 'ENGLAND', st - .02, .3, YEL, 1.3)
    c = ccu(E0, k, .3, y=2.6, ty=.0, d0=3.0, d1=2.6); S = CEL(c, lt, 'eng')
    P = I.reach('eng', E0, .3, pz(handR='grab', handL='grab', head=(.3, .2, 0)), 'r', (E0[0] + .3, 1.65, E0[2] + .4))
    P = I.reach('eng', E0, .3, P, 'l', (E0[0] + .3, 1.83, E0[2] + .43))
    h = guy(S, 'eng', E0, .3, P=ST(P, st), expr='excited')
    hbottle(S, h, 'r', .9)
    img = celd(S, dof=(2.6, .05))
    return holo(img, S, (E0[0], 4.1, E0[2]), pan_big('', 'BOTTLED IN ENGLAND', None, YEL, WHT, '', None, 76), (500, 120), k=st / .1, col=YEL, top=10)

# s09 Their glass is stronger. It doesn't explode.
@shot('s09')
def s09(u, lt, Tn):
    t1 = Wd('s09', 'it', 1.2) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    knock = .05 * abs(math.sin(lt * 8))
    if i == 0:
        c = ccu(E0, k, -.3, y=2.7, ty=.05); S = CEL(c, lt, 'eng')
        P = I.reach('eng', E0, .3, pz(handR='grab', handL='fist', head=(-.1, 0, 0)), 'r', (E0[0] + .3, 2.2, E0[2] + .45))
        P = I.reach('eng', E0, .3, P, 'l', (E0[0] + .12, 2.15 + knock, E0[2] + .55))
        h = guy(S, 'eng', E0, .3, P=P, expr='laugh', talk=True)
        hbottle(S, h, 'r', 1.0)
        img = celd(S, dof=(2.6, .05))
        return holo(img, S, (E0[0], 4.2, E0[2]), pan_big('', 'STRONGER GLASS', None, YEL, YEL, '', None, 84), (480, 120), k=st / .1, col=YEL, top=10)
    c = two(k, 6.0, 0, 2.6, 42, -.6, 0); S = CEL(c, lt, 'eng')
    for nm, pp, yy, P in I.handshake('eng', 'eng2', (0, 0, -.6), st):
        guy(S, nm, pp, yy, P=P, expr='laugh')
    img = celd(S)
    return holo(img, S, (0, 4.4, -.6), pan_big('', 'NO BOOM', None, GRN, GRN, '', None, 110), (360, 130), k=st / .08, col=GRN, top=10)

# s10 In 1662, an English doctor writes it down: add sugar, and wine turns sparkling.
DR = (0, 0, -3.16)
@shot('s10')
def s10(u, lt, Tn):
    t1 = Wd('s10', 'add', 2.4) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = ccu(DR, k, .3, y=2.7, ty=.05); S = OFC23(c, lt)
        P = I.reach('merret', DR, 0.0, pz(handR='grab', armL=(1.2, .5, 1.5), handL='grab', head=(-.1, -.1, 0)), 'r', (DR[0] + .38, 2.05, DR[2] + .45))
        P = I.reach('merret', DR, 0.0, P, 'l', (DR[0] + .30 + .03 * math.sin(lt * 12), 2.30, DR[2] + .60))
        h = guy(S, 'merret', DR, 0.0, P=P, expr='excited', talk=True)
        sheet23(S, h, 'r', 1.1)
        a = V(*hand(h, 'l', (0, -.02, .06))); S.rs.cap(a + V(0, -.06, 0), a + V(.04, .2, .03), .012, M('#f4f0e8', .3))
        img = ofc23d(S, dof=(2.6, .05))
        return datehit(img, '1662', st - .02, .3, YEL, 1.6)
    c = ccu(DR, k, -.3, y=2.6, ty=-.05, d0=2.8, d1=2.4); S = OFC23(c, lt)
    P = I.reach('merret', DR, 0.0, pz(handR='grab', armL=(2.4, .5, .6), handL='point', head=(-.1, .1, 0)), 'r', (DR[0] + .38, 2.05, DR[2] + .45))
    h = guy(S, 'merret', DR, 0.0, P=ST(P, st), expr='laugh', talk=True)
    sheet23(S, h, 'r', 1.1)
    img = ofc23d(S, dof=(2.4, .05))
    return holo(img, S, (DR[0] - .2, 4.2, DR[2]), pan_big('', '+ SUGAR = FIZZ', None, YEL, YEL, '', None, 86), (480, 120), k=st / .1, col=YEL, top=10)

# s11 The English love the bubbles. The French... finally give in.
@shot('s11')
def s11(u, lt, Tn):
    t1 = Wd('s11', 'the', 1.4, 2) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = two(k, 7.6, 0, 2.6, 44, -.5, 0); S = CEL(c, lt, 'eng')
        for nm, pp, yy, P in I.group_jump(['eng', 'eng2'], (0, 0, -.5), st, .1, gap=2.0):
            guy(S, nm, pp, yy, P=P, expr='laugh')
        I.confetti(S, (0, 0, -1.8), st, .1)
        img = celd(S)
        return holo(img, S, (0, 4.4, -.5), pan_big('', 'LOVE IT!', None, GRN, GRN, '', None, 110), (360, 130), k=st / .08, col=GRN, top=10)
    c = ccu(D0, k, .3, y=2.7, ty=.05); S = CEL(c, lt)
    h = guy(S, 'dom', D0, .15, P=ST(DHOLD(lt), st), expr='sad', talk=True)
    hbottle(S, h, 'r', 1.0)
    img = celd(S, dof=(2.6, .05))
    return holo(img, S, (D0[0], 4.1, D0[2]), pan_big('', 'OK... FINE', None, YEL, WHT, '', None, 100), (400, 130), k=st / .1, col=YEL, top=10)

# s12 A widow, Madame Clicquot, turns the bottles upside down to make the wine crystal clear.
W0 = (-3.0, 0, -.9)
@shot('s12')
def s12(u, lt, Tn):
    t1 = Wd('s12', 'turns', 1.6) - .1; t2 = Wd('s12', 'crystal', 3.2) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = ccu(W0, k, -.3, y=2.6, ty=.0); S = CEL(c, lt, 'riddle')
        guy(S, 'widow', W0, .3, P=ST(pz(armL=(1.6, .5, 1.0), handL='point', armR=(.5, .3, .8), head=(-.1, .3, 0)), st), expr='happy', talk=True)
        img = celd(S, dof=(2.6, .05))
        return holo(img, S, (W0[0], 4.0, W0[2]), pan_big('', 'MADAME CLICQUOT', None, YEL, WHT, '', None, 80), (480, 120), k=st / .1, col=YEL, top=10)
    if i == 1:   # waouh: macro along the riddling rack, every bottle neck-down
        e = ease(cl(st / max(sd, .1)))
        c = cam(e, ((-5.6, 2.2, 1.4), (-4.4, 1.6, -1.9), 44), ((-3.2, 2.0, 1.0), (-4.2, 1.5, -1.9), 42), pb=1.0); S = CEL(c, lt, 'riddle', expo=.9)
        img = celd(S, dof=(1.4, .05))
        return holo(img, S, (-4.2, 2.6, -1.9), pan_big('', 'UPSIDE DOWN', None, YEL, YEL, '', None, 92), (420, 120), k=st / .1, col=YEL, top=10)
    c = two(k, 5.0, 0, 2.5, 42, -1.2, 0, ) if False else cam(k, ((-6.0, 2.9, 2.8), (-3.0, 2.2, -1.2), 46), ((-5.6, 2.8, 2.3), (-3.0, 2.2, -1.2), 44), pb=1.0)
    S = CEL(c, lt, 'riddle')
    P = I.reach('widow', W0, -.45, pz(handR='grab', armL=(.5, .3, .8), head=(-.15, -.3, 0)), 'r', (W0[0] - .35, 2.05, W0[2] + .5))
    h = guy(S, 'widow', W0, -.45, P=P, expr='happy')
    hbottle(S, h, 'r', .9, up=True)
    img = celd(S, dof=(2.4, .05))
    return holo(img, S, (-3.4, 4.2, -1.4), pan_big('', 'CRYSTAL CLEAR', None, CYAN, CYAN, '', None, 88), (460, 120), k=st / .1, col=CYAN, top=10)

# s13 And that famous line, "Come, brothers, I'm drinking the stars"? Invented long after the monk died.
@shot('s13')
def s13(u, lt, Tn):
    t1 = Wd('s13', 'invented', 3.0) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = ccu(D0, k, .3, y=2.7, ty=.05); S = CEL(c, lt)
        P = I.reach('dom', D0, .15, pz(handR='grab', armL=(2.4, .5, .6), handL='open', head=(-.25, -.1, 0)), 'r', (D0[0] + .5, 2.3, D0[2] + .45))
        h = guy(S, 'dom', D0, .15, P=ST(P, st), expr='excited', talk=True)
        hflute(S, h, 'r', 1.1)
        img = celd(S, dof=(2.6, .05))
        img = sparkle(img, S, (D0[0] + .5, 3.0, D0[2] + .4), st, 8)
        return holo(img, S, (D0[0], 4.2, D0[2]), pan_big('', "I'M DRINKING STARS!", None, YEL, WHT, '', None, 72), (520, 120), k=st / .1, col=YEL, top=10)
    c = ccu(D0, k, -.3, y=2.7, ty=.05); S = CEL(c, lt)
    guy(S, 'dom', D0, .1, P=ST(pz(armR=(.9, .3, 1.5), handR='open', armL=(.9, .3, 1.5), handL='open', head=(.1, 0, 0), shrug=.9), st), expr='shock', eyes='wide', mouth=.5)
    img = celd(S, dof=(2.6, .05))
    return holo(img, S, (D0[0], 4.2, D0[2]), pan_big('', 'FAKE QUOTE', None, RED, RED, '', None, 100), (420, 130), k=st / .08, col=RED, top=10)

# s14 Today his name is on one of the most expensive champagnes in the world. Cheers.
@shot('s14')
def s14(u, lt, Tn):
    t1 = Wd('s14', 'cheers', 3.0) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((.4, 2.7, 1.5), (0, 2.2, -3.9), 46), ((.0, 2.7, .9), (0, 2.3, -3.9), 42), pb=1.0); S = CEL(c, lt, 'now', expo=1.0)
        img = celd(S, dof=(2.0, .05))
        img = sparkle(img, S, (0, 2.8, -3.7), st, 8)
        return holo(img, S, (0, 4.1, -3.6), pan_big('', '$$$', None, YEL, YEL, '', None, 130), (320, 140), k=st / .08, col=YEL, top=10)
    c = two(k, 6.4, 0, 2.6, 42, -.5, 0); S = PARTY(c, lt)
    clink = .05 * max(0.0, math.sin(min(st * 3, PI)))
    Pa = I.reach('p1', PA, .5, pz(handR='grab', armL=(2.4, .5, .6), handL='open', head=(-.05, .2, 0)), 'r', (-.1 - clink, 2.25, -.25))
    Pb = I.reach('p2', PB, -.5, pz(handL='grab', armR=(2.4, .5, .6), handR='open', head=(-.05, -.2, 0)), 'l', (.1 + clink, 2.25, -.25))
    ha = guy(S, 'p1', PA, .5, P=Pa, expr='laugh'); hb = guy(S, 'p2', PB, -.5, P=Pb, expr='laugh')
    hflute(S, ha, 'r', 1.6); hflute(S, hb, 'l', 1.6)
    I.confetti(S, (0, 0, -1.8), st, .05)
    img = partyd(S)
    return holo(img, S, (0, 4.3, -.5), pan_big('', 'CHEERS!', None, YEL, YEL, '', None, 110), (360, 130), k=st / .08, col=YEL, top=10)

# s15 So next time you hear that pop, remember: the monk famous for inventing champagne... -> LOOP to frame 0
@shot('s15')
def s15(u, lt, Tn):
    kk = cl(lt / Tn)
    c = cam(kk, ((.1, 2.7, 4.3), (-.05, 2.43, -2.4), 47), ((-.05, 2.62, 3.8), (-.1, 2.45, -2.4), 46), pb=1.0)
    return hook_shot(lt - Tn, 0.0, hook=(Tn - lt < .55), c=c, tl=0.0, popt=lt - Wd('s15', 'pop', 1.0))
