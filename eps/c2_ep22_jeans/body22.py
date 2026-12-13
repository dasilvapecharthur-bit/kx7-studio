# ================================================================== ep22 Jeans / Jacob Davis (v5): cast, props, sets, shots
JEAN = '#3a64b0'; JEAN2 = '#4a78c4'; COPPER = '#d8873a'; ORNG = '#e8902a'
PM.CAST.update({
 'jacob':  dict(skin='#ecc0a0', hair='#2a1c14', top='#d8ccb4', pants='#3a3430', shoes='#1e1612', glasses='round', hairstyle='slick', beard='full', bcol='#2a1c14',
                tie='#2a2a34', tuck=True, sleeves='rolled', h=.98, w=1.0, jaw=1.02, seed=2201),
 'mrs':    dict(skin='#f0c8a4', hair='#6a3a1e', top='#7a3a5a', pants='#7a3a5a', shoes='#2a1a14', glasses=False, hairstyle='long', beard=None, detail='crew', trim='#f4ecd8',
                h=.93, w=.92, jaw=.9, seed=2202),
 'woody':  dict(skin='#d8a07a', hair='#6a3a1a', top='#c8302a', pants='#5a4a38', shoes='#2a1c12', glasses=False, hairstyle='spiky', beard='full', bcol='#6a3a1a', detail='crew',
                pattern='checks', pcol='#2a1a1a', h=1.06, w=1.2, jaw=1.1, belly=1.05, seed=2203),
 'levi':   dict(skin='#ecc4a4', hair='#3a2a22', top='#22242c', pants='#22242c', shoes='#101014', glasses=False, hairstyle='slick', beard='full', bcol='#4a3a30', tie='#8a2a2a',
                tuck=True, h=1.0, w=1.04, jaw=1.04, belly=1.08, seed=2204),
 'wk1':    dict(skin='#c48a62', hair='#201814', top='#8a8a80', pants=JEAN, shoes='#2a2018', glasses=False, hairstyle='curly', beard='stubble', bcol='#201814', detail='crew', h=.98, w=1.04, jaw=1.04, seed=2205),
 'wk2':    dict(skin='#ecc4a0', hair='#a8743e', top='#d8823a', pants=JEAN, shoes='#2a2018', glasses=False, hairstyle='wavy', beard='full', bcol='#a8743e', detail='crew', h=1.0, w=1.08, jaw=1.06, seed=2206),
 'kidnow':  dict(skin='#c89070', hair='#1a1410', top='#ff7a1a', pants=JEAN2, shoes='#e8e8ea', glasses=False, hairstyle='curly', beard=None, detail='hoodie', h=.8, w=.86, jaw=.88, seed=710),
 'kidnow2': dict(skin='#f0c8a4', hair='#5a3a1e', top='#ffd23a', pants=JEAN, shoes='#d8282a', glasses=False, hairstyle='long', beard=None, detail='hoodie', h=.78, w=.84, jaw=.86, seed=711),
})
PH.update(jacob=.3, mrs=1.1, woody=2.2, levi=.8, wk1=1.7, wk2=.5)

# ---------------- textures
def _tex22(kind):
    if kind == 'sign':
        return SX._sign_img('J. DAVIS  ·  TAILOR', (1100, 200), (40, 24, 14), (236, 196, 110), fs=84, border=(236, 196, 110))
    if kind == 'sfsign':
        return SX._sign_img('SAN FRANCISCO  ·  WORK PANTS', (1200, 200), (30, 30, 44), (236, 196, 110), fs=72, border=(236, 196, 110))
    if kind == 'patch':
        W_, H_ = 420, 260; im = Image.new('RGB', (W_, H_), (150, 96, 52)); d = ImageDraw.Draw(im)
        d.rectangle((10, 10, W_ - 10, H_ - 10), outline=(90, 52, 24), width=8)
        d.text((W_ / 2, H_ / 2), "LEVI'S", font=fnt(130, 'black'), fill=(70, 38, 16), anchor='mm'); return im
    if kind in ('letter', 'patent'):
        W_, H_ = 360, 480; im = Image.new('RGB', (W_, H_), (244, 236, 214)); d = ImageDraw.Draw(im)
        if kind == 'patent':
            d.text((W_ / 2, 60), 'PATENT', font=fnt(64, 'black'), fill=(40, 30, 24), anchor='mm')
            d.text((W_ / 2, 120), 'No. 139,121', font=fnt(40, 'black'), fill=(120, 40, 30), anchor='mm')
            d.ellipse((W_ / 2 - 50, 360, W_ / 2 + 50, 460), fill=(190, 40, 40))
            for j in range(6): d.line((40, 180 + j * 26, W_ - 40, 180 + j * 26), fill=(90, 80, 70), width=4)
        else:
            d.text((40, 50), 'Dear Mr. Strauss,', font=fnt(34, 'black'), fill=(40, 40, 80), anchor='lm')
            for j in range(10): d.line((40, 110 + j * 30, W_ - 40 - (j % 3) * 30, 110 + j * 30), fill=(60, 60, 110), width=4)
            d.text((W_ - 60, 440), 'J. Davis', font=fnt(34, 'black'), fill=(40, 40, 80), anchor='rm')
        return im
    if kind == 'blanket':
        W_, H_ = 400, 300; im = Image.new('RGB', (W_, H_), (122, 52, 36)); d = ImageDraw.Draw(im)
        for j in range(5): d.rectangle((0, 30 + j * 56, W_, 44 + j * 56), fill=(212, 168, 70))
        return im
    return Image.new('RGB', (8, 8), (255, 255, 255))
def tex22(kind): return stimg('ep22_' + kind, lambda: _tex22(kind))

# ---------------- props
def rivet(S, p, s=1.0, glow=.25):
    S.rs.ell(V(*p), V(.028, .028, .016) * s, M(COPPER, .95, glow))
def jeans_flat(S, p, s=1.0, rivets=4, patch=False):
    """jeans lying flat on a table, waist toward -z, base point p (table top)"""
    O = V(*p); u = s
    sbox(S, tuple(O + V(0, .03 * u, -.05 * u)), (.42 * u, .03 * u, .1 * u), JEAN, .2)          # waist
    for sx in (-1, 1):
        sbox(S, tuple(O + V(sx * .2 * u, .025 * u, .55 * u)), (.2 * u, .025 * u, .5 * u), JEAN, .2)
        S.rs.cap(O + V(sx * .2 * u, .056 * u, .1 * u), O + V(sx * .2 * u, .056 * u, 1.0 * u), .006 * u, M(ORNG, .3))
    sbox(S, tuple(O + V(0, .062 * u, -.08 * u)), (.42 * u, .006 * u, .015 * u), ORNG, .3)
    pts = [(-.3, .02), (.3, .02), (-.12, .1), (.12, .1)][:rivets]
    for (x, z) in pts: rivet(S, tuple(O + V(x * u, .065 * u, z * u)), 1.2 * u, .3)
    if patch: stbox(S, tuple(O + V(.25 * u, .065 * u, -.06 * u)), (.08 * u, .004, .05 * u), '#ffffff', tex22('patch'), em=.1)
def jeans_hang(S, top, s=1.0, rivets=True, patch=False):
    """jeans hanging straight down from a waist point (held / on a hook); faces the camera (+z)"""
    O = V(*top); u = s
    sbox(S, tuple(O + V(0, -.06 * u, 0)), (.27 * u, .06 * u, .045 * u), JEAN, .2)
    sbox(S, tuple(O + V(0, -.2 * u, 0)), (.26 * u, .09 * u, .04 * u), JEAN, .2)
    for sx in (-1, 1):
        sbox(S, tuple(O + V(sx * .14 * u, -.72 * u, 0)), (.115 * u, .46 * u, .04 * u), JEAN, .2)
        S.rs.cap(O + V(sx * .14 * u, -.3 * u, .045 * u), O + V(sx * .14 * u, -1.15 * u, .045 * u), .006 * u, M(ORNG, .3))
    S.rs.cap(O + V(-.26 * u, -.12 * u, .047 * u), O + V(.26 * u, -.12 * u, .047 * u), .006 * u, M(ORNG, .3))
    for sx in (-1, 1):   # front pocket curves + rivets on the pocket corners
        S.rs.cap(O + V(sx * .24 * u, -.13 * u, .047 * u), O + V(sx * .12 * u, -.26 * u, .047 * u), .007 * u, M(ORNG, .3))
        if rivets: rivet(S, tuple(O + V(sx * .24 * u, -.13 * u, .052 * u)), 1.3 * u, .3); rivet(S, tuple(O + V(sx * .12 * u, -.26 * u, .052 * u)), 1.3 * u, .3)
    if patch: stbox(S, tuple(O + V(.14 * u, -.07 * u, .052 * u)), (.08 * u, .05 * u, .004), '#ffffff', tex22('patch'), em=.1)
def hjeans(S, h, side='r', s=1.0, **kw):
    a = np.asarray(hand(h, side, (0, .02, .05)))
    jeans_hang(S, (a[0], a[1] + .04 * s, a[2]), s, **kw)
def axe(S, h, side='l'):
    a = np.asarray(hand(h, side, (0, .1, .04))); b = np.asarray(hand(h, side, (0, -.55, .06)))
    S.rs.cap(V(*a), V(*b), .03, M('#a8743a', .3))
    top = a + (a - b) * .18
    S.rs.pbox(V(*top) + V(.1, 0, 0), V(.12, .08, .025), M('#7a7a84', .8), h['R_' + side])
def pen(S, h, side='r', tip=None):
    a = np.asarray(hand(h, side, (0, .02, .04))); b = np.asarray(tip) if tip is not None else np.asarray(hand(h, side, (0, -.12, .12)))
    S.rs.cap(V(*a), V(*b), .01, M('#1a1a20', .6))
def shears(S, h, side='r'):
    g = np.asarray(hand(h, side, (0, -.03, .05)))
    for dx in (-.03, .03): S.rs.cap(V(*g), V(g[0] + dx, 1.37, g[2] + .26), .012, M('#c8ccd4', .85))
    S.rs.ell(V(g[0], g[1] + .02, g[2]), V(.04, .025, .04), M('#1a1a20', .4))
def sheet(S, h, kind='letter', side='r', s=1.0):
    a = np.asarray(hand(h, side, (0, .1, .07)))
    stbox(S, (a[0], a[1] + .16 * s, a[2] + .02), (.17 * s, .23 * s, .005), '#ffffff', tex22(kind), em=.12)
def bolt(S, p, col, L=1.0):
    S.rs.cap(V(p[0] - L / 2, p[1], p[2]), V(p[0] + L / 2, p[1], p[2]), .16, M(col, .25))

# ---------------- set: Reno tailor shop 1870 (mode 'shop') / San Francisco work-pants shop (mode 'sf')
def tailor70(S, t=0.0, mode='shop', crowd_lamps=True):
    sf = mode == 'sf'
    V4.window_wall(S, -4.4, [(-4.6, 4.3, 1.4, 2.0), (4.6, 4.3, 1.4, 2.0)], col='#5a4030' if not sf else '#3e3a44', frame='#e8e0cc', curtains='#2a4a7a', glare=False, motes_t=t)
    V4.side_walls(S, '#56402e' if not sf else '#44404a'); V4.ceiling(S, 8.8, '#3a3028')
    C._town(S, -6.0, t)
    def deco():
        sbox(S, (0, 3.6, -4.1), (2.3, 3.0, .25), '#4a2e1e', .2)        # shelves of fabric bolts
        rng = random.Random(7)
        for r in range(4):
            y = 1.4 + r * 1.25
            sbox(S, (0, y, -3.9), (2.2, .04, .25), '#6a4228', .2)
            for j in range(4):
                col = (JEAN, '#c8b088', JEAN2, '#8a5a3a', '#3a3a44')[rng.randint(0, 4)]
                S.rs.cap(V(-1.65 + j * 1.1 - .45, y + .2, -3.9), V(-1.65 + j * 1.1 + .45, y + .2, -3.9), .16, M(col, .25))
        stbox(S, (0, 7.5, -4.12), (2.3, .42, .03), '#ffffff', tex22('sfsign' if sf else 'sign'), em=.4)
        SX.wall_clock2(S, (5.8, 6.8, -4.18), 0, 4, 20)
        # horse blankets with copper rivets on the left wall (shop) / hanging jeans (sf)
        for k in range(2):
            zc = -2.6 + k * 1.7
            if not sf:
                stbox(S, (-7.8, 3.6, zc), (.03, 1.1, .7), '#ffffff', tex22('blanket'), R=Ry(PI / 2), faces=('+z',), em=.08)
                for j in range(4): rivet(S, (-7.74, 4.5 - (j // 2) * 1.8, zc - .55 + (j % 2) * 1.1), 2.2, .6)
        for x in (7.82,):
            for k in range(5): sbox(S, (x, 1.6 + k * .6, 1.0), (.02, .05, 1.0), '#4a2e1e', .2)
    snc(S, deco)
    # cutting table (centre-left): top y 1.3 at z -2.3, x -2.9..-.1 ; second table right
    sbox(S, (-1.5, .64, -2.3), (1.4, .64, .45), '#6a4228', .25)
    sbox(S, (-1.5, 1.3, -2.3), (1.5, .04, .52), '#a87a4a', .35)
    sbox(S, (2.0, .64, -2.5), (1.2, .64, .4), '#6a4228', .25)
    sbox(S, (2.0, 1.3, -2.5), (1.3, .04, .46), '#a87a4a', .35)
    # rivet tray + spool on the right table
    sbox(S, (1.3, 1.37, -2.45), (.22, .04, .15), '#5a3a22', .2)
    for j in range(14): rivet(S, (1.14 + (j % 7) * .05, 1.42, -2.52 + (j // 7) * .1), 1.0, .35)
    S.rs.cvx(V(2.4, 1.34, -2.5), _cyl(.08, .16, 10), M(ORNG, .4))
    if sf:
        for sx in (-1, 1): S.rs.cap(V(-3.8 + sx * .55, 0, -1.9), V(-3.8 + sx * .55, 3.6, -1.9), .05, M('#6a4228', .3))
        S.rs.cap(V(-4.4, 3.55, -1.9), V(-3.2, 3.55, -1.9), .05, M('#6a4228', .3))
        jeans_hang(S, (-3.8, 3.5, -1.85), 1.5, patch=True)
        for j in range(4):
            for k in range(5): jeans_flat(S, (1.6 + (j % 2) * .9, 1.34 + k * .07, -2.55 + (j // 2) * .0 - .0), .45, 0)
        for r_ in range(2):
            for j in range(3): sbox(S, (-6.2 + j * .55, .14 + r_ * .28, -2.6), (.25, .14, .35), JEAN, .2)
    else:
        bolt(S, (-2.5, 1.48, -2.45), JEAN, .9)
        # horse-blanket rack (left): blanket with copper rivets on the corners
        for sx in (-1, 1): S.rs.cap(V(-4.4 + sx * 1.0, 0, -2.0), V(-4.4 + sx * 1.0, 2.75, -2.0), .05, M('#6a4228', .3))
        S.rs.cap(V(-5.45, 2.7, -2.0), V(-3.35, 2.7, -2.0), .05, M('#6a4228', .3))
        stbox(S, (-4.4, 1.85, -1.97), (.9, .82, .02), '#ffffff', tex22('blanket'), em=.05)
        for (x, y) in ((-5.2, 2.55), (-3.6, 2.55), (-5.2, 1.15), (-3.6, 1.15), (-4.4, 2.55)): rivet(S, (x, y, -1.93), 2.6, .3)
    V4.floor_clutter(S, -7.2, -5.0, -.6, 1.6, 3, 21); V4.floor_clutter(S, 5.2, 7.2, -.6, 1.6, 3, 22)
    pendant(S, (-1.8, 8.8, -1.2), 1.0, 1.0, '#ffd890', 3.6, '#2a3a2a'); pendant(S, (2.0, 8.8, -1.4), 1.0, 1.0, '#ffd890', 3.6, '#2a3a2a')
    add_beam(S, (-4.6, 5.0, -4.3), (-1.6, 0, .6), 1.2, 2.2, '#fff0d0', .07)
    add_beam(S, (4.6, 5.0, -4.3), (1.6, 0, .6), 1.2, 2.2, '#fff0d0', .07)
    V4.string_lights(S, (-7.6, 7.9, -4.1), (7.6, 7.9, -4.1), 18, .45, t, cols=('#ffcf6a', '#ffe0a0'))
def tailor_ground(): return V4.rug_ground(('#7a5a3e', '#725438'), ('#2a4a7a', '#d8b070'), rx=(-3.0, 3.0), rz=(-1.2, 2.4), tile=True)
def TL(c, lt, mode='shop', shake=0.0, expo=1.08):
    S = V4.scene_int(c, lt, shake=shake); S.look = dict(V4.LOOK_INT, expo=expo); tailor70(S, lt, mode); return S
def tld(S, dof=None): return done(S, tailor_ground(), dof)
def OFC(c, lt):
    S = V4.scene_int(c, lt); S.look = dict(V4.LOOK_INT, expo=.95)
    g = C.office.__globals__; old = g['bottle']; g['bottle'] = lambda *a, **k: None
    try: C.office(S, lt)
    finally: g['bottle'] = old
    snc(S, lambda: stbox(S, (0, 6.6, -4.1), (1.95, .4, .02), '#ffffff', stimg('ep22_lsco', lambda: SX._sign_img('LEVI STRAUSS & CO.', (1000, 200), (40, 16, 22), (240, 200, 120), fs=84, border=(240, 200, 120))), em=.3))
    for j in range(3): bolt(S, (1.1, 1.45 + j * .3, -2.3), (JEAN, '#c8b088', JEAN2)[j], .8)
    return S
def ofcd(S, dof=None): return done(S, C.office_ground(), dof)
def KN22(c, lt):
    S = V4.scene_int(c, lt); S.look = dict(V4.LOOK_INT, expo=.95); MS.kids_now(S, lt); return S
def kn22d(S, dof=None): return done(S, MS.kids_ground(), dof)

# ---------------- hook (frame 0 / loop)
J0 = (-.3, 0, .55)
def JHOLD(lt):
    P = pz(handR='grab', armL=(1.6, .45, 1.3), handL='point', head=(-.12, -.15, .05), shrug=.5, lean=(-.04, 0.))
    return I.reach('jacob', J0, .15, P, 'r', (J0[0] + .6, 2.5 + .03 * math.sin(lt * 3), J0[2] + .5))
def hook_shot(lt, k, hook=True, c=None, tl=None):
    """FRAME 0 / LOOP: bright 1870 tailor shop (fabric bolts, blankets with copper rivets); Jacob big in the foreground,
    shocked-excited, holding up a pair of blue jeans with shining copper rivets and pointing at them"""
    c = c or cam(k, ((-.05, 2.62, 3.8), (-.1, 2.35, -2.4), 46), ((-.15, 2.58, 3.45), (-.12, 2.37, -2.4), 45), pb=1.0)
    S = TL(c, lt, expo=.95)
    h = guy(S, 'jacob', J0, .15, P=JHOLD(lt), expr='shock', mouth=.6, eyes='wide', blink=0.0)
    hjeans(S, h, 'r', .85)
    img = tld(S, dof=(2.6, .05))
    if hook: img = hooktext(img, [("LEVI DIDN'T", WHT), ('INVENT JEANS?!', YEL)], lt if tl is None else tl, y=.11, settle=False)
    return img

# ================================================================== s01 The guy who invented your jeans... isn't the guy whose name is on them.
@shot('s01')
def s01(u, lt, Tn):
    return hook_shot(lt, cl(lt / max(Tn, .1)))

# ================================================================== s02 You probably own a pair right now. The world makes almost a billion pairs a year.
K0 = (0, 0, -.4)
@shot('s02')
def s02(u, lt, Tn):
    t1 = Wd('s02', 'world', 1.8) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = ccu(K0, k, .3, y=2.2, ty=-.35, d0=2.9, d1=2.5); S = KN22(c, lt)
        P = pz(armR=(.9, .3, 1.6), handR='point', armL=(.4, .3, .7), head=(.12, 0, 0), torso=(.1, 0))
        guy(S, 'kidnow', K0, 0.0, P=ST(P, st), expr='excited', talk=False)
        img = kn22d(S, dof=(2.4, .05))
        return holo(img, S, (K0[0], 3.6, K0[2]), pan_big('', 'YOU OWN ONE', None, YEL, YEL, '', None, 96), (420, 120), k=st / .1, col=YEL, top=10)
    c = two(k, 7.2, 0, 2.5, 44, -.5, 0); S = KN22(c, lt)
    for nm, pp, yy, P in I.group_jump(['kidnow', 'kidnow2'], (0, 0, -.5), st, .1, gap=1.3):
        guy(S, nm, pp, yy, P=P, expr='laugh')
    I.confetti(S, (0, 0, -.5), st, .1)
    img = kn22d(S)
    return holo(img, S, (0, 4.4, -.5), pan_big('', '1 BILLION / YEAR', None, CYAN, CYAN, '', None, 88), (500, 130), k=st / .08, col=CYAN, top=10)

# ================================================================== s03 It starts in Reno, Nevada, in a tiny tailor shop. The tailor? Jacob Davis.
JT = (-1.5, 0, -3.15)        # Jacob behind the cutting table, facing camera
def JCUT(lt, nm='jacob', pos=JT):
    P = pz(handR='grab', handL='open', head=(.3, 0, 0), torso=(.2, 0))
    P = I.reach(nm, pos, 0.0, P, 'r', (pos[0] + .3, 1.42 + .05 * abs(math.sin(lt * 5)), -2.4))
    return I.reach(nm, pos, 0.0, P, 'l', (pos[0] - .35, 1.4, -2.35))
@shot('s03')
def s03(u, lt, Tn):
    t1 = Wd('s03', 'tailor', 2.6, 1) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((.2, 3.6, 6.6), (-.4, 2.4, -2.4), 50), ((.0, 3.3, 5.6), (-.6, 2.3, -2.4), 48), pb=1.0); S = TL(c, lt)
        h = guy(S, 'jacob', JT, 0.0, P=JCUT(lt), expr='happy'); shears(S, h, 'r')
        jeans_flat(S, (-1.5, 1.34, -2.45), .55, 0)
        img = tld(S)
        return datehit(img, 'RENO, NEVADA', st - .02, .3, YEL, 1.3)
    c = ccu(J0, k, -.3, y=2.7, ty=.05); S = TL(c, lt)
    guy(S, 'jacob', J0, .1, P=ST(pz(armR=(2.3, .5, .9), handR='open', armL=(.5, .3, .8), head=(-.1, .1, 0)), st), expr='happy', talk=True)
    img = tld(S, dof=(2.6, .05))
    return holo(img, S, (J0[0], 4.1, J0[2]), pan_big('', 'JACOB DAVIS', None, YEL, WHT, '', None, 96), (440, 120), k=st / .1, col=YEL, top=10)

# ================================================================== s04 One day a woman walks in. Make pants for my husband. And make them strong.
W0 = (1.0, 0, -.2); J1 = (-1.1, 0, -.5)
@shot('s04')
def s04(u, lt, Tn):
    t1 = Wd('s04', 'make', 1.6) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((.0, 3.3, 6.2), (0, 2.4, -1.4), 48), ((-.1, 3.1, 5.4), (0, 2.4, -1.4), 46), pb=1.0); S = TL(c, lt)
        p, y, P = I.walk(lt, .0, max(.6, t1 - .2), (3.4, 0, -1.2), W0, -.9)
        guy(S, 'mrs', p, y, P=P, expr='angry')
        guy(S, 'jacob', J1, .6, P=pz(armR=(.5, .3, .8), armL=(.5, .3, .8), head=(.1, .3, 0)), expr='happy')
        return tld(S)
    c = ccu(W0, k, -.3, y=2.6, ty=.0); S = TL(c, lt)
    P = pz(armR=(1.5, .4, 1.4), handR='fist', armL=(.5, .3, .8), head=(-.1, -.1, 0))
    guy(S, 'mrs', W0, -.3, P=ST(P, st), expr='angry', talk=True)
    img = tld(S, dof=(2.6, .05))
    t2 = Wd('s04', 'strong', 2.6) - .1 - t1
    word = 'MAKE THEM STRONG' if st > t2 else 'FOR MY HUSBAND'
    return holo(img, S, (W0[0], 4.0, W0[2]), pan_big('', word, None, RED, WHT, '', None, 86), (480, 120), k=st / .1, col=RED, top=10)

# ================================================================== s05 He's a woodcutter. And his pockets keep ripping. Again. And again.
WC = (-.2, 0, -.3)
def lining(S, h, side='r'):
    a = np.asarray(hand(h, side, (0, -.04, .06)))
    sbox(S, (a[0], a[1] - .1, a[2] + .02), (.07, .1, .01), '#f4f0e4', .1)
@shot('s05')
def s05(u, lt, Tn):
    t1 = Wd('s05', 'and', 1.4, 0) - .1; t2 = Wd('s05', 'again', 2.6, 0) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = ccu(WC, k, .3, y=3.05, ty=.3); S = TL(c, lt)
        P = pz(handL='grab', armR=(.5, .3, .8), head=(-.1, 0, 0))
        P = I.reach('woody', WC, .1, P, 'l', (WC[0] - .6, 2.25, WC[2] + .4))
        h = guy(S, 'woody', WC, .1, P=ST(P, st), expr='happy')
        g = np.asarray(hand(h, 'l', (0, 0, .04))); top = (g[0] - .2, g[1] + .75, g[2] - .25)
        S.rs.cap(V(g[0] + .03, g[1] - .25, g[2] + .08), V(*top), .03, M('#a8743a', .3))
        sbox(S, (top[0] - .1, top[1] - .05, top[2]), (.13, .09, .025), '#7a7a84', .8)
        img = tld(S, dof=(2.6, .05))
        return holo(img, S, (WC[0], 4.4, WC[2]), pan_big('', 'WOODCUTTER', None, YEL, WHT, '', None, 92), (440, 120), k=st / .1, col=YEL, top=10)
    c = ccu(WC, k, -.3 if i == 1 else .2, y=2.75, ty=.05, d0=3.1, d1=2.8); S = TL(c, lt)
    P = pz(handR='grab', handL='grab', head=(.3, 0, 0), shrug=.6)
    P = I.reach('woody', WC, .1, P, 'r', (WC[0] + .42, 1.55, WC[2] + .35)); P = I.reach('woody', WC, .1, P, 'l', (WC[0] - .42, 1.55, WC[2] + .35))
    h = guy(S, 'woody', WC, .1, P=ST(P, st), expr='sad' if i == 1 else 'angry', mouth=.4)
    lining(S, h, 'r'); lining(S, h, 'l')
    img = tld(S, dof=(2.6, .05))
    n = 1 if i == 1 else 2
    return holo(img, S, (WC[0], 4.2, WC[2]), pan_big('', 'RIIIP!' if n == 1 else 'AGAIN!', None, RED, RED, '', None, 110), (400, 130), k=st / .08, col=RED, top=10)

# ================================================================== s06 Jacob looks around his shop... at the copper rivets he puts on horse blankets.
@shot('s06')
def s06(u, lt, Tn):
    t1 = Wd('s06', 'copper', 1.6) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = ccu(J0, k, .3, y=2.7, ty=.05); S = TL(c, lt)
        P = pz(armR=(.5, .3, .8), armL=(.5, .3, .8), head=(-.15, -.6 + .9 * cl(st / max(sd, .1)), .05))
        guy(S, 'jacob', J0, .1, P=ST(P, st), expr='think')
        return tld(S, dof=(2.6, .05))
    # waouh: the camera whips across the shop onto the horse blankets and their copper rivets
    e = ease(cl(st / .9))
    c = cam(e, ((1.0, 3.0, 2.4), (-3.0, 2.6, -1.4), 50), ((-4.1, 2.4, 2.9), (-4.4, 1.95, -2.0), 44), pb=1.0); S = TL(c, lt, expo=.95)
    img = tld(S, dof=(2.3, .05))
    return holo(img, S, (-4.4, 3.2, -2.0), pan_big('', 'COPPER RIVETS', None, YEL, WHT, '', None, 90), (460, 120), k=st / .1, col=YEL, top=10)

# ================================================================== s07 Bang. Bang. Rivets on every pocket corner.
JB = (-1.5, 0, -3.15)
def JHAM(lt, bangs):
    hit = min(1.0, 3.0 * min(abs(lt - b) for b in bangs))
    P = pz(handR='grab', handL='open', head=(.45, 0, 0), torso=(.25, 0))
    P = I.reach('jacob', JB, 0.0, P, 'r', (JB[0] + .32, 1.50 + .45 * hit, -2.58))
    return I.reach('jacob', JB, 0.0, P, 'l', (JB[0] - .3, 1.38, -2.3))
@shot('s07')
def s07(u, lt, Tn):
    t1 = Wd('s07', 'rivets', 1.2) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    b1 = Wd('s07', 'bang', .0, 0); b2 = Wd('s07', 'bang', .6, 1)
    if i == 0:
        c = cam(k, ((-1.0, 3.1, 2.6), (-1.5, 2.1, -2.6), 44), ((-1.1, 3.0, 2.2), (-1.5, 2.1, -2.6), 42), pb=1.0)
        sh = .08 * max(0.0, 1 - abs(lt - b1) * 8) + .08 * max(0.0, 1 - abs(lt - b2) * 8)
        S = TL(c, lt, shake=sh, expo=.85)
        h = guy(S, 'jacob', JB, 0.0, P=JHAM(lt, (b1, b2)), expr='angry', mouth=.3)
        hammer(S, h, 'r')
        jeans_flat(S, (-1.4, 1.34, -2.6), .75, 2 if lt > b2 else (1 if lt > b1 else 0))
        img = tld(S, dof=(2.0, .05))
        for b in (b1, b2): img = I.high_five_flash(img, lt, b)
        return img
    # macro: the rivets pop onto the pocket corners
    c = cam(k, ((-1.4, 2.7, -1.2), (-1.4, 1.36, -2.55), 42), ((-1.4, 2.5, -1.4), (-1.4, 1.36, -2.55), 40), pb=1.0); S = TL(c, lt, expo=.8)
    jeans_flat(S, (-1.4, 1.34, -2.7), .8, 2 + int(cl(st / max(sd * .6, .1)) * 2.01))
    img = tld(S, dof=(1.1, .05))
    return holo(img, S, (-1.4, 1.75, -2.7), pan_big('', 'RIVETS!', None, YEL, YEL, '', None, 110), (360, 130), k=st / .08, col=YEL, top=10)

# ================================================================== s08 The pants hold. Price: three dollars. Seriously.
@shot('s08')
def s08(u, lt, Tn):
    t1 = Wd('s08', 'price', 1.0) - .1; t2 = Wd('s08', 'seriously', 2.2) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:   # tug test: woodcutter + Jacob pull the jeans between them
        c = two(k, 6.2, 0, 2.6, 42, -.4, 0); S = TL(c, lt)
        pull = .04 * math.sin(lt * 9)
        A_ = (-.75, 0, -.4); B_ = (.75, 0, -.4)
        Pa = I.reach('jacob', A_, PI / 2 - .35, pz(handR='grab', head=(-.05, 0, 0), lean=(-.08, 0.)), 'r', (-.2 + pull, 1.9, -.15))
        Pb = I.reach('woody', B_, -PI / 2 + .35, pz(handR='grab', head=(-.05, 0, 0), lean=(-.08, 0.)), 'r', (.2 + pull, 1.9, -.15))
        guy(S, 'jacob', A_, PI / 2 - .35, P=Pa, expr='excited'); guy(S, 'woody', B_, -PI / 2 + .35, P=Pb, expr='laugh')
        jeans_hang(S, (pull, 2.0, -.15), .8)
        img = tld(S)
        return holo(img, S, (0, 4.4, -.4), pan_big('', 'THEY HOLD!', None, GRN, GRN, '', None, 100), (400, 130), k=st / .08, col=GRN, top=10)
    c = ccu(J0, k, .3 if i == 1 else -.3, y=2.7, ty=.05); S = TL(c, lt)
    h = guy(S, 'jacob', J0, .15, P=ST(JHOLD(lt), st), expr='laugh' if i == 2 else 'happy', talk=True)
    hjeans(S, h, 'r', .85)
    img = tld(S, dof=(2.6, .05))
    if i == 2: return hooktext(img, [('SERIOUSLY.', YEL)], st, y=.11, settle=True)
    return holo(img, S, (J0[0], 4.1, J0[2]), pan_big('', '$3', None, YEL, YEL, '', None, 140), (300, 150), k=st / .08, col=YEL, top=10)

# ================================================================== s09 Soon every worker wants a pair. Jacob can't sew fast enough.
@shot('s09')
def s09(u, lt, Tn):
    t1 = Wd('s09', 'jacob', 1.6) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((.6, 4.4, 6.4), (-.2, 2.5, -2.0), 54), ((.5, 4.2, 5.6), (-.2, 2.5, -2.0), 52), pb=1.0); S = TL(c, lt)
        h = guy(S, 'jacob', JT, 0.0, P=JCUT(lt), expr='shock', eyes='wide'); shears(S, h, 'r')
        jeans_flat(S, (-1.5, 1.34, -2.45), .55, 4)
        for j, (nm, x, z) in enumerate((('wk1', .2, -.9), ('woody', 1.1, -.5), ('wk2', 2.0, -.1))):
            P = pz(armR=(2.7, .4, .4 + .2 * math.sin(lt * 6 + j)), handR='open', armL=(.5, .3, .8), head=(-.2, 0, 0))
            guy(S, nm, (x, 0, z), PI - .6, P=ST(P, st), expr='excited', talk=True)
        img = tld(S)
        return holo(img, S, (0, 5.0, -1.0), pan_big('', 'EVERY WORKER', None, YEL, WHT, '', None, 92), (460, 120), k=st / .1, col=YEL, top=10)
    c = ccu(JT, k, .3, y=2.62, ty=-.2, d0=2.9, d1=2.5); S = TL(c, lt, expo=.82)
    h = guy(S, 'jacob', JT, 0.0, P=JCUT(lt * 2.2), expr='shock', eyes='wide'); shears(S, h, 'r')
    jeans_flat(S, (-1.5, 1.34, -2.45), .55, 4)
    img = tld(S, dof=(2.5, .05))
    img = sweat(img, S, head_pt('jacob', JT), st, 1, 2)
    return holo(img, S, (JT[0], 4.2, JT[2]), pan_big('', 'TOO MANY ORDERS', None, RED, WHT, '', None, 80), (480, 120), k=st / .1, col=RED, top=10)

# ================================================================== s10 But anyone could copy him. He needs a patent... and he can't afford it.
@shot('s10')
def s10(u, lt, Tn):
    t1 = Wd('s10', 'he', 1.4, 0) - .1; t2 = Wd('s10', 'and', 2.4, 0) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = ccu(J0, k, .3, y=2.7, ty=.05); S = TL(c, lt)
        h = guy(S, 'jacob', J0, .15, P=ST(JHOLD(lt), st), expr='think', talk=True)
        hjeans(S, h, 'r', .85)
        img = tld(S, dof=(2.6, .05))
        return holo(img, S, (J0[0], 4.1, J0[2]), pan_big('', 'COPYCATS?', None, RED, WHT, '', None, 100), (420, 120), k=st / .1, col=RED, top=10)
    if i == 1:
        c = ccu(J0, k, -.3, y=2.7, ty=.05); S = TL(c, lt)
        h = guy(S, 'jacob', J0, .1, P=ST(pz(armR=(1.6, .4, 1.4), handR='point', armL=(1.2, .5, 1.5), handL='grab', head=(-.1, 0, 0)), st), expr='excited', talk=True); sheet(S, h, 'patent', 'l', .9)
        img = tld(S, dof=(2.6, .05))
        return holo(img, S, (J0[0], 4.1, J0[2]), pan_big('', 'PATENT', None, CYAN, CYAN, '', None, 110), (360, 130), k=st / .1, col=CYAN, top=10)
    c = ccu(J0, k, .2, y=2.55, ty=-.15, d0=3.0, d1=2.7); S = TL(c, lt)
    P = pz(handR='grab', handL='grab', head=(.35, 0, 0), shrug=.8)
    P = I.reach('jacob', J0, .1, P, 'r', (J0[0] + .4, 1.5, J0[2] + .35)); P = I.reach('jacob', J0, .1, P, 'l', (J0[0] - .4, 1.5, J0[2] + .35))
    h = guy(S, 'jacob', J0, .1, P=ST(P, st), expr='sad', mouth=.3)
    lining(S, h, 'r'); lining(S, h, 'l')
    img = tld(S, dof=(2.6, .05))
    img = sweat(img, S, head_pt('jacob', J0), st, 1, 2)
    return holo(img, S, (J0[0], 4.1, J0[2]), pan_big('', 'NO MONEY', None, RED, RED, '', None, 110), (400, 130), k=st / .08, col=RED, top=10)

# ================================================================== s11 So he writes to the man who sells him his fabric: a merchant named Levi Strauss.
LV = (0, 0, -3.16)
@shot('s11')
def s11(u, lt, Tn):
    t1 = Wd('s11', 'a', 2.4, 1) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((-.7, 2.8, 1.9), (-1.5, 2.15, -2.6), 44), ((-.8, 2.7, 1.5), (-1.5, 2.15, -2.6), 42), pb=1.0); S = TL(c, lt, expo=.82)
        tip = (-1.42 + .07 * math.sin(lt * 7), 1.36, -2.25)
        P = pz(handR='grab', handL='open', head=(.45, 0, 0), torso=(.25, 0))
        P = I.reach('jacob', JT, 0.0, P, 'r', (tip[0] + .02, 1.5, tip[2] - .08)); P = I.reach('jacob', JT, 0.0, P, 'l', (-1.8, 1.38, -2.3))
        h = guy(S, 'jacob', JT, 0.0, P=P, expr='happy')
        stbox(S, (-1.45, 1.35, -2.25), (.17, .23, .004), '#ffffff', tex22('letter'), R=Rx(-PI / 2), em=.1)
        pen(S, h, 'r', tip)
        img = tld(S, dof=(2.0, .05))
        return holo(img, S, (-1.5, 4.1, -2.4), pan_big('', 'DEAR MR. STRAUSS', None, YEL, WHT, '', None, 80), (480, 120), k=st / .1, col=YEL, top=10)
    c = ccu(LV, k, -.3, y=2.7, ty=.05); S = OFC(c, lt)
    P = I.reach('levi', LV, 0.0, pz(handR='grab', armL=(.5, .3, .8), head=(-.1, .1, 0)), 'r', (LV[0] + .35, 2.0, LV[2] + .45))
    h = guy(S, 'levi', LV, 0.0, P=ST(P, st), expr='think', talk=False)
    sheet(S, h, 'letter', 'r', 1.0)
    img = ofcd(S, dof=(2.6, .05))
    return holo(img, S, (LV[0], 4.2, LV[2]), pan_big('', 'LEVI STRAUSS', None, YEL, YEL, '', None, 100), (440, 120), k=st / .1, col=YEL, top=10)

# ================================================================== s12 The deal: Levi pays, they share the patent. May twentieth, 1873.
@shot('s12')
def s12(u, lt, Tn):
    t1 = Wd('s12', 'may', 1.8) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = two(k, 6.0, 0, 2.6, 42, -.6, 0); S = OFC(c, lt)
        for nm, pp, yy, P in I.handshake('jacob', 'levi', (0, 0, -.6), st):
            guy(S, nm, pp, yy, P=P, expr='laugh')
        img = ofcd(S)
        return holo(img, S, (0, 4.4, -.6), pan_big('', 'DEAL!', None, GRN, GRN, '', None, 120), (320, 130), k=st / .08, col=GRN, top=10)
    c = ccu(LV, k, .3, y=2.7, ty=.05, d0=3.0, d1=2.7); S = OFC(c, lt)
    P = I.reach('levi', LV, 0.0, pz(handR='grab', armL=(1.2, .5, 1.5), handL='point', head=(-.1, -.1, 0)), 'r', (LV[0] + .38, 2.05, LV[2] + .45))
    h = guy(S, 'levi', LV, 0.0, P=ST(P, st), expr='happy')
    sheet(S, h, 'patent', 'r', 1.15)
    img = ofcd(S, dof=(2.6, .05))
    return datehit(img, 'MAY 20, 1873', st - .02, .3, YEL, 1.6)

# ================================================================== s13 Jacob moves to San Francisco and runs the factory, for the rest of his life.
@shot('s13')
def s13(u, lt, Tn):
    t1 = Wd('s13', 'for', 2.2) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((.4, 3.6, 6.8), (0, 2.6, -2.0), 52), ((.2, 3.4, 5.8), (0, 2.6, -2.0), 50), pb=1.0); S = TL(c, lt, 'sf')
        h = guy(S, 'wk1', (-1.5, 0, -3.15), 0.0, P=JCUT(lt, 'wk1', (-1.5, 0, -3.15)), expr='happy'); shears(S, h, 'r')
        jeans_flat(S, (-1.5, 1.34, -2.45), .55, 4)
        guy(S, 'jacob', (.4, 0, -.4), -.2, P=ST(pz(armR=(1.6, .6, 1.0), handR='point', armL=(.5, .3, .8), head=(-.1, .4, 0)), st), expr='excited', talk=True)
        img = tld(S)
        return datehit(img, 'SAN FRANCISCO', st - .02, .3, YEL, 1.3)
    c = ccu((.4, 0, -.4), k, -.3, y=2.7, ty=.05); S = TL(c, lt, 'sf')
    h = guy(S, 'jacob', (.4, 0, -.4), .1, P=ST(I.reach('jacob', (.4, 0, -.4), .1, pz(handR='grab', armL=(1.2, .5, 1.5), handL='open', head=(-.1, 0, 0)), 'r', (.82, 2.4, .1)), st), expr='happy', talk=True)
    hjeans(S, h, 'r', .85)
    img = tld(S, dof=(2.6, .05))
    return holo(img, S, (.4, 4.2, -.4), pan_big('', 'FOR LIFE', None, YEL, YEL, '', None, 110), (360, 130), k=st / .1, col=YEL, top=10)

# ================================================================== s14 But the name on the label? Levi's.
@shot('s14')
def s14(u, lt, Tn):
    t1 = min(Wd('s14', "levi's", 1.2) - .1, Tn - .9)
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:   # waouh: fly onto the giant patch of the jeans on the wall
        e = ease(cl(st / max(sd, .1)))
        c = cam(e, ((.5, 3.6, 3.0), (-3.0, 2.6, -1.9), 48), ((-3.59, 3.38, -0.72), (-3.59, 3.38, -1.85), 36), pb=1.0); S = TL(c, lt, 'sf')
        return tld(S, dof=(1.0, .05))
    c = ccu(J0, k, .3, y=2.7, ty=.05); S = TL(c, lt, 'sf')
    guy(S, 'jacob', J0, .1, P=ST(pz(armR=(.9, .3, 1.5), handR='open', armL=(.9, .3, 1.5), handL='open', head=(.1, 0, 0), shrug=.9), st), expr='shock', eyes='wide', mouth=.5)
    img = tld(S, dof=(2.6, .05))
    return holo(img, S, (J0[0], 4.2, J0[2]), pan_big('', "LEVI'S", None, RED, RED, '', None, 120), (340, 130), k=st / .08, col=RED, top=10)

# ================================================================== s15 Today you wear his idea... and almost nobody knows his name.
@shot('s15')
def s15(u, lt, Tn):
    t1 = Wd('s15', 'and', 1.4) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = two(k, 7.2, 0, 2.5, 44, -.5, 0); S = KN22(c, lt)
        A_ = (-.42, 0, -.5); B_ = (.42, 0, -.5); sw = .05 * math.sin(st * 3.2)
        Pa = I.reach('kidnow', A_, .15, pz(handR='open', armL=(2.6, .45, .4), handL='open', head=(-.1, 0, -sw), torso=(0, sw)), 'r', (B_[0] - .2, 1.86, B_[2] - .05))
        Pb = pz(armL=(.5, .3, .8), armR=(2.6, .45, .4), handR='open', head=(-.1, 0, -sw), torso=(0, sw))
        Pa['_ia'] = Pb['_ia'] = 1.0
        guy(S, 'kidnow', A_, .15, P=Pa, expr='laugh'); guy(S, 'kidnow2', B_, -.15, P=Pb, expr='laugh')
        img = kn22d(S)
        return holo(img, S, (0, 4.2, -.5), pan_big('', 'HIS IDEA', None, YEL, YEL, '', None, 110), (360, 130), k=st / .1, col=YEL, top=10)
    c = ccu(J0, k, -.3, y=2.7, ty=.05); S = TL(c, lt)
    h = guy(S, 'jacob', J0, .15, P=ST(JHOLD(lt), st), expr='happy')
    hjeans(S, h, 'r', .85)
    img = tld(S, dof=(2.6, .05))
    return holo(img, S, (J0[0], 4.2, J0[2]), pan_big('', 'JACOB DAVIS', None, YEL, WHT, '', None, 96), (440, 120), k=st / .1, col=YEL, top=10)

# ================================================================== s16 Because the guy who invented your jeans... -> LOOP to frame 0
@shot('s16')
def s16(u, lt, Tn):
    kk = cl(lt / Tn)
    c = cam(kk, ((.1, 2.7, 4.3), (-.05, 2.33, -2.4), 47), ((-.05, 2.62, 3.8), (-.1, 2.35, -2.4), 46), pb=1.0)
    return hook_shot(lt - Tn, 0.0, hook=(Tn - lt < .55), c=c, tl=0.0)
