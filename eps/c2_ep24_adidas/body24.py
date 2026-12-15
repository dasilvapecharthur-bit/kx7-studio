# ================================================================== ep24 Adidas vs Puma / Dassler brothers (v5): cast, props, sets, shots
from sets_v3 import _cyl
BLU = '#2a5ab8'; RD = '#c8282a'; LEATH = '#6a4228'; WHS = '#f2f0ea'
PM.CAST.update({
 'adi':   dict(skin='#f0c8a4', hair='#3a2a1e', top='#2a5ab8', pants='#2a2a34', shoes='#f2f0ea', glasses=False, hairstyle='slick', beard=None, detail='crew',
               h=1.0, w=1.0, jaw=1.0, seed=2401),
 'rudi':  dict(skin='#ecc0a0', hair='#2a1e16', top='#c8282a', pants='#2a2a34', shoes='#1e1612', glasses=False, hairstyle='wavy', beard=None, detail='crew', tie='#f0e8d8',
               tuck=True, h=1.03, w=1.06, jaw=1.06, seed=2402),
 'mom24': dict(skin='#f0c8a4', hair='#8a7a6a', top='#6a5a7a', pants='#4a3a4a', shoes='#1e1612', glasses=False, hairstyle='long', beard=None, detail='crew', trim='#f4ecd8',
               h=.9, w=.98, jaw=.92, belly=1.06, seed=2403),
 'owens': dict(skin='#6a4228', hair='#1a1410', top='#9aa0b0', pants='#1e2a5a', shoes='#6a4228', glasses=False, hairstyle='curly', beard=None, detail='crew',
               h=1.02, w=.96, jaw=1.0, seed=2404),
 'wkb':   dict(skin='#e4b494', hair='#5a3a22', top='#2a5ab8', pants='#2a2a34', shoes='#1a1410', glasses=False, hairstyle='curly', beard='stubble', bcol='#5a3a22', detail='crew', h=.97, w=1.04, jaw=1.02, seed=2405),
 'wkr':   dict(skin='#f0c8a4', hair='#c8a060', top='#c8282a', pants='#2a2a34', shoes='#1a1410', glasses=False, hairstyle='long', beard=None, detail='crew', h=.93, w=.92, jaw=.9, seed=2406),
 'bkb':   dict(skin='#ecc4a4', hair='#3a2a1e', top='#2a5ab8', pants='#f4f0e8', shoes='#1a1410', glasses=False, hairstyle='curly', beard='full', bcol='#3a2a1e', detail='crew', hat='toque', h=1.0, w=1.1, jaw=1.06, belly=1.12, seed=2407),
 'bkr':   dict(skin='#d8a07a', hair='#6a4a2a', top='#c8282a', pants='#f4f0e8', shoes='#1a1410', glasses=False, hairstyle='curly', beard='stubble', bcol='#6a4a2a', detail='crew', hat='toque', h=.98, w=1.08, jaw=1.04, belly=1.1, seed=2408),
 'tb':    dict(skin='#f0c8a4', hair='#d8b050', top='#2a5ab8', pants='#3a3a44', shoes='#f2f0ea', glasses=False, hairstyle='long', beard=None, detail='crew', h=.94, w=.92, jaw=.9, seed=2409),
 'tr':    dict(skin='#c89070', hair='#1a1410', top='#c8282a', pants='#3a3a44', shoes='#1e1612', glasses=False, hairstyle='spiky', beard='stubble', bcol='#1a1410', detail='crew', h=1.0, w=1.0, jaw=1.02, seed=2410),
})
PH.update(adi=.3, rudi=1.2, mom24=2.0, owens=.6, wkb=.9, wkr=1.6, bkb=.4, bkr=1.4, tb=.8, tr=1.9)

# ---------------- textures
def _tex24(kind):
    if kind == 'sign':
        return SX._sign_img('DASSLER  BROTHERS  ·  SHOES', (1200, 200), (40, 28, 20), (240, 200, 120), fs=72, border=(240, 200, 120))
    if kind == 'adi':
        return SX._sign_img('ADI', (600, 200), (24, 50, 120), (250, 250, 250), fs=120, border=(250, 250, 250))
    if kind == 'rudi':
        return SX._sign_img('RUDI', (600, 200), (140, 24, 26), (250, 250, 250), fs=120, border=(250, 250, 250))
    if kind == 'bakb':
        return SX._sign_img('BAKERY', (700, 200), (24, 50, 120), (250, 240, 200), fs=110, border=(250, 240, 200))
    if kind == 'bakr':
        return SX._sign_img('BAKERY', (700, 200), (140, 24, 26), (250, 240, 200), fs=110, border=(250, 240, 200))
    if kind == 'rip':
        W_, H_ = 300, 380; im = Image.new('RGB', (W_, H_), (150, 150, 156)); d = ImageDraw.Draw(im)
        d.text((W_ / 2, 120), 'R.I.P.', font=fnt(80, 'black'), fill=(60, 60, 66), anchor='mm')
        return im
    return Image.new('RGB', (8, 8), (255, 255, 255))
def tex24(kind): return stimg('ep24_' + kind, lambda: _tex24(kind))

# ---------------- props: generic shoe / spike (no logos), placed by its sole base, pointing +x when yaw 0
def shoe(S, p, s=1.0, col=WHS, sole='#2a2a2e', R=None, spikes=False):
    R = R if R is not None else Ry(0); O = V(*p)
    S.rs.box(O + R @ V(0, .022 * s, 0), V(.15 * s, .022 * s, .055 * s), M(sole, .3), R)
    S.rs.ell(O + R @ V(-.02 * s, .075 * s, 0), V(.13 * s, .065 * s, .052 * s), M(col, .35), R)
    S.rs.ell(O + R @ V(.09 * s, .055 * s, 0), V(.07 * s, .04 * s, .05 * s), M(col, .35), R)
    S.rs.box(O + R @ V(-.1 * s, .12 * s, 0), V(.035 * s, .03 * s, .05 * s), M(col, .35), R)
    S.rs.box(O + R @ V(.0, .11 * s, 0), V(.06 * s, .006 * s, .053 * s), M('#f4f4f0' if col != WHS else '#c8c8cc', .3), R)
    if spikes:
        for j in range(3): S.rs.cvx(O + R @ V(.02 + j * .04 * s, -.02 * s, 0), _cyl(.008 * s, .02 * s, 6), M('#c8ccd4', .8), R)
def hshoe(S, h, side='r', s=1.0, col=WHS, flip=None, sole='#f4f4f0'):
    a = np.asarray(hand(h, side, (0, .02, .07)))
    fl = (side == 'l') if flip is None else flip
    shoe(S, (a[0], a[1] - .06 * s, a[2] + .03), s * 1.2, col, sole, R=Ry(PI if fl else 0.0))
def hammer(S, h, side='r', t=0.0):
    a = V(*hand(h, side, (0, 0, .02))); R = h['R_' + side]
    S.rs.cap(a + R @ V(0, -.1, 0), a + R @ V(0, .14, 0), .018, M('#8a5a32', .3))
    S.rs.box(a + R @ V(0, .16, 0), V(.06, .025, .025), M('#8a8e96', .8), R)
def last_shoe(S, p, col=LEATH):   # shoe on an iron last on the bench
    S.rs.cvx(V(*p), _cyl(.03, .12, 8), M('#4a4a52', .7))
    shoe(S, (p[0], p[1] + .12, p[2]), 1.25, col)
def washtub(S, p):
    S.rs.cvx(V(*p), _cyl(.42, .5, 16, .5), M('#9aa0a8', .8))
    S.rs.cvx(V(p[0], p[1] + .44, p[2]), _cyl(.4, .04, 16), M('#cfe0ea', .4))
    S.rs.box(V(p[0] + .22, p[1] + .7, p[2] - .1), V(.22, .3, .02), M('#c8ccd0', .5), Rz(-.25))
def ball(S, p, r=.15):
    S.rs.ell(V(*p), V(r, r, r), M('#f4f4f0', .4))
    for j in range(4): S.rs.ell(V(p[0] + r * .8 * math.cos(j * 1.6), p[1] + r * .55 * math.sin(j * 2.3), p[2] + r * .55), V(r * .3, r * .3, r * .2), M('#1e1e22', .3))
def bread(S, p, s=1.0):
    S.rs.ell(V(p[0], p[1] + .06 * s, p[2]), V(.16 * s, .07 * s, .09 * s), M('#c88a3a', .3))
def mug(S, h, side='r'):
    a = np.asarray(hand(h, side, (0, .02, .07)))
    S.rs.cvx(V(a[0], a[1] - .08, a[2]), _cyl(.06, .18, 10), M('#f0c050', .4, .05))
    S.rs.cvx(V(a[0], a[1] + .1, a[2]), _cyl(.062, .04, 10), M('#fbf6e8', .2))

# ---------------- set: Dassler shoe workshop (modes laundry / work / split / pub / bakery)
def shop24(S, t=0.0, mode='work'):
    lau = mode == 'laundry'; spl = mode == 'split'; pub = mode == 'pub'; bak = mode == 'bakery'
    wall = {'laundry': '#6a5a4a', 'work': '#5a4030', 'split': '#4a3a30', 'pub': '#4a3022', 'bakery': '#6a4a32'}[mode]
    V4.window_wall(S, -4.4, [(-4.6, 4.3, 1.4, 2.0), (4.6, 4.3, 1.4, 2.0)], col=wall, frame='#e8e0cc', curtains='#7a5a3a' if not lau else '#c8a8a0', glare=False, motes_t=t)
    V4.side_walls(S, wall); V4.ceiling(S, 8.8, '#3a3028')
    C._town(S, -6.0, t)
    def deco():
        if bak or pub:
            for sx, tk in ((-1, 'bakb'), (1, 'bakr')):
                if bak: stbox(S, (sx * 3.2, 7.4, -4.12), (1.5, .42, .03), '#ffffff', tex24(tk), em=.4)
        elif spl:
            stbox(S, (-3.2, 7.4, -4.12), (1.2, .4, .03), '#ffffff', tex24('adi'), em=.45)
            stbox(S, (3.2, 7.4, -4.12), (1.2, .4, .03), '#ffffff', tex24('rudi'), em=.45)
        else:
            stbox(S, (0, 7.5, -4.12), (2.3, .42, .03), '#ffffff', tex24('sign'), em=.4)
        # shelves (shoes / bread / bottles)
        for sx in ((-1, 1) if not lau else (1,)):
            sbox(S, (sx * 3.2, 3.4, -4.1), (1.5, 2.6, .25), '#4a2e1e', .2)
            for r in range(4):
                y = 1.3 + r * 1.15
                sbox(S, (sx * 3.2, y, -3.92), (1.45, .04, .24), '#6a4228', .2)
                for j in range(4):
                    x = sx * 3.2 - 1.05 + j * .7
                    if bak: bread(S, (x, y + .04, -3.9), 1.3)
                    elif pub: S.rs.cvx(V(x, y + .04, -3.9), _cyl(.07, .32, 8, .03), M(('#3a6a3a', '#6a3a1e')[j % 2], .8))
                    else: shoe(S, (x, y + .04, -3.9), 1.6, (WHS, LEATH, BLU if (spl and sx < 0) else (RD if spl else '#1e1e22'), '#d8c8a8')[(j + r) % 4])
        if lau:   # laundry line with sheets on the left
            S.rs.cap(V(-6.4, 5.2, -3.6), V(-1.2, 5.2, -3.6), .015, M('#e8e8e8', .3))
            for j, cl_ in enumerate(('#f4f0e8', '#c8d8e8', '#f0d8c8')):
                sbox(S, (-5.6 + j * 1.5, 4.6, -3.58), (.5, .6, .01), cl_, .15)
        SX.wall_clock2(S, (5.8, 6.8, -4.18), 0, 4, 24)
    snc(S, deco)
    # work bench / counter centre: top y 1.3 at z -2.3
    sbox(S, (0, .64, -2.3), (1.8, .64, .45), '#6a4228', .25)
    sbox(S, (0, 1.3, -2.3), (1.9, .04, .52), '#a87a4a', .35)
    if bak:
        for j in range(6): bread(S, (-1.5 + j * .6, 1.34, -2.3), 1.2)
    elif pub:
        for j in range(4): S.rs.cvx(V(-1.2 + j * .8, 1.34, -2.35), _cyl(.06, .18, 10), M('#f0c050', .4, .05))
    else:
        last_shoe(S, (-.9, 1.34, -2.3), LEATH if not spl else BLU)
        last_shoe(S, (.9, 1.34, -2.3), WHS if not spl else RD)
        for j in range(3): shoe(S, (-.2 + j * .2, 1.34, -2.45 + j * .05), 1.0, (WHS, LEATH, '#d8c8a8')[j], R=Ry(.4 * j))
    if lau: washtub(S, (-2.4, 0, -1.75))
    if spl:   # chalk line across the floor + the two halves lit blue / red
        _al(S, (-4.0, 4.5, -.5), '#6a9aff', 1.1, 7); _al(S, (4.0, 4.5, -.5), '#ff6a5a', 1.1, 7)
    V4.floor_clutter(S, -7.2, -5.0, -.6, 1.6, 3, 41); V4.floor_clutter(S, 5.2, 7.2, -.6, 1.6, 3, 42)
    pendant(S, (-1.8, 8.8, -1.2), 1.0, 1.0, '#ffd890', 3.8, '#2a3a2a'); pendant(S, (2.0, 8.8, -1.4), 1.0, 1.0, '#ffd890', 3.8, '#2a3a2a')
    add_beam(S, (-4.6, 5.0, -4.3), (-1.6, 0, .6), 1.2, 2.2, '#fff0d0', .07)
    add_beam(S, (4.6, 5.0, -4.3), (1.6, 0, .6), 1.2, 2.2, '#fff0d0', .07)
    if pub: V4.string_lights(S, (-7.6, 7.9, -4.1), (7.6, 7.9, -4.1), 18, .45, t, cols=('#ffcf6a', '#ffe0a0'))
def shop_ground(mode='work'):
    g = V4.rug_ground(('#8a6a4a', '#82623e'), ('#7a3a2a', '#d8b070'), rx=(-3.0, 3.0), rz=(-1.2, 2.4), tile=True)
    if mode != 'split': return g
    def f(x, z):
        col = g(x, z)
        ln = np.abs(x) < .07
        col = np.where(ln[:, None], np.array([.95, .95, .92], np.float32)[None], col)
        side = np.where((x < 0)[:, None], np.array([.85, .92, 1.15], np.float32)[None], np.array([1.15, .9, .85], np.float32)[None])
        return (col * np.where(ln[:, None], 1.0, side)).astype(np.float32)
    return f
def SHP(c, lt, mode='work', shake=0.0, expo=1.1):
    S = V4.scene_int(c, lt, shake=shake); S.look = dict(V4.LOOK_INT, expo=expo); S._m24 = mode; shop24(S, lt, mode); return S
def shpd(S, dof=None): return done(S, shop_ground(S._m24), dof)
# stadium 1936 (crowd reverse angle from ep15/17)
def STAD(c, lt, cheer=1.0):
    S = CRW(c, lt, cheer); S.look = dict(S.look, expo=.85); return S
def stadd(S, dof=None): return crwd(S, dof)
# kids' room today (feet shot)
def KN24(c, lt):
    S = V4.scene_int(c, lt); S.look = dict(V4.LOOK_INT, expo=.95); MS.kids_now(S, lt); return S
def kn24d(S, dof=None): return done(S, MS.kids_ground(), dof)
# outdoor: cemetery / football pitch
def OUT24(c, lt, kind='cem'):
    S = V4.scene_out(c, lt); S._k24 = kind
    def f():
        for j, x in enumerate((-9, -5.5, 5.5, 9)): V4.tree_round(S, x, -7.5 - (j % 2) * 1.5, 6.0, j + 3, '#3f8a4a')
        for j in range(7): V4.tree_round(S, -12 + j * 4, -13, 7.0, j + 11, '#356f3e')
    snc(S, f)
    if kind == 'cem':
        for sx in (-1, 1):
            x = sx * 1.55
            sbox(S, (x, 1.0, -2.0), (.55, 1.0, .15), '#9a9aa2', .2); stbox(S, (x, 1.15, -1.848), (.45, .55, .002), '#ffffff', tex24('rip'), em=.0)
            sbox(S, (x, .05, -1.1), (.6, .05, .9), '#5a7a3a', .1)
            S.rs.cvx(V(x - .3 * sx, .08, -.5), _cyl(.08, .25, 8), M(BLU if sx < 0 else RD, .4))
        for j in range(6):
            x = -2.6 + j * 1.05
            sbox(S, (x, .5, -6.5), (.3, .5, .1), '#8a8a92', .2)
    else:
        for sx in (-1, 1):   # goal posts
            for dz in (-1.6, 1.6): S.rs.cap(V(sx * 9.0, 0, dz - 2), V(sx * 9.0, 2.4, dz - 2), .06, M('#f4f4f0', .4))
            S.rs.cap(V(sx * 9.0, 2.4, -3.6), V(sx * 9.0, 2.4, -.4), .06, M('#f4f4f0', .4))
    _al(S, (0, 6, 3), '#fff2d8', 1.0, 9)
    return S
def outd(S, dof=None):
    if S._k24 == 'cem': g = V4.rug_ground(('#5a8a3e', '#548236'), ('#b8ae98', '#a89e88'), rx=(-.6, .6), rz=(-6.0, 6.0))
    else: g = V4.rug_ground(('#3e9a46', '#36903e'), ('#3e9a46', '#f4f4f0'), rx=(-7.0, 7.0), rz=(-4.0, 3.0))
    return done(S, g, dof)

# ---------------- hook (frame 0 / loop): the two brothers forehead to forehead, furious, each holding up a shoe
A0 = (-.48, 0, .45); R0 = (.48, 0, .45)
def AHOLD(lt):
    P = pz(handR='grab', armL=(.9, .3, 1.5), handL='fist', head=(-.08, -.1, 0), lean=(.06, 0.))
    return I.reach('adi', A0, .7, P, 'r', (A0[0] + .18, 2.45 + .02 * math.sin(lt * 3), A0[2] + .62))
def RHOLD(lt):
    P = pz(handR='grab', armL=(.9, .3, 1.5), handL='fist', head=(-.08, .1, 0), lean=(.06, 0.))
    return I.reach('rudi', R0, -.7, P, 'r', (R0[0] - .2, 2.36 + .02 * math.sin(lt * 3 + 1), R0[2] + .62))
def hook_shot(lt, k, hook=True, c=None, tl=None):
    c = c or cam(k, ((.05, 2.85, 4.3), (0, 2.55, -2.4), 48), ((.0, 2.8, 3.9), (0, 2.57, -2.4), 47), pb=1.0)
    S = SHP(c, lt, 'split', expo=1.15)
    ha = guy(S, 'adi', A0, .7, P=AHOLD(lt), expr='angry', mouth=.5, blink=0.0)
    hr = guy(S, 'rudi', R0, -.7, P=RHOLD(lt), expr='angry', mouth=.5, blink=0.0)
    hshoe(S, ha, 'r', 1.3, BLU, flip=True); hshoe(S, hr, 'r', 1.3, WHS, flip=False, sole=RD)
    img = shpd(S, dof=(3.9, .05))
    if hook: img = hooktext(img, [('BROTHERS AT WAR', WHT), ('ADIDAS vs PUMA?!', YEL)], lt if tl is None else tl, y=.11, settle=False)
    return img

# s01 Two brothers hated each other so much... they built two of the biggest shoe brands on Earth.
@shot('s01')
def s01(u, lt, Tn):
    return hook_shot(lt, cl(lt / max(Tn, .1)))

# s02 You've probably got one of them on your feet.
K0 = (0, 0, -.6)
@shot('s02')
def s02(u, lt, Tn):
    k = cl(lt / max(Tn, .1))
    c = cam(k, ((.3, 1.4, 5.0), (0, 1.6, -.6), 52), ((.1, 1.6, 5.4), (0, 1.75, -.6), 52), pb=1.0); S = KN24(c, lt)
    P = I.reach('tb', K0, 0.0, pz(handR='point', armL=(.04, .15, .28), head=(.45, 0, 0), lean=(.1, 0.)), 'r', (K0[0] + .2, .8, K0[2] + .45))
    guy(S, 'tb', K0, 0.0, P=ST(P, lt), expr='shock', eyes='wide', mouth=.5)
    img = kn24d(S, dof=(2.6, .05))
    return holo(img, S, (0, 3.9, -.6), pan_big('', 'ON YOUR FEET?', None, YEL, YEL, '', None, 86), (440, 120), k=lt / .1, col=YEL, top=10)

# s03 Germany. A tiny town. Adi and Rudi Dassler make shoes in their mother's laundry room.
AB = (-.9, 0, -3.1); RB = (.9, 0, -3.1); MO = (-2.4, 0, -2.6)
def bench_adi(lt, nm='adi', pos=AB):
    bang = .06 * abs(math.sin(lt * 7))
    P = pz(handR='grab', handL='grab', head=(.35, 0, 0), torso=(.15, 0))
    P = I.reach(nm, pos, 0.0, P, 'l', (pos[0] - .08, 1.5, -2.32))
    return I.reach(nm, pos, 0.0, P, 'r', (pos[0] + .12, 1.62 + bang, -2.3))
@shot('s03')
def s03(u, lt, Tn):
    t1 = Wd('s03', 'adi', 1.6) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:   # through the window: tiny German town, into the laundry room
        c = cam(k, ((-1.4, 4.2, 6.0), (-4.6, 4.2, -4.4), 50), ((.0, 3.4, 5.6), (-.6, 2.4, -2.4), 48), pb=1.0); S = SHP(c, lt, 'laundry')
        img = shpd(S, dof=(8.5, .02))
        return datehit(img, 'GERMANY', st - .02, .3, YEL, 1.4)
    c = cam(k, ((-.75, 3.4, 5.4), (-.75, 2.0, -2.4), 52), ((-.7, 3.2, 4.8), (-.75, 2.0, -2.4), 50), pb=1.0); S = SHP(c, lt, 'laundry')
    ha = guy(S, 'adi', AB, 0.0, P=bench_adi(lt), expr='happy'); hammer(S, ha, 'r', lt)
    hr = guy(S, 'rudi', RB, 0.0, P=I.reach('rudi', RB, 0.0, pz(handL='grab', armR=(.5, .3, .8), head=(-.1, -.2, 0)), 'l', (RB[0] - .2, 1.45, -2.4)), expr='happy', talk=True)
    hshoe(S, hr, 'l', 1.2, LEATH)
    sc = .04 * math.sin(lt * 8)
    P = I.reach('mom24', MO, 0.0, pz(handR='grab', handL='grab', head=(.3, .2, 0), torso=(.35, 0)), 'r', (-2.08, .96 + sc, -1.85))
    guy(S, 'mom24', MO, 0.0, P=I.reach('mom24', MO, 0.0, P, 'l', (-2.32, .98 + sc, -1.85)), expr='happy')
    img = shpd(S, dof=(5.0, .03))
    return holo(img, S, (0, 4.6, -2.6), pan_big('', 'MOM\'S LAUNDRY ROOM', None, YEL, WHT, '', None, 76), (500, 120), k=st / .1, col=YEL, top=10)

# s04 Adi builds the shoes. Rudi sells them. Perfect team.
@shot('s04')
def s04(u, lt, Tn):
    t1 = Wd('s04', 'rudi', 1.0) - .1; t2 = Wd('s04', 'perfect', 2.0) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = cam(k, ((-.6, 3.1, 1.3), (-.9, 2.1, -2.6), 48), ((-.8, 3.05, .8), (-.9, 2.1, -2.6), 46), pb=1.0); S = SHP(c, lt, expo=.95)
        ha = guy(S, 'adi', AB, 0.0, P=bench_adi(lt), expr='think'); hammer(S, ha, 'r', lt)
        img = shpd(S, dof=(1.4, .05))
        return holo(img, S, (-.9, 4.3, -2.6), pan_big('', 'ADI BUILDS', None, CYAN, CYAN, '', None, 96), (400, 120), k=st / .1, col=CYAN, top=10)
    if i == 1:
        R1 = (.3, 0, .4)
        c = ccu(R1, k, .3, y=2.7, ty=.05); S = SHP(c, lt)
        P = I.reach('rudi', R1, -.15, pz(handL='grab', armR=(2.2, .5, .9), handR='open', head=(-.1, .1, 0)), 'l', (R1[0] - .45, 2.3, R1[2] + .45))
        h = guy(S, 'rudi', R1, -.15, P=ST(P, st), expr='laugh', talk=True); hshoe(S, h, 'l', 1.4, WHS)
        img = shpd(S, dof=(2.6, .05))
        return holo(img, S, (R1[0], 4.1, R1[2]), pan_big('', 'RUDI SELLS', None, RED, WHT, '', None, 96), (400, 120), k=st / .1, col=RED, top=10)
    c = two(k, 6.2, 0, 2.6, 42, -.4, 0); S = SHP(c, lt)
    for nm, pp, yy, P in I.handshake('adi', 'rudi', (0, 0, -.4), st):
        guy(S, nm, pp, yy, P=P, expr='laugh')
    img = shpd(S)
    return holo(img, S, (0, 4.4, -.4), pan_big('', 'PERFECT TEAM', None, GRN, GRN, '', None, 96), (420, 130), k=st / .08, col=GRN, top=10)

# s05 1936: Jesse Owens wins Olympic gold... wearing Dassler shoes.
O0 = (0, 0, .6)
@shot('s05')
def s05(u, lt, Tn):
    t1 = Wd('s05', 'wearing', 2.6) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:   # stadium crowd, Owens celebrates, arms up
        c = cam(k, ((.3, 2.6, 4.6), (0, 2.6, -1.0), 46), ((.0, 2.7, 3.6), (0, 2.7, -1.0), 44), pb=1.0); S = STAD(c, lt, 1.0)
        up = .15 * math.sin(lt * 5)
        P = pz(armR=(2.9, .4, .3 + up), armL=(2.9, .4, .3 + up), handR='fist', handL='fist', head=(-.2, 0, 0), shrug=.2)
        guy(S, 'owens', O0, 0.0, P=P, expr='laugh', mouth=.7)
        S.rs.cvx(V(O0[0], 2.0, O0[2] + .35), _cyl(.1, .025, 14), M('#f4c430', .9, .1), Rx(PI / 2))
        S.rs.cap(V(O0[0] - .12, 2.45, O0[2] + .24), V(O0[0], 2.08, O0[2] + .33), .015, M(RD, .3)); S.rs.cap(V(O0[0] + .12, 2.45, O0[2] + .24), V(O0[0], 2.08, O0[2] + .33), .015, M(RD, .3))
        img = stadd(S, dof=(3.6, .05))
        img = datehit(img, '1936', st - .02, .3, YEL, 1.3)
        return holo(img, S, (0, 4.4, O0[2]), pan_big('', 'OLYMPIC GOLD', None, YEL, YEL, '', None, 92), (440, 120), k=(st - 1.3) / .1, col=YEL, top=10) if st > 1.3 else img
    # macro on his spiked running shoes (feet), crowd flashes behind
    c = cam(k, ((1.6, .35, 1.3), (0, .15, .62), 34), ((1.25, .3, 1.0), (0, .15, .62), 30), pb=1.0); S = STAD(c, lt, 1.0)
    guy(S, 'owens', O0, 0.0, P=ST(pz(armR=(2.9, .4, .3), armL=(2.9, .4, .3), handR='fist', handL='fist'), st), expr='laugh')
    for sx in (-1, 1): shoe(S, (O0[0] + sx * .17, 0.0, O0[2] + .02), 1.15, LEATH, '#f4f0e8', R=Ry(-PI / 2), spikes=True)
    img = stadd(S, dof=(1.9, .06))
    img = sparkle(img, S, (0, .3, O0[2] + .2), st, 8)
    return holo(img, S, (0, 1.6, O0[2]), pan_big('', 'DASSLER SHOES', None, YEL, WHT, '', None, 86), (460, 120), k=st / .1, col=YEL, top=10)

# s06 The brothers get rich. And then... they start to hate each other.
@shot('s06')
def s06(u, lt, Tn):
    t1 = Wd('s06', 'and', 1.4) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = two(k, 8.8, 0, 2.4, 46, -.5, 0); S = SHP(c, lt)
        for nm, pp, yy, P in I.group_jump(['adi', 'rudi'], (0, 0, -.5), st, .1, gap=1.8, h=.7):
            guy(S, nm, pp, yy, P=P, expr='laugh')
        I.money_rain(S, (0, 0, -1.4), st, 40, 6.0)
        img = shpd(S)
        return holo(img, S, (0, 4.4, -.5), pan_big('', 'RICH!', None, GRN, GRN, '', None, 120), (320, 140), k=st / .08, col=GRN, top=10)
    c = cam(k, ((.0, 2.75, 3.4), (0, 2.5, -2.4), 44), ((.0, 2.7, 3.0), (0, 2.52, -2.4), 42), pb=1.0); S = SHP(c, lt, 'split', expo=1.05)
    guy(S, 'adi', A0, .7, P=ST(pz(armL=(.9, .3, 1.5), armR=(.9, .3, 1.5), handL='fist', handR='fist', lean=(.06, 0.)), st), expr='angry', mouth=.4)
    guy(S, 'rudi', R0, -.7, P=ST(pz(armL=(.9, .3, 1.5), armR=(.9, .3, 1.5), handL='fist', handR='fist', lean=(.06, 0.)), st), expr='angry', mouth=.4)
    img = shpd(S, dof=(3.2, .05))
    return holo(img, S, (0, 4.3, .45), pan_big('', 'HATE', None, RED, RED, '', None, 130), (320, 140), k=st / .06, col=RED, top=10)

# s07 Nobody knows why. Wives, money, the war. Pick one.
@shot('s07')
def s07(u, lt, Tn):
    tw = Wd('s07', 'wives', .8); tm = Wd('s07', 'money', 1.3); tr = Wd('s07', 'war', 1.8); tp = Wd('s07', 'pick', 2.2)
    i, st, sd = sub(lt, [0, tp - .1]); k = st / sd
    if i == 0:
        c = two(k, 7.0, 0, 2.6, 44, -.4, 0); S = SHP(c, lt)
        P = ST(pz(armR=(.9, .3, 1.5), handR='open', armL=(.9, .3, 1.5), handL='open', head=(.1, 0, 0), shrug=.9), st)
        guy(S, 'wkb', (-.7, 0, -.5), .3, P=P, expr='think'); guy(S, 'wkr', (.7, 0, -.5), -.3, P=P, expr='think')
        img = shpd(S)
        w = 'WIVES?' if lt < tm - .05 else ('MONEY?' if lt < tr - .05 else 'THE WAR?')
        k2 = (lt - (tw if lt < tm - .05 else (tm if lt < tr - .05 else tr))) / .08
        return holo(img, S, (0, 4.4, -.5), pan_big('', w, None, YEL, YEL, '', None, 110), (380, 130), k=k2, col=YEL, top=10)
    c = ccu(R0, k, -.3, y=2.7, ty=.05); S = SHP(c, lt, 'split')
    guy(S, 'rudi', R0, -.2, P=ST(pz(armR=(.9, .3, 1.5), handR='open', armL=(.9, .3, 1.5), handL='open', head=(.1, 0, 0), shrug=.9), st), expr='happy')
    img = shpd(S, dof=(2.6, .05))
    return hooktext(img, [('PICK ONE.', YEL)], st, y=.11, settle=True)

# s08 In 1948, they split the company in two. Even the workers had to pick a side.
@shot('s08')
def s08(u, lt, Tn):
    t1 = Wd('s08', 'even', 2.4) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:   # back to back on the chalk line, then each walks away to his half
        c = cam(k, ((0, 4.8, 9.2), (0, 1.9, -1.0), 50), ((0, 4.3, 8.4), (0, 2.0, -1.0), 48), pb=1.0); S = SHP(c, lt, 'split')
        d = .45 + .7 * ease(cl((st - .5) / 1.4))
        Pw = ST(pz(armR=(.5, .3, .8), armL=(.5, .3, .8), handR='fist', handL='fist', head=(.1, 0, 0)), st)
        guy(S, 'adi', (-d, 0, -.6), -PI / 2 + .5, P=Pw, expr='angry')
        guy(S, 'rudi', (d, 0, -.6), PI / 2 - .5, P=Pw, expr='angry')
        img = shpd(S)
        return datehit(img, '1948', st - .02, .3, YEL, 1.3)
    c = two(k, 9.6, 0, 2.8, 46, -.6, 0); S = SHP(c, lt, 'split')
    pb, yb, Pb0 = I.walk(st, 0.0, 1.6, (-.9, 0, -.4), (-1.5, 0, -.6), yaw_end=-.5)
    pr, yr, Pr0 = I.walk(st, 0.0, 1.6, (.9, 0, -.4), (1.5, 0, -.6), yaw_end=.5)
    hb = guy(S, 'wkb', pb, yb, P=I.reach('wkb', pb, yb, padd(Pb0, dict(handR='grab', handL='open')), 'r', (pb[0] + .4 * math.sin(yb), 1.5, pb[2] + .4 * math.cos(yb))), expr='think')
    I.prop_in_hand(S, hb, 'r', 'box', '#a87a4a')
    hr = guy(S, 'wkr', pr, yr, P=I.reach('wkr', pr, yr, padd(Pr0, dict(handL='grab', handR='open')), 'l', (pr[0] + .4 * math.sin(yr), 1.5, pr[2] + .4 * math.cos(yr))), expr='think')
    I.prop_in_hand(S, hr, 'l', 'box', '#a87a4a')
    img = shpd(S)
    return holo(img, S, (0, 4.5, -.6), pan_big('', 'PICK A SIDE', None, YEL, WHT, '', None, 96), (420, 130), k=st / .1, col=YEL, top=10)

# s09 Rudi moves across the river and starts his own brand. He calls it... Puma.
@shot('s09')
def s09(u, lt, Tn):
    tp = Wd('s09', 'puma', 2.8)
    i, st, sd = sub(lt, [0, tp - .25]); k = st / sd
    if i == 0:   # aerial: tiny town by the river (through the window), Rudi walking out with a box
        c = cam(k, ((.2, 2.6, 4.6), (3.4, 2.9, -4.4), 46), ((1.0, 2.6, 4.0), (3.8, 2.9, -4.4), 44), pb=1.0); S = SHP(c, lt, 'split')
        p_, y_, Pw = I.walk(st, 0.0, max(sd, .1), (1.2, 0, -.8), (2.8, 0, -.8), yaw_end=.9)
        h = guy(S, 'rudi', p_, y_, P=I.reach('rudi', p_, y_, padd(Pw, dict(handR='grab', handL='open')), 'r', (p_[0] + .42 * math.sin(y_), 1.5, p_[2] + .42 * math.cos(y_))), expr='happy')
        I.prop_in_hand(S, h, 'r', 'box', '#a87a4a')
        img = shpd(S, dof=(5.0, .03))
        return holo(img, S, (4.6, 5.6, -4.2), pan_big('', 'ACROSS THE RIVER', None, CYAN, WHT, '', None, 78), (500, 120), k=st / .1, col=CYAN, top=10)
    R2 = (2.6, 0, .2)
    c = ccu(R2, k, -.3, y=2.7, ty=.05); S = SHP(c, lt, 'split')
    P = I.reach('rudi', R2, -.2, pz(handL='grab', armR=(2.4, .5, .6), handR='fist', head=(-.2, .1, 0)), 'l', (R2[0] - .45, 2.35, R2[2] + .45))
    h = guy(S, 'rudi', R2, -.2, P=ST(P, st), expr='laugh', talk=True); hshoe(S, h, 'l', 1.5, RD)
    img = shpd(S, dof=(2.6, .05))
    img = sparkle(img, S, (R2[0] - .45, 2.5, R2[2] + .45), st, 8)
    return holo(img, S, (R2[0], 4.1, R2[2]), pan_big('', 'PUMA', None, RED, RED, '', None, 130), (340, 140), k=st / .06, col=RED, top=10)

# s10 Adi takes his name: Adi, plus Das. Adidas.
@shot('s10')
def s10(u, lt, Tn):
    ta = Wd('s10', 'adi', 1.0, 1); td = Wd('s10', 'das', 1.6); tt = Wd('s10', 'adidas', 2.2)
    A2 = (-2.6, 0, .2)
    k = cl(lt / max(Tn, .1))
    c = ccu(A2, k, .3, y=2.7, ty=.05); S = SHP(c, lt, 'split')
    P = I.reach('adi', A2, .2, pz(handR='grab', armL=(2.4, .5, .6), handL='point', head=(-.2, -.1, 0)), 'r', (A2[0] + .45, 2.35, A2[2] + .45))
    h = guy(S, 'adi', A2, .2, P=ST(P, lt), expr='excited' if lt < tt else 'laugh', talk=True); hshoe(S, h, 'r', 1.5, BLU)
    img = shpd(S, dof=(2.6, .05))
    if lt < td - .05: w = 'ADI'
    elif lt < tt - .05: w = 'ADI + DAS'
    else: w = 'ADIDAS'
    kk = (lt - (ta if lt < td - .05 else (td if lt < tt - .05 else tt))) / .08
    if lt >= tt: img = sparkle(img, S, (A2[0] + .45, 2.5, A2[2] + .45), lt - tt, 8)
    return holo(img, S, (A2[0], 4.1, A2[2]), pan_big('', w, None, CYAN, CYAN, '', None, 96 if w == 'ADI' else 120), (420, 140), k=kk, col=CYAN, top=10)

# s11 The whole town splits too. Separate bakeries. Separate pubs. Separate barbers.
@shot('s11')
def s11(u, lt, Tn):
    tb = Wd('s11', 'separate', 1.4); tpu = Wd('s11', 'separate', 2.4, 1)
    i, st, sd = sub(lt, [0, tb - .1, tpu - .1]); k = st / sd
    if i == 0:
        c = cam(k, ((0, 6.0, 6.6), (0, 2.0, -1.0), 52), ((0, 5.0, 5.8), (0, 2.0, -1.0), 50), pb=1.0); S = SHP(c, lt, 'split')
        for j, nm in enumerate(('wkb', 'tb')): guy(S, nm, (-1.2 - j * .9, 0, -.2 - j * .9), .5, P=ST(pz(armR=(.9, .3, 1.5), armL=(.9, .3, 1.5), handR='fist', handL='fist'), st), expr='angry')
        for j, nm in enumerate(('wkr', 'tr')): guy(S, nm, (1.2 + j * .9, 0, -.2 - j * .9), -.5, P=ST(pz(armR=(.9, .3, 1.5), armL=(.9, .3, 1.5), handR='fist', handL='fist'), st), expr='angry')
        img = shpd(S)
        return holo(img, S, (0, 4.8, -.6), pan_big('', 'TOWN SPLIT', None, YEL, YEL, '', None, 110), (400, 130), k=st / .08, col=YEL, top=10)
    if i == 1:   # bakeries: blue baker vs red baker, each holding his bread
        c = two(k, 7.6, 0, 2.6, 46, -.5, 0); S = SHP(c, lt, 'bakery')
        Pb = I.reach('bkb', (-.8, 0, -.5), .35, pz(handR='grab', armL=(.9, .3, 1.5), handL='fist'), 'r', (-.45, 1.9, -.1))
        Pr = I.reach('bkr', (.8, 0, -.5), -.35, pz(handL='grab', armR=(.9, .3, 1.5), handR='fist'), 'l', (.45, 1.9, -.1))
        hb = guy(S, 'bkb', (-.8, 0, -.5), .35, P=Pb, expr='angry'); hr = guy(S, 'bkr', (.8, 0, -.5), -.35, P=Pr, expr='angry')
        a = hand(hb, 'r', (0, .02, .06)); bread(S, (a[0], a[1] - .06, a[2]), 1.0)
        a = hand(hr, 'l', (0, .02, .06)); bread(S, (a[0], a[1] - .06, a[2]), 1.0)
        img = shpd(S)
        return holo(img, S, (0, 4.4, -.5), pan_big('', '2 BAKERIES', None, YEL, WHT, '', None, 100), (400, 130), k=st / .08, col=YEL, top=10)
    c = two(k, 6.4, 0, 2.6, 44, -.5, 0); S = SHP(c, lt, 'pub', expo=1.0)
    Pb = I.reach('tb', (-.8, 0, -.5), .35, pz(handR='grab', armL=(.5, .3, .8), head=(-.05, .2, 0)), 'r', (-.45, 2.05, -.1))
    Pr = I.reach('tr', (.8, 0, -.5), -.35, pz(handL='grab', armR=(.5, .3, .8), head=(-.05, -.2, 0)), 'l', (.45, 2.05, -.1))
    hb = guy(S, 'tb', (-.8, 0, -.5), .35, P=Pb, expr='angry'); hr = guy(S, 'tr', (.8, 0, -.5), -.35, P=Pr, expr='angry')
    tbar = Wd('s11', 'separate', 3.4, 2) - .05
    if lt < tbar: mug(S, hb, 'r'); mug(S, hr, 'l')
    else:
        for hh, sd_, cc in ((hb, 'r', BLU), (hr, 'l', RD)):
            a = V(*hand(hh, sd_, (0, .02, .07))); S.rs.cap(a, a + V(.02, .22, .04), .012, M('#c8ccd4', .9)); S.rs.cap(a, a + V(-.04, .22, .02), .012, M('#c8ccd4', .9)); S.rs.ell(a - V(0, .03, 0), V(.035, .02, .02), M(cc, .3))
    img = shpd(S)
    w = '2 PUBS' if lt < tbar else '2 BARBERS'
    return holo(img, S, (0, 4.4, -.5), pan_big('', w, None, YEL, WHT, '', None, 84), (400, 130), k=st / .08, col=YEL, top=10)

# s12 People check your shoes before they talk to you. They call it "the town of bent necks."
@shot('s12')
def s12(u, lt, Tn):
    t1 = Wd('s12', 'they', 2.0, 1) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    bend = ease(cl(st / .6))
    Pb = pz(armR=(.04, .15, .28), armL=(.04, .15, .28), head=(.55 * bend, .15, 0), lean=(.12 * bend, 0.))
    if i == 0:   # waouh: low camera at the shoes, two people meet and stare down
        c = cam(k, ((-.1, .75, 3.8), (0, .5, -.6), 52), ((.15, .85, 3.2), (0, .6, -.6), 50), pb=1.0); S = SHP(c, lt, 'split')
        guy(S, 'tb', (-.85, 0, -.6), PI / 2 - .3, P=Pb, expr='think'); guy(S, 'tr', (.85, 0, -.6), -PI / 2 + .3, P=Pb, expr='think')
        img = shpd(S, dof=(2.2, .05))
        return holo(img, S, (0, 3.6, -.6), pan_big('', 'SHOES FIRST', None, YEL, YEL, '', None, 96), (420, 120), k=st / .08, col=YEL, top=10)
    c = two(k, 6.6, 0, 2.7, 44, -.6, 0); S = SHP(c, lt, 'split')
    guy(S, 'tb', (-1.05, 0, -.6), PI / 2 - .5, P=pz(armR=(.04, .15, .28), armL=(.04, .15, .28), head=(.55, .15, 0), lean=(.12, 0.)), expr='think')
    guy(S, 'tr', (1.05, 0, -.6), -PI / 2 + .5, P=pz(armR=(.04, .15, .28), armL=(.04, .15, .28), head=(.55, -.15, 0), lean=(.12, 0.)), expr='think')
    img = shpd(S)
    return holo(img, S, (0, 4.5, -.6), pan_big('', 'TOWN OF BENT NECKS', None, YEL, WHT, '', None, 74), (520, 120), k=st / .1, col=YEL, top=10)

# s13 The brothers never make peace. They're buried at opposite ends of the same cemetery. Seriously.
@shot('s13')
def s13(u, lt, Tn):
    t1 = Wd('s13', 'buried', 2.0) - .45; t2 = Wd('s13', 'seriously', 3.8) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = cam(k, ((.0, 2.8, 5.0), (0, 2.45, -2.4), 46), ((.0, 2.75, 4.6), (0, 2.47, -2.4), 44), pb=1.0); S = SHP(c, lt, 'split', expo=1.0)
        guy(S, 'adi', A0, -.6, P=ST(pz(armL=(.9, .3, 1.5), armR=(.9, .3, 1.5), handL='fist', handR='fist', head=(.1, 0, 0)), st), expr='angry')
        guy(S, 'rudi', R0, .6, P=ST(pz(armL=(.9, .3, 1.5), armR=(.9, .3, 1.5), handL='fist', handR='fist', head=(.1, 0, 0)), st), expr='angry')
        img = shpd(S, dof=(3.2, .05))
        return holo(img, S, (0, 4.3, .45), pan_big('', 'NO PEACE', None, RED, RED, '', None, 120), (360, 140), k=st / .08, col=RED, top=10)
    if i == 1:   # cemetery crane: two graves at opposite ends
        e = ease(cl(st / max(sd, .1)))
        c = cam(e, ((0, 1.6, 4.0), (0, 1.0, -2.0), 52), ((0, 5.5, 6.5), (0, .8, -2.0), 56), pb=1.0); S = OUT24(c, lt, 'cem')
        img = outd(S, dof=(7.0, .02))
        return holo(img, S, (0, 3.6, -2.0), pan_big('', 'OPPOSITE ENDS', None, YEL, WHT, '', None, 88), (460, 120), k=st / .1, col=YEL, top=10)
    c = ccu(A0, k, -.3, y=2.7, ty=.05); S = SHP(c, lt, 'split')
    guy(S, 'adi', A0, .1, P=ST(pz(armR=(.9, .3, 1.5), handR='open', armL=(.9, .3, 1.5), handL='open', head=(.1, 0, 0), shrug=.9), st), expr='shock', eyes='wide', mouth=.4)
    img = shpd(S, dof=(2.6, .05))
    return hooktext(img, [('SERIOUSLY.', YEL)], st, y=.11, settle=True)

# s14 Sixty years later, the two companies finally play one friendly football match.
F1 = (-.6, 0, -.4); F2 = (.6, 0, -.4)
@shot('s14')
def s14(u, lt, Tn):
    t1 = Wd('s14', 'friendly', 2.4) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:   # pitch: blue shirt and red shirt players, ball between them
        c = cam(k, ((.0, 2.6, 6.6), (0, 1.5, -.6), 48), ((.3, 2.7, 5.8), (0, 1.7, -.6), 46), pb=1.0); S = OUT24(c, lt, 'pitch')
        kk = math.sin(min(st * 6, PI))
        guy(S, 'wkb', (-1.3, 0, -.6), .9, P=padd(ST(pz(armR=(.04, .15, .28), armL=(.04, .15, .28), head=(.3, .2, 0)), st), dict(legR=(.9 * kk, .2))), expr='laugh')
        guy(S, 'wkr', (1.3, 0, -.6), -.9, P=ST(pz(armR=(.04, .15, .28), armL=(.04, .15, .28), head=(.3, -.2, 0)), st), expr='laugh')
        bk = cl((st - .25) / max(sd - .25, .1))
        ball(S, (-1.0 + 2.0 * ease(bk), .15 + .4 * math.sin(PI * bk), -.5))
        img = outd(S, dof=(4.6, .03))
        return datehit(img, '60 YEARS LATER', st - .02, .13, YEL, 1.5)
    c = two(k, 6.4, 0, 2.6, 42, -.4, 0); S = OUT24(c, lt, 'pitch')
    for nm, pp, yy, P in I.handshake('wkb', 'wkr', (0, 0, -.4), st):
        guy(S, nm, pp, yy, P=P, expr='laugh')
    ball(S, (0, .15, .3))
    img = outd(S)
    return holo(img, S, (0, 4.4, -.4), pan_big('', 'ONE MATCH', None, GRN, GRN, '', None, 110), (380, 130), k=st / .08, col=GRN, top=10)

# s15 So check your shoes... because two brothers hated each other so much... -> LOOP to frame 0
@shot('s15')
def s15(u, lt, Tn):
    kk = cl(lt / Tn)
    c = cam(kk, ((.1, 2.9, 4.8), (0, 2.53, -2.4), 49), ((.05, 2.85, 4.3), (0, 2.55, -2.4), 48), pb=1.0)
    return hook_shot(lt - Tn, 0.0, hook=(Tn - lt < .55), c=c, tl=0.0)
