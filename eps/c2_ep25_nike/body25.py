# ================================================================== ep25 Nike: the $35 logo (v5): cast, props, sets, shots
from sets_v3 import _cyl
NAVY = '#24345a'; MUST = '#e0a030'; GOLD = '#f4c430'
PM.CAST.update({
 'phil':  dict(skin='#f0c8a4', hair='#6a4a2a', top='#2e3e66', pants='#2a2a34', shoes='#1e1612', glasses=False, hairstyle='slick', beard=None, detail='crew', tie='#c8282a',
               tuck=True, h=1.0, w=1.0, jaw=1.02, seed=2501),
 'bow':   dict(skin='#e8b898', hair='#c8c8c8', top='#c8282a', pants='#2a2a34', shoes='#f2f0ea', glasses=False, hairstyle='slick', hat='fedora', beard=None, detail='crew',
               h=1.04, w=1.06, jaw=1.08, seed=2502),
 'caro':  dict(skin='#f4cfae', hair='#8a5a2a', top=MUST, pants='#3a4a7a', shoes='#1e1612', glasses=False, hairstyle='long', beard=None, detail='crew',
               h=.92, w=.92, jaw=.9, seed=2503),
 'jeff':  dict(skin='#ecc0a0', hair='#3a2a1e', top='#3a7a4a', pants='#2a2a34', shoes='#1e1612', glasses=False, hairstyle='wavy', beard='full', bcol='#3a2a1e', detail='crew',
               h=1.0, w=1.02, jaw=1.0, seed=2504),
 'ath':   dict(skin='#7a4a2a', hair='#1a1410', top='#d8d6d0', pants='#1e2a5a', shoes='#f2f0ea', glasses=False, hairstyle='spiky', beard=None, detail='crew',
               h=1.04, w=.96, jaw=1.0, seed=2505),
})
PH.update(phil=.3, bow=1.1, caro=1.7, jeff=.6, ath=.9)

# ---------------- textures
def _tex25(kind):
    if kind == 'sign':
        return SX._sign_img('BLUE RIBBON SPORTS · OREGON', (1280, 240), (24, 40, 90), (250, 250, 250), fs=74, border=(250, 250, 250))
    if kind == 'invoice':
        W_, H_ = 340, 460; im = Image.new('RGB', (W_, H_), (252, 250, 244)); d = ImageDraw.Draw(im)
        d.text((W_ / 2, 60), 'INVOICE', font=fnt(54, 'black'), fill=(40, 40, 60), anchor='mm')
        for j in range(3): d.line((40, 120 + j * 30, 300, 120 + j * 30), fill=(170, 170, 180), width=4)
        d.text((W_ / 2, 300), '$35', font=fnt(150, 'black'), fill=(200, 30, 30), anchor='mm')
        d.text((W_ / 2, 410), 'C. DAVIDSON', font=fnt(36, 'black'), fill=(40, 40, 60), anchor='mm')
        return im
    if kind == 'chart':
        W_, H_ = 600, 340; im = Image.new('RGB', (W_, H_), (240, 236, 224)); d = ImageDraw.Draw(im)
        d.text((W_ / 2, 40), 'SHOES SOLD', font=fnt(48, 'black'), fill=(30, 40, 80), anchor='mm')
        for j, hgt in enumerate((50, 80, 120, 170, 230)): d.rectangle((70 + j * 100, 320 - hgt, 130 + j * 100, 320), fill=(40, 90, 200))
        return im
    if kind == 'shares': return SX._sign_img('500 SHARES', (600, 390), (240, 230, 200), (30, 90, 50), fs=110, border=(30, 90, 50))
    if kind == 'nike':
        return SX._sign_img('NIKE?', (700, 220), (250, 250, 250), (20, 20, 24), fs=150, border=(20, 20, 24))
    return Image.new('RGB', (8, 8), (255, 255, 255))
def tex25(kind): return stimg('ep25_' + kind, lambda: _tex25(kind))

# ---------------- props
def invoice(S, h, side='r', s=1.0):
    a = np.asarray(hand(h, side, (0, .1, .07)))
    stbox(S, (a[0], a[1] + .3 * s, a[2] + .03), (.17 * s, .23 * s, .005), '#ffffff', tex25('invoice'), em=.15)
def shoebox(S, p, col='#e8662a', s=1.0, yaw=0.0):
    sbox(S, (p[0], p[1] + .11 * s, p[2]), (.3 * s, .11 * s, .17 * s), col, .3, R=Ry(yaw))
    sbox(S, (p[0], p[1] + .225 * s, p[2]), (.31 * s, .02 * s, .18 * s), '#f4f0e8', .3, R=Ry(yaw))
def waffle_iron(S, p, open_=1.0, glued=0.0):
    O = V(*p)
    S.rs.box(O + V(0, .06, 0), V(.26, .06, .22), M('#3a3a40', .7))
    S.rs.box(O + V(0, .125, 0), V(.22, .01, .19), M('#8a8a92', .6))
    for j in range(5):
        S.rs.box(O + V(-.18 + j * .09, .13, 0), V(.012, .006, .18), M('#5a5a62', .6))
        S.rs.box(O + V(0, .13, -.16 + j * .08), V(.21, .006, .012), M('#5a5a62', .6))
    ang = 1.15 * open_
    R = Rx(-ang); hinge = O + V(0, .13, -.22)
    S.rs.box(hinge + R @ V(0, .05, .22), V(.26, .05, .22), M('#3a3a40', .7), R)
    S.rs.cap(O + V(.0, .1, .26), O + V(0, .1, .4), .025, M('#1a1a1e', .4))
    if glued > 0:
        for j in range(6):
            x = -.22 + j * .088
            S.rs.ell(O + V(x, .13, .225), V(.05, .035 * glued + .01, .03), M('#f4f2ea', .3))
            S.rs.ell(O + V(x + .03, .06 - .03 * glued, .23), V(.025, .05 * glued + .01, .02), M('#f4f2ea', .3))
def jug(S, h, side='r', pour=0.0, tgt=None):
    a = np.asarray(hand(h, side, (0, .02, .07)))
    S.rs.cvx(V(a[0], a[1] - .1, a[2]), _cyl(.07, .2, 10, .06), M('#c8ccd4', .8))
    if pour > 0 and tgt is not None:
        S.rs.cap(V(a[0] + .05, a[1] + .08, a[2] + .02), V(*tgt), .018, M('#f4f2ea', .3))
def ring(S, h, side='r'):
    a = np.asarray(hand(h, side, (0, .05, .1)))
    for j in range(10):
        q = j * 2 * PI / 10
        S.rs.ell(V(a[0] + .075 * math.cos(q), a[1] + .075 * math.sin(q) + .06, a[2] + .02), V(.025, .025, .02), M(GOLD, .95, .12))
    S.rs.ell(V(a[0], a[1] + .16, a[2] + .02), V(.04, .04, .04), M('#eaf6ff', .95, .5))
def pencil(S, h, side='r', tip=None):
    a = np.asarray(hand(h, side, (0, .02, .04))); b = np.asarray(tip) if tip is not None else np.asarray(hand(h, side, (0, -.12, .12)))
    S.rs.cap(V(*a), V(*b), .02, M('#f0c030', .4))

# ---------------- sets
def _deskshoe(S, p, s=1.0, col=None, lid=None, open_=False, fill=None): shoebox(S, (p[0], p[1], p[2]), '#e8662a', .9)
def _nod(S, p, col=None, s=1.0, squish=0.0): pass
def _scr25(kind):
    if kind == 'kutol': return tex25('sign')
    if kind in ('chart', 'nike', 'invoice'): return tex25(kind)
    return tex(kind)
def OFC(c, lt, kind='chart', expo=1.0, shake=0.0):
    S = V4.scene_int(c, lt, shake=shake); S.look = dict(V4.LOOK_INT, expo=expo)
    g = office50.__globals__; old = (g['tex'], g['can'], g['dough']); g['tex'] = _scr25; g['can'] = _deskshoe; g['dough'] = _nod
    try: office50(S, lt, kind)
    finally: g['tex'], g['can'], g['dough'] = old
    # shoe shelf left + extra lamp
    snc(S, lambda: [shoe(S, (-6.6 + j * .55, 2.0 + r * 1.0, -4.0), 1.5, (WHS, '#2a5ab8', '#e8662a', '#1e1e22')[(j + r) % 4]) for r in range(3) for j in range(4)])
    _al(S, (-3.5, 5.0, 1.0), '#fff0d8', .8, 8)
    return S
def ofcd(S, dof=None): return done(S, office_ground(), dof)
WI = [1.0, 0.0]
def _waffle_on_stove(S, p, s=1.0, t=0.0): waffle_iron(S, (p[0], p[1], p[2] + .05), WI[0], WI[1])
def _nobottle(*a, **k): pass
def KIT25(c, lt, open_=1.0, glued=0.0):
    S = V4.scene_int(c, lt); S.look = dict(V4.LOOK_INT, expo=1.0); WI[0] = open_; WI[1] = glued
    g = F.kitchen43.__globals__; old = (g['soup_pot'], g['fbottle'], g['pendant']); g['soup_pot'] = _waffle_on_stove; g['fbottle'] = _nobottle; g['pendant'] = _nobottle
    _ww = V4.window_wall; V4.window_wall = lambda *A, **K: _ww(*A, **dict(K, glare=False))
    try: F.kitchen43(S, lt)
    finally: g['soup_pot'], g['fbottle'], g['pendant'] = old; V4.window_wall = _ww
    _al(S, (0, 5.0, 1.5), '#fff0d8', .7, 8); _al(S, (0, 5.4, -1.2), '#ffd8a0', .8, 7)
    return S
def ROAD(c, lt):
    S = V4.scene_out(c, lt); CS.road30(S, lt, car=False)
    CS.car30(S, (.4, 0, -1.9), 0.0, '#2a4a7a', 1.0, load=False)
    for j in range(3):
        for r in range(2): shoebox(S, (-.95 + r * .02, .78 + j * .23, -2.15 + r * .42), ('#e8662a', '#f2f0ea', '#2a5ab8')[(j + r) % 3], 1.0)
    _al(S, (0, 6, 3), '#fff2d8', 1.0, 9)
    return S
def roadd(S, dof=None): return done(S, CS.road_ground(), dof)

# ---------------- hook (frame 0 / loop): Carolyn holds up the $35 invoice, Phil shocked behind with a white sneaker
C0 = (-.35, 0, .55); P0 = (.68, 0, -.35)
def CHOLD(lt):
    P = pz(handR='grab', armL=(1.2, .5, 1.5), handL='point', head=(-.12, -.15, .05), shrug=.4, lean=(-.04, 0.))
    return I.reach('caro', C0, .2, P, 'r', (C0[0] + .42, 2.15, C0[2] + .48))
def PHOLD(lt):
    P = pz(handL='grab', armR=(1.6, .6, 1.2), handR='open', head=(-.1, .15, 0), shrug=.6)
    return I.reach('phil', P0, -.35, P, 'l', (P0[0] - .4, 2.05, P0[2] + .45))
def hook_shot(lt, k, hook=True, c=None, tl=None):
    c = c or cam(k, ((-.05, 2.6, 3.8), (.05, 2.4, -2.4), 46), ((-.12, 2.56, 3.45), (.05, 2.42, -2.4), 45), pb=1.0)
    S = OFC(c, lt, 'chart', expo=1.12)
    hc = guy(S, 'caro', C0, .2, P=CHOLD(lt), expr='excited', mouth=.5, blink=0.0); invoice(S, hc, 'r', 1.25)
    hp = guy(S, 'phil', P0, -.35, P=PHOLD(lt), expr='shock', eyes='wide', mouth=.6, blink=0.0); hshoe(S, hp, 'l', 1.2, WHS, flip=True, sole='#e8662a')
    img = ofcd(S, dof=(3.4, .05))
    if hook: img = hooktext(img, [("NIKE'S LOGO", WHT), ('COST $35?!', YEL)], lt if tl is None else tl, y=.11, settle=False)
    return img

# s01 Nike's famous logo... cost thirty-five dollars.
@shot('s01')
def s01(u, lt, Tn):
    return hook_shot(lt, cl(lt / max(Tn, .1)))

# s02 You've probably got it on your feet right now.
K0 = (0, 0, -.6)
@shot('s02')
def s02(u, lt, Tn):
    k = cl(lt / max(Tn, .1))
    c = cam(k, ((.3, 1.4, 5.0), (0, 1.6, -.6), 52), ((.1, 1.7, 5.6), (0, 1.95, -.6), 54), pb=1.0); S = KN24(c, lt)
    P = I.reach('tb', K0, 0.0, pz(handR='point', armL=(.04, .15, .28), head=(.45, 0, 0), lean=(.1, 0.)), 'r', (K0[0] + .2, .8, K0[2] + .45))
    guy(S, 'tb', K0, 0.0, P=ST(P, lt), expr='shock', eyes='wide', mouth=.5)
    img = kn24d(S, dof=(2.6, .05))
    return holo(img, S, (0, 3.9, -.6), pan_big('', 'ON YOUR FEET?', None, YEL, YEL, '', None, 86), (440, 120), k=lt / .1, col=YEL, top=10)

# s03 Oregon. Phil Knight sells running shoes from Japan... out of the trunk of his car.
PT = (-2.1, 0, -.9)
@shot('s03')
def s03(u, lt, Tn):
    t1 = Wd('s03', 'out', 2.0) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((-2.6, 2.7, 4.2), (-1.6, 2.2, -1.4), 46), ((-2.3, 2.6, 3.6), (-1.7, 2.25, -1.4), 44), pb=1.0); S = ROAD(c, lt)
        P = I.reach('phil', PT, .5, pz(handR='grab', armL=(1.2, .5, 1.2), handL='open', head=(-.1, -.1, 0)), 'r', (PT[0] + .45, 2.0, PT[2] + .4))
        h = guy(S, 'phil', PT, .5, P=ST(P, st), expr='excited', talk=True); hshoe(S, h, 'r', 1.3, WHS, sole='#e8662a')
        img = roadd(S, dof=(3.2, .04))
        return datehit(img, 'OREGON', st - .02, .3, YEL, 1.3)
    PT2 = (-2.05, 0, -2.0)
    c = cam(k, ((-.3, 2.5, 2.9), (-1.75, 1.55, -2.0), 52), ((-.45, 2.45, 2.5), (-1.75, 1.55, -2.0), 50), pb=1.0); S = ROAD(c, lt)
    P = I.reach('phil', PT2, 1.22, pz(handR='grab', handL='grab', head=(.15, .1, 0), torso=(.12, 0)), 'r', (-1.57, 1.36, -1.87))
    P = I.reach('phil', PT2, 1.22, P, 'l', (-1.57, 1.36, -2.13))
    guy(S, 'phil', PT2, 1.22, P=P, expr='happy', talk=True)
    shoebox(S, (-1.28, 1.25, -2.0), '#e8662a', 1.0, .0)
    img = roadd(S, dof=(3.4, .04))
    return holo(img, S, (-1.2, 3.6, -2.0), pan_big('', 'FROM HIS TRUNK', None, YEL, WHT, '', None, 80), (480, 120), k=st / .1, col=YEL, top=10)

# s04 His old coach, Bill Bowerman, wants lighter shoes. So he grabs the family waffle iron... and pours in hot plastic.
BW = (-1.4, 0, -1.3)
@shot('s04')
def s04(u, lt, Tn):
    t1 = Wd('s04', 'so', 2.6) - .1; t2 = Wd('s04', 'pours', 4.4) - .15
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = ccu(BW, k, .3, y=2.7, ty=.05); S = KIT25(c, lt)
        P = I.reach('bow', BW, .2, pz(handR='grab', armL=(1.2, .5, 1.2), handL='open', head=(-.1, -.1, 0)), 'r', (BW[0] + .45, 2.1, BW[2] + .45))
        h = guy(S, 'bow', BW, .2, P=ST(P, st), expr='think', talk=True); hshoe(S, h, 'r', 1.3, LEATH)
        img = done(S, F.kitchen_ground(), (2.6, .05))
        return holo(img, S, (BW[0], 4.1, BW[2]), pan_big('', 'COACH BOWERMAN', None, CYAN, WHT, '', None, 74), (480, 120), k=st / .1, col=CYAN, top=10)
    B2 = (-.95, 0, -2.2)
    c = cam(k, ((-1.0, 2.85, 2.5), (-1.35, 2.3, -2.3), 54), ((-1.05, 2.8, 2.1), (-1.35, 2.28, -2.3), 52), pb=1.0); S = KIT25(c, lt, 1.0, 0.0)
    if i == 1:
        P = I.reach('bow', B2, -.6, pz(handR='grab', handL='grab', head=(.08, 0, 0)), 'r', (-1.88, 1.47, -2.12))
        P = I.reach('bow', B2, -.6, P, 'l', (-2.12, 1.47, -2.12))
        guy(S, 'bow', B2, -.6, P=ST(P, st), expr='excited', talk=True)
        img = done(S, F.kitchen_ground(), (2.2, .05))
        return holo(img, S, (-2.0, 3.4, -2.4), pan_big('', 'WAFFLE IRON', None, YEL, YEL, '', None, 86), (440, 120), k=st / .1, col=YEL, top=10, beam_=False)
    P = I.reach('bow', B2, -.6, pz(handR='grab', handL='open', armL=(.6, .4, .8), head=(.08, 0, 0), torso=(.15, 0)), 'r', (-1.65, 1.95, -2.15))
    h = guy(S, 'bow', B2, -.6, P=P, expr='excited')
    jug(S, h, 'r', 1.0, (-1.95, 1.58, -2.35))
    img = done(S, F.kitchen_ground(), (2.2, .05))
    return holo(img, S, (-2.0, 3.4, -2.4), pan_big('', 'HOT PLASTIC', None, RED, WHT, '', None, 86), (440, 120), k=st / .1, col=RED, top=10, beam_=False)

# s05 The waffle iron? Glued shut. Breakfast? Ruined.
@shot('s05')
def s05(u, lt, Tn):
    t1 = Wd('s05', 'breakfast', 1.4) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:   # macro: iron glued shut, white plastic oozing
        c = cam(k, ((-1.3, 2.2, -.9), (-2.0, 1.5, -2.4), 40), ((-1.5, 2.0, -1.3), (-2.0, 1.5, -2.4), 38), pb=1.0); S = KIT25(c, lt, 0.0, 1.0)
        img = done(S, F.kitchen_ground(), (1.3, .06))
        return holo(img, S, (-2.0, 2.3, -2.4), pan_big('', 'GLUED SHUT', None, RED, RED, '', None, 96), (420, 120), k=st / .08, col=RED, top=10)
    c = ccu(BW, k, .3, y=2.7, ty=.05); S = KIT25(c, lt, 0.0, 1.0)
    guy(S, 'bow', BW, .2, P=ST(pz(armR=(.9, .3, 1.5), handR='open', armL=(.9, .3, 1.5), handL='open', head=(.1, 0, 0), shrug=.9), st), expr='shock', eyes='wide', mouth=.5)
    img = done(S, F.kitchen_ground(), (2.6, .05))
    return hooktext(img, [('RUINED.', YEL)], st, y=.11, settle=True)

# s06 1971. They need a logo, fast. Phil has almost no money.
PO = (-.9, 0, -.2)
@shot('s06')
def s06(u, lt, Tn):
    t1 = Wd('s06', 'phil', 2.6) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((.0, 3.4, 6.4), (0, 2.3, -2.0), 48), ((.0, 3.0, 5.4), (0, 2.3, -2.0), 46), pb=1.0); S = OFC(c, lt, 'chart')
        guy(S, 'phil', PO, .3, P=ST(pz(armR=(2.2, .5, .9), handR='point', head=(-.15, .2, 0)), st), expr='excited', talk=True)
        img = ofcd(S)
        img = datehit(img, '1971', st - .02, .3, YEL, 1.2)
        return holo(img, S, (0, 4.8, -1.0), pan_big('', 'NEED A LOGO', None, CYAN, CYAN, '', None, 96), (440, 120), k=(st - 1.0) / .1, col=CYAN, top=10) if st > 1.0 else img
    c = ccu(PO, k, .3, y=2.7, ty=.05); S = OFC(c, lt, 'chart')
    guy(S, 'phil', PO, .2, P=ST(pz(armR=(.5, .5, .3), armL=(.5, .5, .3), handR='open', handL='open', head=(.1, 0, 0), shrug=.9), st), expr='sad', mouth=.3)
    img = ofcd(S, dof=(2.6, .05))
    return holo(img, S, (PO[0], 4.1, PO[2]), pan_big('', 'NO MONEY', None, RED, RED, '', None, 110), (380, 130), k=st / .08, col=RED, top=10)

# s07 So he asks a design student from Portland State: Carolyn Davidson.
@shot('s07')
def s07(u, lt, Tn):
    t1 = Wd('s07', 'carolyn', 2.6) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = two(k, 6.4, 0, 2.6, 42, -.4, 0); S = OFC(c, lt, 'chart')
        for nm, pp, yy, P in I.handshake('phil', 'caro', (0, 0, -.4), st):
            guy(S, nm, pp, yy, P=P, expr='happy')
        img = ofcd(S)
        return holo(img, S, (0, 4.4, -.4), pan_big('', 'PORTLAND STATE', None, CYAN, WHT, '', None, 80), (480, 120), k=st / .1, col=CYAN, top=10)
    CC = (.3, 0, .2)
    c = ccu(CC, k, -.3, y=2.6, ty=.0); S = OFC(c, lt, 'chart')
    P = I.reach('caro', CC, -.15, pz(handL='grab', armR=(2.2, .5, .9), handR='open', head=(-.1, .1, 0)), 'l', (CC[0] - .4, 2.0, CC[2] + .45))
    h = guy(S, 'caro', CC, -.15, P=ST(P, st), expr='laugh', talk=True); pencil(S, h, 'l', np.asarray(hand(h, 'l', (0, .26, .08))))
    img = ofcd(S, dof=(2.6, .05))
    return holo(img, S, (CC[0], 4.0, CC[2]), pan_big('', 'CAROLYN', None, YEL, YEL, '', None, 104), (400, 130), k=st / .08, col=YEL, top=10)

# s08 She draws and draws. Phil picks one... a simple swoosh.
CD = (-.45, 0, -3.25)
def draw_pose(lt):
    sc = .05 * math.sin(lt * 9)
    P = pz(handR='grab', handL='open', head=(.4, 0, 0), torso=(.2, 0))
    P = I.reach('caro', CD, 0.0, P, 'l', (CD[0] - .25, 1.34, -2.55))
    return I.reach('caro', CD, 0.0, P, 'r', (round((CD[0] + .15 + sc) * 20) / 20, 1.36, -2.45))
@shot('s08')
def s08(u, lt, Tn):
    t1 = Wd('s08', 'phil', 1.4) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    def sheets():
        for j, (x, z) in enumerate(((-.9, -2.2), (-.5, -2.0), (.15, -2.35), (.75, -2.1))):
            sbox(S, (CD[0] + x * .8, 1.295, z), (.17, .004, .22), '#fbf8f0', .2, R=Ry(.3 * (j - 1.5)))
            S.rs.ell(V(CD[0] + x * .8, 1.302, z), V(.08, .002, .06), M(('#1e1e22', '#c8282a', '#2a5ab8', '#1e1e22')[j], .3))
    if i == 0:
        c = cam(k, ((-.25, 2.95, .9), (-.45, 2.1, -3.0), 50), ((-.35, 2.85, .4), (-.45, 2.1, -3.0), 48), pb=1.0); S = OFC(c, lt, 'chart', expo=.95)
        h = guy(S, 'caro', CD, 0.0, P=draw_pose(lt), expr='think')
        pencil(S, h, 'r', (CD[0] + .17 + .05 * math.sin(lt * 9), 1.3, -2.3))
        sheets()
        img = ofcd(S, dof=(3.0, .05))
        return holo(img, S, (-.45, 4.4, -2.6), pan_big('', 'DRAWS & DRAWS', None, CYAN, WHT, '', None, 80), (460, 120), k=st / .1, col=CYAN, top=10)
    c = two(k, 6.4, 0, 2.6, 44, -1.6, -.7); S = OFC(c, lt, 'chart')
    h = guy(S, 'caro', CD, 0.0, P=ST(pz(armR=(.5, .3, .8), armL=(.5, .3, .8), head=(.1, .3, 0)), st), expr='happy')
    sheets()
    PP = (-1.2, 0, -1.45)
    P = I.reach('phil', PP, .6, pz(handR='point', armL=(.5, .3, .8), head=(.3, .2, 0), lean=(.1, 0.)), 'r', (-.33, 1.45, -2.1))
    guy(S, 'phil', PP, .6, P=P, expr='think', talk=True)
    img = ofcd(S)
    img = sparkle(img, S, (CD[0] + .12, 1.35, -2.35), st, 8)
    return holo(img, S, (-.7, 4.4, -1.6), pan_big('', 'THE SWOOSH', None, YEL, YEL, '', None, 104), (440, 130), k=st / .08, col=YEL, top=10)

# s09 His review? "I don't love it... but it will grow on me." Wow. Thanks.
@shot('s09')
def s09(u, lt, Tn):
    t1 = Wd('s09', 'but', 1.8) - .1; t2 = Wd('s09', 'wow', 3.4) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i < 2:
        c = ccu(PO, k if i == 0 else 1.0 - .3 * k, .3, y=2.7, ty=.05); S = OFC(c, lt, 'chart')
        P = pz(armR=(.9, .3, 1.5), handR='fist', armL=(1.3, .5, 1.6), handL='open', head=(.05, .25, .1), shrug=.3)
        guy(S, 'phil', PO, .2, P=ST(P, lt), expr='think' if i == 0 else 'happy', talk=True)
        img = ofcd(S, dof=(2.6, .05))
        w = "I DON'T LOVE IT" if i == 0 else 'IT WILL GROW ON ME'
        return holo(img, S, (PO[0], 4.1, PO[2]), pan_big('', w, None, RED if i == 0 else YEL, WHT, '', None, 70), (520, 120), k=st / .08, col=RED if i == 0 else YEL, top=10)
    CC = (.3, 0, .2)
    c = ccu(CC, k, -.3, y=2.6, ty=.0); S = OFC(c, lt, 'chart')
    guy(S, 'caro', CC, -.15, P=ST(pz(armR=(.9, .3, 1.5), handR='open', armL=(.9, .3, 1.5), handL='open', head=(.1, 0, 0), shrug=.9), st), expr='shock', eyes='wide', mouth=.4)
    img = ofcd(S, dof=(2.6, .05))
    return hooktext(img, [('WOW. THANKS.', YEL)], st, y=.11, settle=True)

# s10 She sends him a bill. Thirty-five dollars.
@shot('s10')
def s10(u, lt, Tn):
    t1 = Wd('s10', 'thirty-five', 1.2) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    CC = (.3, 0, .2)
    if i == 0:
        c = two(k, 6.2, 0, 2.6, 42, -.4, 0); S = OFC(c, lt, 'chart')
        Pc = I.reach('caro', (.75, 0, -.4), -.7, pz(handR='grab', armL=(.5, .3, .8), head=(-.05, -.2, 0)), 'r', (.18, 1.58, -.05))
        hc = guy(S, 'caro', (.75, 0, -.4), -.7, P=Pc, expr='happy', talk=True); a = np.asarray(hand(hc, 'r', (0, .1, .07))); stbox(S, (a[0], a[1] + .19, a[2] + .03), (.17, .23, .005), '#ffffff', tex25('invoice'), em=.15)
        Pp = I.reach('phil', (-.75, 0, -.4), .7, pz(handL='grab', handR='open', armR=(.3, .2, .4), head=(-.05, .2, 0)), 'l', (.06, 1.86, .0))
        guy(S, 'phil', (-.75, 0, -.4), .7, P=Pp, expr='think')
        img = ofcd(S)
        return holo(img, S, (0, 4.4, -.4), pan_big('', 'THE BILL', None, YEL, WHT, '', None, 100), (400, 130), k=st / .08, col=YEL, top=10)
    c = ccu(CC, k, -.3, y=2.6, ty=.0); S = OFC(c, lt, 'chart')
    P = I.reach('caro', CC, -.1, pz(handR='grab', armL=(1.2, .5, 1.5), handL='point', head=(-.1, -.1, 0)), 'r', (CC[0] + .35, 2.0, CC[2] + .45))
    h = guy(S, 'caro', CC, -.1, P=P, expr='laugh', talk=True); invoice(S, h, 'r', 1.2)
    img = ofcd(S, dof=(2.6, .05))
    img = sparkle(img, S, (CC[0] + .35, 2.45, CC[2] + .45), st, 8)
    return holo(img, S, (CC[0] - .2, 4.0, CC[2]), pan_big('', '$35', None, GRN, GRN, '', None, 130), (320, 140), k=st / .06, col=GRN, top=10)

# s11 Then they need a name. An employee dreams it in his sleep: Nike, the Greek goddess of victory.
JF = (-.2, 0, .1)
@shot('s11')
def s11(u, lt, Tn):
    tn = Wd('s11', 'nike', 3.0); tg = Wd('s11', 'greek', 3.6)
    i, st, sd = sub(lt, [0, tn - .1]); k = st / sd
    if i == 0:   # Jeff dozing at the desk, then wakes
        c = ccu(JF, k, .3, y=2.1, ty=.0); S = OFC(c, lt, 'chart', expo=.9)
        nod = .25 + .1 * math.sin(lt * 2)
        guy(S, 'jeff', JF, .1, P=pz(armR=(.3, .2, 1.2), armL=(.3, .2, 1.2), handR='open', handL='open', head=(nod * .6, 0, .25), shrug=.35, lean=(.1, 0.)), expr='sleep', blink=1.0)
        img = ofcd(S, dof=(2.6, .05))
        return holo(img, S, (JF[0], 4.0, JF[2]), pan_big('', 'Z Z Z', None, CYAN, CYAN, '', None, 100), (360, 130), k=st / .1, col=CYAN, top=10)
    c = ccu(JF, .6 + .4 * k, .3, y=2.6, ty=.0); S = OFC(c, lt, 'chart')
    guy(S, 'jeff', JF, .1, P=ST(pz(armR=(2.9, .4, .3), armL=(2.9, .4, .3), handR='fist', handL='fist', head=(-.2, 0, 0)), st), expr='excited', mouth=.6)
    img = ofcd(S, dof=(2.6, .05))
    img = sparkle(img, S, (JF[0], 3.2, JF[2]), st, 10)
    w = 'NIKE!' if lt < tg - .05 else 'GODDESS OF VICTORY'
    return holo(img, S, (JF[0], 4.0, JF[2]), pan_big('', w, None, YEL, YEL, '', None, 120 if w == 'NIKE!' else 70), (480, 140), k=(lt - (tn if w == 'NIKE!' else tg)) / .08, col=YEL, top=10)

# s12 Phil doesn't like it either. The deadline wins.
@shot('s12')
def s12(u, lt, Tn):
    t1 = Wd('s12', 'the', 1.3) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    c = ccu(PO, k, .3, y=2.7, ty=.05); S = OFC(c, lt, 'chart')
    if i == 0:
        guy(S, 'phil', PO, .2, P=ST(pz(armR=(.9, .3, 1.5), handR='fist', armL=(.9, .3, 1.5), handL='fist', head=(.1, -.2, 0)), st), expr='angry', mouth=.3)
        img = ofcd(S, dof=(2.6, .05))
        return holo(img, S, (PO[0], 4.1, PO[2]), pan_big('', 'NOPE', None, RED, RED, '', None, 120), (320, 130), k=st / .08, col=RED, top=10)
    guy(S, 'phil', PO, .2, P=ST(pz(armR=(.9, .3, 1.5), handR='open', armL=(.9, .3, 1.5), handL='open', head=(.1, 0, 0), shrug=.9), st), expr='sad', mouth=.3)
    img = ofcd(S, dof=(2.6, .05))
    return holo(img, S, (PO[0], 4.1, PO[2]), pan_big('', 'DEADLINE', None, YEL, YEL, '', None, 104), (400, 130), k=st / .08, col=YEL, top=10)

# s13 The swoosh ends up on shoes, shirts, and the biggest athletes on Earth.
O0 = (0, 0, .6)
@shot('s13')
def s13(u, lt, Tn):
    t1 = Wd('s13', 'biggest', 2.4) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:   # the shop full of white sneakers, kids grabbing them
        c = two(k, 7.4, 0, 2.6, 46, -.5, 0); S = SHP(c, lt, 'work')
        for nm, pp, yy in (('tb', (-.8, 0, -.5), .35), ('tr', (.8, 0, -.5), -.35)):
            side = 'r' if pp[0] < 0 else 'l'
            P = I.reach(nm, pp, yy, pz(**{('hand' + side.upper()): 'grab', ('arm' + ('L' if side == 'r' else 'R')): (2.6, .5, .5), ('hand' + ('L' if side == 'r' else 'R')): 'fist'}), side, (pp[0] * .55, 2.1, -.1))
            h = guy(S, nm, pp, yy, P=P, expr='laugh'); hshoe(S, h, side, 1.3, WHS, sole='#e8662a')
        img = shpd(S)
        return holo(img, S, (0, 4.4, -.5), pan_big('', 'EVERYWHERE', None, YEL, YEL, '', None, 104), (420, 130), k=st / .08, col=YEL, top=10)
    c = cam(k, ((.3, 2.6, 4.6), (0, 2.6, -1.0), 46), ((.0, 2.7, 3.6), (0, 2.7, -1.0), 44), pb=1.0); S = STAD(c, lt, 1.0)
    up = .15 * math.sin(lt * 5)
    guy(S, 'ath', O0, 0.0, P=pz(armR=(2.5, .55, .3 + up), armL=(2.5, .55, .3 + up), handR='fist', handL='fist', head=(-.2, 0, 0), shrug=.2), expr='laugh', mouth=.7)
    S.rs.cvx(V(O0[0], 2.0, O0[2] + .35), _cyl(.1, .025, 14), M(GOLD, .9, .1), Rx(PI / 2))
    S.rs.cap(V(O0[0] - .12, 2.45, O0[2] + .24), V(O0[0], 2.08, O0[2] + .33), .015, M(RD, .3)); S.rs.cap(V(O0[0] + .12, 2.45, O0[2] + .24), V(O0[0], 2.08, O0[2] + .33), .015, M(RD, .3))
    img = stadd(S, dof=(3.6, .05))
    return holo(img, S, (0, 4.4, O0[2]), pan_big('', 'BIGGEST ATHLETES', None, YEL, WHT, '', None, 74), (480, 120), k=st / .1, col=YEL, top=10)

# s14 Twelve years later, Phil surprises Carolyn: a gold swoosh ring with a diamond... and five hundred Nike shares.
@shot('s14')
def s14(u, lt, Tn):
    t1 = Wd('s14', 'gold', 2.0) - .1; t2 = Wd('s14', 'five', 4.0) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = two(k, 7.0, 0, 2.3, 44, -.5, 0); S = OFC(c, lt, 'chart')
        guy(S, 'caro', (.95, 0, -.5), -.5, P=ST(pz(armR=(.2, .1, .3), armL=(.2, .1, .3), head=(-.05, -.2, 0)), st), expr='happy')
        guy(S, 'phil', (-.95, 0, -.5), .5, P=ST(pz(armR=(.2, .1, .3), armL=(.2, .1, .3), head=(-.05, .2, 0)), st), expr='laugh', talk=True)
        img = ofcd(S)
        return datehit(img, '12 YEARS LATER', st - .02, .13, YEL, 1.5)
    if i == 1:   # the ring close-up
        c = two(k, 5.6, -.15, 2.4, 42, -.5, 0); S = OFC(c, lt, 'chart')
        P = I.reach('phil', (-.8, 0, -.5), .5, pz(handR='open', armL=(.5, .3, .8), head=(.1, .3, 0)), 'r', (-.15, 1.95, -.3))
        h = guy(S, 'phil', (-.8, 0, -.5), .5, P=P, expr='happy')
        ring(S, h, 'r')
        guy(S, 'caro', (.8, 0, -.5), -.5, P=ST(pz(armR=(2.0, .3, 1.7), armL=(2.0, .3, 1.7), handR='open', handL='open'), st), expr='shock', eyes='wide', mouth=.5)
        img = ofcd(S, dof=(1.5, .05))
        img = sparkle(img, S, (-.15, 2.1, -.25), st, 10)
        return holo(img, S, (0, 4.2, -.5), pan_big('', 'GOLD + DIAMOND', None, YEL, YEL, '', None, 74), (460, 120), k=st / .1, col=YEL, top=10)
    CC = (.3, 0, .2)
    c = ccu(CC, k, -.3, y=2.6, ty=.0); S = OFC(c, lt, 'chart')
    P = I.reach('caro', CC, -.1, pz(handR='grab', armL=(2.2, .5, .9), handL='open', head=(-.1, -.1, 0)), 'r', (CC[0] + .35, 2.0, CC[2] + .45))
    h = guy(S, 'caro', CC, -.1, P=P, expr='excited', mouth=.6)
    a = np.asarray(hand(h, 'r', (0, .06, .07))); stbox(S, (a[0], a[1] + .16, a[2] + .03), (.2, .13, .005), '#ffffff', tex25('shares'), em=.15)
    img = ofcd(S, dof=(2.6, .05))
    return holo(img, S, (CC[0] - .2, 4.0, CC[2]), pan_big('', '500 SHARES', None, GRN, GRN, '', None, 104), (420, 130), k=st / .08, col=GRN, top=10)

# s15 Those shares grew to about three million dollars.
@shot('s15')
def s15(u, lt, Tn):
    k = cl(lt / max(Tn, .1))
    c = two(k, 8.6, 0, 2.5, 46, -.5, 0); S = OFC(c, lt, 'chart')
    for nm, pp, yy, P in I.group_jump(['phil', 'caro'], (0, 0, -.5), lt, .1, gap=2.2, h=.7):
        guy(S, nm, pp, yy, P=P, expr='laugh')
    I.money_rain(S, (0, 0, -1.95), lt, 40, 6.0); I.money_rain(S, (0, 0, 1.6), lt, 14, 5.0, seed=9)
    img = ofcd(S)
    return holo(img, S, (0, 4.4, -.5), pan_big('', '$3 MILLION', None, GRN, GRN, '', None, 110), (420, 140), k=lt / .08, col=GRN, top=10)

# s16 Not bad for a drawing Phil didn't even love... because Nike's famous logo... -> LOOP to frame 0
@shot('s16')
def s16(u, lt, Tn):
    kk = cl(lt / Tn)
    c = cam(kk, ((.05, 2.68, 4.4), (.05, 2.38, -2.4), 47), ((-.05, 2.6, 3.8), (.05, 2.4, -2.4), 46), pb=1.0)
    return hook_shot(lt - Tn, 0.0, hook=(Tn - lt < .55), c=c, tl=0.0)
