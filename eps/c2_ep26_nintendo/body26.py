# ================================================================== ep26 Nintendo: started by selling playing cards (v5)
from sets_v3 import _cyl
NAVY = '#24345a'; GOLD = '#f4c430'; CRED = '#d82a2a'
PM.CAST.update({
 'fus':  dict(skin='#ecc8a0', hair='#b4b4ba', top='#2a3a5a', pants='#2a2a34', shoes='#1e1612', glasses=False, hairstyle='slick', beard='full', bcol='#c0c0c6', detail='crew',
              h=.96, w=1.0, jaw=1.0, seed=2601),
 'hiro': dict(skin='#f0cfa8', hair='#141210', top='#2a2a34', pants='#24242c', shoes='#1e1612', glasses=False, hairstyle='slick', beard=None, detail='crew', tie='#c8282a',
              tuck=True, h=1.0, w=.98, jaw=1.0, seed=2602),
 'yok':  dict(skin='#eec8a2', hair='#1a1410', top='#a8b8ca', pants='#3a3a44', shoes='#1e1612', glasses=False, hairstyle='wavy', beard=None, detail='crew',
              h=.98, w=.98, jaw=.98, seed=2603),
 'dexe': dict(skin='#f0c8a4', hair='#8a6a3a', top='#3a5a8a', pants='#2a2a34', shoes='#1e1612', glasses=False, hairstyle='slick', beard=None, detail='crew', tie='#f4c430',
              tuck=True, h=1.04, w=1.04, jaw=1.06, seed=2604),
 'usx':  dict(skin='#ecc0a0', hair='#a8a8a8', top='#5a4030', pants='#2a2a34', shoes='#1e1612', glasses=False, hairstyle='slick', beard=None, detail='crew', tie='#2a5ab8',
              tuck=True, h=1.0, w=1.08, jaw=1.08, seed=2605),
})
PH.update(fus=.4, hiro=1.0, yok=1.6, dexe=.7, usx=1.3)

# ---------------- textures
def _card_img(v):
    W_, H_ = 200, 300; im = Image.new('RGB', (W_, H_), (250, 248, 240)); d = ImageDraw.Draw(im)
    bg = [(214, 40, 40), (30, 40, 70), (214, 40, 40)][v % 3]
    d.rectangle((14, 14, W_ - 14, H_ - 14), fill=bg)
    if v % 3 == 0:     # blossoms
        for (x, y) in ((60, 80), (130, 120), (80, 190), (140, 220)):
            for a in range(5):
                q = a * 2 * math.pi / 5; d.ellipse((x + 18 * math.cos(q) - 14, y + 18 * math.sin(q) - 14, x + 18 * math.cos(q) + 14, y + 18 * math.sin(q) + 14), fill=(255, 200, 220))
            d.ellipse((x - 8, y - 8, x + 8, y + 8), fill=(250, 220, 60))
    elif v % 3 == 1:   # full moon over grass
        d.ellipse((50, 50, 150, 150), fill=(250, 240, 200))
        d.polygon([(14, 286), (14, 200), (100, 170), (186, 200), (186, 286)], fill=(60, 60, 70))
    else:              # red maple leaves
        for (x, y) in ((70, 90), (130, 160), (75, 225)):
            d.polygon([(x, y - 30), (x + 12, y - 6), (x + 32, y - 10), (x + 16, y + 8), (x + 22, y + 30), (x, y + 16), (x - 22, y + 30), (x - 16, y + 8), (x - 32, y - 10), (x - 12, y - 6)], fill=(255, 210, 60))
    return im
def _tex26(kind):
    if kind.startswith('card'): return _card_img(int(kind[4:]))
    if kind == 'sign': return SX._sign_img('NINTENDO · KYOTO', (1280, 240), (190, 30, 30), (250, 250, 250), fs=84, border=(250, 250, 250))
    if kind == 'usa': return SX._sign_img('U.S. PLAYING CARD CO.', (1280, 240), (30, 40, 90), (250, 250, 250), fs=74, border=(250, 250, 250))
    if kind == 'fac': return SX._sign_img('NINTENDO CARD FACTORY', (1280, 240), (190, 30, 30), (250, 250, 250), fs=74, border=(250, 250, 250))
    if kind == 'wall':   # poster: grid of cards
        im = Image.new('RGB', (600, 340), (240, 232, 214))
        for j in range(5):
            for r in range(2):
                c = _card_img(j + r).resize((90, 135)); im.paste(c, (30 + j * 112, 25 + r * 160))
        return im
    if kind == 'crash':
        W_, H_ = 600, 340; im = Image.new('RGB', (W_, H_), (240, 236, 224)); d = ImageDraw.Draw(im)
        d.text((W_ / 2, 40), 'STOCK (YEN)', font=fnt(44, 'black'), fill=(30, 40, 80), anchor='mm')
        pts = [(60, 90), (170, 100), (260, 150), (360, 230), (460, 280), (550, 305)]
        d.line(pts, fill=(210, 30, 30), width=12)
        return im
    return Image.new('RGB', (8, 8), (255, 255, 255))
def tex26(kind): return stimg('ep26_' + kind, lambda: _tex26(kind))

# ---------------- props
def card(S, p, R=None, s=1.0, v=0):
    stbox(S, p, (.11 * s, .165 * s, .004), '#ffffff', tex26('card%d' % v), em=.12, R=R)
def fan(S, h, side='r', s=1.0):
    a = np.asarray(hand(h, side, (0, .1, .07)))
    for j in range(3):
        q = (j - 1) * .38
        R = Rz(-q); off = R @ V(0, .16 * s, 0)
        card(S, (a[0] + off[0], a[1] + off[1], a[2] + .03 + j * .006), R, s, j)
def handheld(S, h, side='r', s=1.0):
    a = np.asarray(hand(h, side, (0, .08, .07)))
    sbox(S, (a[0], a[1] + .12 * s, a[2] + .03), (.12 * s, .19 * s, .03 * s), '#d4d4d8', .5)
    zf = a[2] + .03 + .03 * s + .004
    sbox(S, (a[0], a[1] + .19 * s, zf), (.085 * s, .07 * s, .003), '#8ab83a', .3, em=.5)
    sbox(S, (a[0] - .05 * s, a[1] + .04 * s, zf), (.025 * s, .008 * s, .003), '#2a2a30', .3)
    sbox(S, (a[0] - .05 * s, a[1] + .04 * s, zf), (.008 * s, .025 * s, .003), '#2a2a30', .3)
    for j in range(2): S.rs.ell(V(a[0] + (.03 + j * .04) * s, a[1] + (.03 + j * .02) * s, zf), V(.016, .016, .006) * s, M('#a8283a', .4))
def deck(S, p, s=1.0, v=0, n=6):
    for j in range(n): sbox(S, (p[0], p[1] + .006 + j * .012, p[2]), (.11 * s, .006, .165 * s), ('#f4f0e6', '#d82a2a')[j % 2], .3)
    card(S, (p[0], p[1] + .02 + n * .012, p[2]), Rx(-PI / 2), s, v)
def ultrahand(S, h, side='r', ext=1.0, dx=1):
    """generic lattice extending arm with a 2-finger claw, pointing forward (+z) from the hand"""
    a = np.asarray(hand(h, side, (0, .02, .06)))
    n = 5; L = .08 + .11 * ext; y0 = a[1]; z = a[2] + .04
    for j in range(n):
        x0 = a[0] + dx * (.03 + j * L); x1 = x0 + dx * L
        S.rs.cap(V(x0, y0 - .07, z), V(x1, y0 + .07, z), .018, M('#f4f2ea', .4))
        S.rs.cap(V(x0, y0 + .07, z), V(x1, y0 - .07, z), .018, M('#f4f2ea', .4))
        S.rs.ell(V((x0 + x1) / 2, y0, z), V(.026, .026, .026), M(CRED, .5))
    xt = a[0] + dx * (.03 + n * L)
    S.rs.box(V(xt + dx * .02, y0, z), V(.025, .09, .04), M(CRED, .5))
    for sy in (-1, 1): S.rs.cap(V(xt + dx * .03, y0 + sy * .08, z), V(xt + dx * .15, y0 + sy * .045, z), .02, M(CRED, .5))
    return (xt + dx * .14, y0, z)
def vacuum(S, p, s=1.0):
    O = V(*p)
    S.rs.box(O + V(0, .2 * s, 0), V(.3, .2, .22) * s, M('#5aa0d8', .6))
    S.rs.cvx(O + V(-.2 * s, .0, .16 * s), _cyl(.08 * s, .04 * s, 10), M('#2a2a30', .4), Rz(PI / 2))
    S.rs.cvx(O + V(.2 * s, .0, .16 * s), _cyl(.08 * s, .04 * s, 10), M('#2a2a30', .4), Rz(PI / 2))
    S.rs.cap(O + V(.28 * s, .25 * s, 0), O + V(.7 * s, .7 * s, .2 * s), .04 * s, M('#3a3a40', .4))


def pad(S, h):
    a = np.asarray(hand(h, 'r', (0, 0, .05))); b = np.asarray(hand(h, 'l', (0, 0, .05)))
    MS.controller(S, tuple((a + b) / 2), Ry(0.0))
def PADP(nm, pos, yaw=0.0, bob=0.0):
    P = pz(handR='grab', handL='grab', head=(.2, 0, 0))
    P = I.reach(nm, pos, yaw, P, 'r', (pos[0] + .13, 1.55 + bob, pos[2] + .45))
    return I.reach(nm, pos, yaw, P, 'l', (pos[0] - .13, 1.55 + bob, pos[2] + .45))

# ---------------- sets: Nintendo office / Kyoto shop (office50 relabelled), card factory (shop24 work patched)
def _deskdeck(S, p, s=1.0, col=None, lid=None, open_=False, fill=None): deck(S, (p[0], p[1], p[2]), .9, 0, 5)
def _nod(S, p, col=None, s=1.0, squish=0.0): pass
SIGN = ['sign']
def _scr26(kind):
    if kind == 'kutol': return tex26(SIGN[0])
    if kind in ('wall', 'crash'): return tex26(kind)
    return tex(kind)
def OFC(c, lt, kind='wall', expo=1.0, shake=0.0, sign='sign', nophone=False):
    S = V4.scene_int(c, lt, shake=shake); S.look = dict(V4.LOOK_INT, expo=expo); SIGN[0] = sign
    g = office50.__globals__; old = (g['tex'], g['can'], g['dough']); g['tex'] = _scr26; g['can'] = _deskdeck; g['dough'] = _nod
    ph = F.V3.rotary_phone
    if nophone: F.V3.rotary_phone = lambda *a, **k: None
    try: office50(S, lt, kind)
    finally: g['tex'], g['can'], g['dough'] = old; F.V3.rotary_phone = ph
    # card box shelf left
    snc(S, lambda: [sbox(S, (-6.6 + j * .55, 2.15 + r * 1.0, -4.0), (.2, .14, .1), ('#d82a2a', '#f4f0e6', '#24345a', GOLD)[(j + r) % 4], .3) for r in range(3) for j in range(4)])
    _al(S, (-3.5, 5.0, 1.0), '#fff0d8', .8, 8)
    return S
def ofcd(S, dof=None): return done(S, office_ground(), dof)
def _fshoe(S, p, s=1.0, col=None, R=None): deck(S, (p[0], p[1], p[2]), .8 * s / 1.6 if s > 1.2 else .8, int(p[0] * 7) % 3, 4)
def _flast(S, p, col=None): deck(S, (p[0], p[1], p[2]), 1.0, 1, 8)
def _ftex(kind): return tex26('fac') if kind == 'sign' else tex24(kind)
def FAC(c, lt, expo=1.05):
    S = V4.scene_int(c, lt); S.look = dict(V4.LOOK_INT, expo=expo); S._m24 = 'work'
    g = shop24.__globals__; old = (g['shoe'], g['last_shoe'], g['tex24']); g['shoe'] = _fshoe; g['last_shoe'] = _flast; g['tex24'] = _ftex
    try: shop24(S, lt, 'work')
    finally: g['shoe'], g['last_shoe'], g['tex24'] = old
    return S
def facd(S, dof=None): return done(S, shop_ground('work'), dof)
def ROAD26(c, lt):
    S = V4.scene_out(c, lt); CS.road30(S, lt, car=False)
    CS.car30(S, (.4, 0, -1.9), 0.0, '#f0c020', 1.0, load=False)
    stbox(S, (.25, 1.79, -1.9), (.32, .1, .1), '#ffffff', stimg('ep26_taxi', lambda: SX._sign_img('TAXI', (320, 100), (30, 30, 30), (250, 220, 40), fs=70)), em=.4)
    _al(S, (0, 6, 3), '#fff2d8', 1.0, 9)
    return S

# ---------------- hook (frame 0 / loop): Fusajiro holds up a fan of flower cards, a modern gamer shocked behind with a handheld
C0 = (-.35, 0, .55); P0 = (.68, 0, -.35)
def FHOLD(lt):
    P = pz(handR='grab', armL=(1.2, .5, 1.5), handL='point', head=(-.12, -.15, .05), shrug=.4, lean=(-.04, 0.))
    return I.reach('fus', C0, .2, P, 'r', (C0[0] + .42, 2.12, C0[2] + .48))
def GHOLD(lt):
    P = pz(handR='grab', armL=(1.6, .6, 1.2), handL='open', head=(-.1, .15, 0), shrug=.6)
    return I.reach('tr', P0, -.35, P, 'r', (P0[0] - .12, 1.9, P0[2] + .6))
def hook_shot(lt, k, hook=True, c=None, tl=None):
    c = c or cam(k, ((-.05, 2.6, 3.8), (.05, 2.4, -2.4), 46), ((-.12, 2.56, 3.45), (.05, 2.42, -2.4), 45), pb=1.0)
    S = OFC(c, lt, 'wall', expo=1.12)
    hc = guy(S, 'fus', C0, .2, P=FHOLD(lt), expr='excited', mouth=.5, blink=0.0); fan(S, hc, 'r', 1.35)
    hp = guy(S, 'tr', P0, -.35, P=GHOLD(lt), expr='shock', eyes='wide', mouth=.6, blink=0.0); handheld(S, hp, 'r', 1.3)
    img = ofcd(S, dof=(3.4, .05))
    if hook: img = hooktext(img, [('NINTENDO SOLD', WHT), ('PLAYING CARDS?!', YEL)], lt if tl is None else tl, y=.11, settle=False)
    return img

# s01 Nintendo started by selling... playing cards.
@shot('s01')
def s01(u, lt, Tn):
    return hook_shot(lt, cl(lt / max(Tn, .1)))

# s02 Before any console, before any game you've played... there was paper.
K0 = (0, 0, -.4)
@shot('s02')
def s02(u, lt, Tn):
    t1 = Wd('s02', 'there', 2.2) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((.3, 2.3, 4.4), (0, 1.9, -.4), 48), ((.1, 2.2, 3.6), (0, 1.95, -.4), 46), pb=1.0); S = KN24(c, lt)
        P = PADP('tb', K0, 0.0)
        h = guy(S, 'tb', K0, 0.0, P=P, expr='happy', mouth=.3); pad(S, h)
        img = kn24d(S, dof=(3.0, .05))
        return holo(img, S, (0, 3.85, -.4), pan_big('', 'BEFORE CONSOLES', None, CYAN, WHT, '', None, 76), (480, 120), k=st / .1, col=CYAN, top=10)
    c = cam(k, ((-.1, 2.1, 1.2), (0, 1.35, -2.3), 46), ((.0, 2.0, .7), (0, 1.35, -2.3), 42), pb=1.0); S = OFC(c, lt, 'wall', expo=1.0)
    for j, (x, z) in enumerate(((-.5, -2.15), (-.15, -2.3), (.2, -2.15), (.55, -2.3))):
        card(S, (x, 1.3, z), Rx(-PI / 2) @ Rz(.2 * (j - 1.5)), 1.2, j)
    img = ofcd(S, dof=(2.0, .05))
    return holo(img, S, (0, 2.5, -2.3), pan_big('', 'PAPER.', None, YEL, YEL, '', None, 110), (380, 130), k=st / .08, col=YEL, top=10)

# s03 Kyoto, Japan. 1889. Fusajiro Yamauchi paints flower cards by hand.
CD = (-.45, 0, -3.25)
def paint_pose(lt):
    sc = round(.05 * math.sin(lt * 6) * 20) / 20
    P = pz(handR='grab', handL='open', head=(.4, 0, 0), torso=(.2, 0))
    P = I.reach('fus', CD, 0.0, P, 'l', (CD[0] - .25, 1.34, -2.55))
    return I.reach('fus', CD, 0.0, P, 'r', (CD[0] + .15 + sc, 1.36, -2.45))
@shot('s03')
def s03(u, lt, Tn):
    t1 = Wd('s03', 'fusajiro', 2.0) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((.0, 3.4, 6.4), (0, 2.3, -2.0), 48), ((.0, 3.0, 5.4), (0, 2.3, -2.0), 46), pb=1.0); S = OFC(c, lt, 'wall', nophone=True)
        guy(S, 'fus', (-.9, 0, -.2), .3, P=ST(pz(armR=(2.2, .5, .9), handR='point', head=(-.15, .2, 0)), st), expr='happy', talk=True)
        img = ofcd(S)
        img = datehit(img, 'KYOTO 1889', st - .02, .3, YEL, 1.4)
        return img
    c = cam(k, ((-.25, 2.95, .9), (-.45, 2.1, -3.0), 50), ((-.35, 2.85, .4), (-.45, 2.1, -3.0), 48), pb=1.0); S = OFC(c, lt, 'wall', expo=.95, nophone=True)
    h = guy(S, 'fus', CD, 0.0, P=paint_pose(lt), expr='think')
    S.rs.cap(V(*hand(h, 'r', (0, .02, .04))), V(CD[0] + .17 + round(.05 * math.sin(lt * 6) * 20) / 20, 1.31, -2.3), .012, M('#3a2a1e', .4))
    for j, (x, z) in enumerate(((-.9, -2.2), (-.5, -2.0), (.15, -2.3), (.75, -2.1))):
        card(S, (CD[0] + x * .8, 1.3, z), Rx(-PI / 2) @ Rz(.3 * (j - 1.5)), 1.0, j)
    img = ofcd(S, dof=(3.0, .05))
    return holo(img, S, (-.45, 4.75, -2.6), pan_big('', 'BY HAND', None, CYAN, WHT, '', None, 96), (420, 120), k=st / .1, col=CYAN, top=10)

# s04 Sixty years later, his great-grandson Hiroshi takes over. He's twenty-one.
@shot('s04')
def s04(u, lt, Tn):
    t1 = Wd('s04', "he's", 2.6) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = two(k, 6.4, 0, 2.6, 42, -.4, 0); S = OFC(c, lt, 'wall')
        for nm, pp, yy, P in I.handshake('fus', 'hiro', (0, 0, -.4), st):
            guy(S, nm, pp, yy, P=P, expr='happy')
        img = ofcd(S)
        return holo(img, S, (0, 4.4, -.4), pan_big('', 'HIROSHI', None, YEL, YEL, '', None, 104), (400, 130), k=st / .08, col=YEL, top=10)
    HC = (.3, 0, .2)
    c = ccu(HC, k, -.3, y=2.7, ty=.05); S = OFC(c, lt, 'wall')
    guy(S, 'hiro', HC, -.15, P=ST(pz(armR=(2.0, .5, .7), handR='fist', armL=(.5, .3, .8), head=(-.1, .1, 0)), st), expr='excited', talk=True)
    img = ofcd(S, dof=(2.6, .05))
    return holo(img, S, (HC[0], 4.1, HC[2]), pan_big('', 'AGE 21', None, YEL, YEL, '', None, 120), (360, 130), k=st / .08, col=YEL, top=10)

# s05 He signs a deal with Disney: cartoon characters on the cards. Six hundred thousand packs in one year!
@shot('s05')
def s05(u, lt, Tn):
    t1 = Wd('s05', 'cartoon', 1.8) - .1; t2 = Wd('s05', 'six', 3.0) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = two(k, 6.4, 0, 2.6, 42, -.4, 0); S = OFC(c, lt, 'wall')
        for nm, pp, yy, P in I.handshake('hiro', 'dexe', (0, 0, -.4), st):
            guy(S, nm, pp, yy, P=P, expr='laugh')
        img = ofcd(S)
        return holo(img, S, (0, 4.5, -.4), pan_big('', 'DISNEY DEAL', None, CYAN, WHT, '', None, 92), (440, 120), k=st / .1, col=CYAN, top=10)
    if i == 1:
        HC = (.3, 0, .2)
        c = ccu(HC, k, -.3, y=2.6, ty=.0); S = OFC(c, lt, 'wall')
        P = I.reach('hiro', HC, -.1, pz(handR='grab', armL=(1.2, .5, 1.5), handL='point', head=(-.1, -.1, 0)), 'r', (HC[0] + .35, 2.0, HC[2] + .45))
        h = guy(S, 'hiro', HC, -.1, P=P, expr='excited', talk=True); fan(S, h, 'r', 1.2)
        img = ofcd(S, dof=(2.6, .05))
        return holo(img, S, (HC[0] - .2, 4.0, HC[2]), pan_big('', 'CARTOON CARDS', None, YEL, WHT, '', None, 80), (460, 120), k=st / .1, col=YEL, top=10)
    c = two(k, 8.6, 0, 2.5, 46, -.5, 0); S = OFC(c, lt, 'wall')
    for nm, pp, yy, P in I.group_jump(['hiro', 'dexe'], (0, 0, -.5), st, .1, gap=2.2, h=.7):
        guy(S, nm, pp, yy, P=P, expr='laugh')
    I.money_rain(S, (0, 0, -2.3), st, 40, 4.0); I.money_rain(S, (0, 0, 1.6), st, 14, 5.0, seed=9)
    for x in (-.7, -.35, .0, .3): deck(S, (x, 1.29, -2.3), 1.2, int(x * 10) % 3, 8)
    img = ofcd(S)
    return holo(img, S, (0, 4.4, -.5), pan_big('', '600,000 PACKS', None, GRN, GRN, '', None, 86), (460, 130), k=st / .08, col=GRN, top=10)

# s06 Then he visits the biggest card company in the world, in America... and it's a tiny office.
UX = (.75, 0, -.4); UH = (-.75, 0, -.4)
@shot('s06')
def s06(u, lt, Tn):
    t1 = Wd('s06', 'and', 3.0) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = two(k, 6.6, 0, 2.6, 42, -.4, 0); S = OFC(c, lt, 'wall', sign='usa')
        for nm, pp, yy, P in I.handshake('hiro', 'usx', (0, 0, -.4), st):
            guy(S, nm, pp, yy, P=P, expr='happy')
        img = ofcd(S)
        return holo(img, S, (0, 4.5, -.4), pan_big('', "WORLD'S BIGGEST", None, CYAN, WHT, '', None, 76), (480, 120), k=st / .1, col=CYAN, top=10)
    HC = (-.3, 0, .2)
    c = ccu(HC, k, .3, y=2.7, ty=.05); S = OFC(c, lt, 'wall', sign='usa')
    guy(S, 'hiro', HC, .15, P=ST(pz(armR=(.9, .3, 1.5), handR='open', armL=(.9, .3, 1.5), handL='open', head=(.1, 0, 0), shrug=.9), st), expr='shock', eyes='wide', mouth=.5)
    img = ofcd(S, dof=(2.6, .05))
    return holo(img, S, (HC[0], 4.1, HC[2]), pan_big('', 'TINY OFFICE?!', None, RED, RED, '', None, 90), (440, 130), k=st / .08, col=RED, top=10)

# s07 Cards will never make you huge.
PO = (-.9, 0, -.2)
@shot('s07')
def s07(u, lt, Tn):
    k = cl(lt / max(Tn, .1))
    c = ccu(PO, k, .3, y=2.7, ty=.05); S = OFC(c, lt, 'wall')
    P = I.reach('hiro', PO, .2, pz(handR='grab', armL=(.9, .3, 1.5), handL='fist', head=(.05, .2, .1)), 'r', (PO[0] + .4, 1.95, PO[2] + .45))
    h = guy(S, 'hiro', PO, .2, P=P, expr='think', talk=True); card(S, hand(h, 'r', (0, .18, .07)), None, 1.3, 1)
    img = ofcd(S, dof=(2.6, .05))
    return holo(img, S, (PO[0], 4.1, PO[2]), pan_big('', 'THINK BIGGER', None, YEL, YEL, '', None, 90), (440, 130), k=lt / .08, col=YEL, top=10)

# s08 So Nintendo tries everything. A taxi company. Instant rice. A vacuum cleaner.
@shot('s08')
def s08(u, lt, Tn):
    t1 = Wd('s08', 'taxi', 1.3) - .25; t2 = Wd('s08', 'instant', 2.4) - .1; t3 = Wd('s08', 'vacuum', 3.3) - .2
    i, st, sd = sub(lt, [0, t1, t2, t3]); k = st / sd
    if i == 0:
        c = ccu(PO, k, .3, y=2.7, ty=.05); S = OFC(c, lt, 'wall')
        guy(S, 'hiro', PO, .2, P=ST(pz(armR=(2.6, .5, .5), armL=(2.6, .5, .5), handR='fist', handL='fist', head=(-.2, 0, 0)), st), expr='excited', mouth=.6)
        img = ofcd(S, dof=(2.6, .05))
        return holo(img, S, (PO[0], 4.1, PO[2]), pan_big('', 'EVERYTHING!', None, YEL, YEL, '', None, 100), (420, 130), k=st / .08, col=YEL, top=10)
    if i == 1:
        PT = (-1.55, 0, -.5)
        c = cam(k, ((-2.6, 2.8, 4.4), (-1.0, 2.35, -1.4), 48), ((-2.0, 2.7, 4.1), (-.8, 2.35, -1.4), 48), pb=1.0); S = ROAD26(c, lt)
        guy(S, 'hiro', PT, .6, P=ST(pz(armR=(2.2, .5, .9), handR='point', head=(-.1, .3, 0)), st), expr='excited', talk=True)
        img = done(S, CS.road_ground(), (3.2, .04))
        return holo(img, S, (-1.0, 3.8, -1.6), pan_big('', 'TAXIS', None, YEL, YEL, '', None, 110), (340, 130), k=st / .08, col=YEL, top=10)
    if i == 2:
        B2 = (-.95, 0, -1.2)
        c = ccu(B2, k, .3, y=2.6, ty=.0); S = KIT(c, lt)
        P = I.reach('hiro', B2, .2, pz(handR='grab', armL=(1.2, .5, 1.5), handL='point', head=(-.1, -.1, 0)), 'r', (B2[0] + .38, 1.9, B2[2] + .45))
        h = guy(S, 'hiro', B2, .2, P=P, expr='happy', talk=True)
        a = hand(h, 'r', (0, .1, .07)); bowl(S, (a[0], a[1] - .02, a[2] + .05), .9, 0.0, soup=False, noodles='#f8f6ee', steam=False, col='#2a5ab8')
        img = kid(S, (2.6, .05))
        return holo(img, S, (B2[0], 4.0, B2[2]), pan_big('', 'INSTANT RICE', None, CYAN, WHT, '', None, 86), (440, 120), k=st / .08, col=CYAN, top=10)
    HC = (.3, 0, .2); VP = (HC[0] + .85, 0, HC[2] + .55)
    c = cam(k, ((.75, 2.6, 5.4), (.75, 1.95, .3), 52), ((.7, 2.55, 4.9), (.7, 1.95, .3), 50), pb=1.0); S = OFC(c, lt, 'wall')
    P = I.reach('hiro', HC, -.1, pz(handR='grab', armL=(.5, .3, .8), head=(.25, -.15, 0)), 'r', (HC[0] + .6, 1.2, HC[2] + .5))
    h = guy(S, 'hiro', HC, -.1, P=P, expr='excited', talk=True)
    vacuum(S, VP, 1.0)
    S.rs.cap(V(VP[0] - .2, .38, VP[2]), V(*hand(h, 'r', (0, 0, .04))), .035, M('#3a3a40', .4))
    img = ofcd(S, dof=(3.6, .05))
    return holo(img, S, (HC[0] + .4, 3.0, HC[2]), pan_big('', 'VACUUM', None, YEL, YEL, '', None, 110), (380, 130), k=st / .08, col=YEL, top=10)

# s09 Taxis? Failed. Rice? Failed. Vacuum? Sucked.
@shot('s09')
def s09(u, lt, Tn):
    k = cl(lt / max(Tn, .1))
    c = ccu(PO, .3 + .7 * k, .3, y=2.7, ty=.05); S = OFC(c, lt, 'wall', expo=.95)
    guy(S, 'hiro', PO, .2, P=ST(pz(armR=(.5, .5, .3), armL=(.5, .5, .3), handR='open', handL='open', head=(.15, 0, 0), shrug=.9), lt), expr='sad', mouth=.3)
    img = ofcd(S, dof=(2.6, .05))
    tf1 = Wd('s09', 'failed', .5); tr = Wd('s09', 'rice', 1.0); tf2 = Wd('s09', 'failed', 1.4, 1); tv = Wd('s09', 'vacuum', 1.9); ts = Wd('s09', 'sucked', 2.3)
    if lt < tr - .05: return hooktext(img, [('TAXIS?', WHT), ('FAILED.', RED)] if lt > tf1 - .05 else [('TAXIS?', WHT)], lt, y=.11, settle=True)
    if lt < tv - .05: return hooktext(img, [('RICE?', WHT), ('FAILED.', RED)] if lt > tf2 - .05 else [('RICE?', WHT)], lt - tr, y=.11, settle=True)
    return hooktext(img, [('VACUUM?', WHT), ('SUCKED.', RED)] if lt > ts - .05 else [('VACUUM?', WHT)], lt - tv, y=.11, settle=True)

# s10 The stock crashes from nine hundred yen... to sixty.
@shot('s10')
def s10(u, lt, Tn):
    t1 = Wd('s10', 'to', 1.8) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((2.2, 4.8, -.2), (2.6, 4.85, -4.1), 40), ((2.4, 4.85, -1.0), (2.6, 4.85, -4.1), 38), pb=1.0); S = OFC(c, lt, 'crash')
        img = ofcd(S)
        return holo(img, S, (2.6, 5.95, -4.0), pan_big('', '900 YEN', None, WHT, WHT, '', None, 100), (380, 130), k=st / .08, col=CYAN, top=10, beam_=False)
    c = ccu(PO, k, .3, y=2.7, ty=.05); S = OFC(c, lt, 'crash', shake=.4 * max(0, 1 - st * 2))
    guy(S, 'hiro', PO, .2, P=ST(pz(armR=(.9, .3, 1.5), handR='open', armL=(.9, .3, 1.5), handL='open', head=(.1, 0, 0), shrug=.9), st), expr='shock', eyes='wide', mouth=.6)
    img = ofcd(S, dof=(2.6, .05))
    return holo(img, S, (PO[0], 4.1, PO[2]), pan_big('', '60 YEN', None, RED, RED, '', None, 120), (360, 130), k=st / .06, col=RED, top=10)

# s11 Nintendo is almost dead.
@shot('s11')
def s11(u, lt, Tn):
    k = cl(lt / max(Tn, .1))
    c = cam(k, ((.3, 2.2, 3.6), (0, 1.65, -.2), 46), ((.1, 2.1, 3.1), (0, 1.6, -.2), 44), pb=1.0); S = OFC(c, lt, 'crash', expo=.9)
    guy(S, 'hiro', (0, 0, -.2), 0.0, P=dict(I.kneel_sad(lt), armL=(2.1, -.1, 2.6), armR=(2.1, -.1, 2.6)), expr='sad', mouth=.3)
    img = ofcd(S, dof=(3.2, .05))
    return holo(img, S, (0, 3.2, -.2), pan_big('', 'ALMOST DEAD', None, RED, RED, '', None, 96), (440, 130), k=lt / .08, col=RED, top=10)

# s12 Then Hiroshi walks through his card factory and spots an engineer playing with a homemade toy: an arm that stretches out and grabs things.
YK = (.0, 0, -.9)
def YHOLD(lt):
    P = pz(handR='grab', armL=(.5, .3, .8), handL='open', head=(.1, -.05, 0), lean=(.05, 0.))
    return I.reach('yok', YK, 0.0, P, 'r', (YK[0] + .35, 1.75, YK[2] + .35))
@shot('s12')
def s12(u, lt, Tn):
    t1 = Wd('s12', 'spots', 1.6) - .1; t2 = Wd('s12', 'an', 3.6, 1) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = two(k, 7.6, 0, 2.6, 46, -.4, 0); S = FAC(c, lt)
        P = I.walk(st, 0, sd, (-1.6, 0, -.3), (-.4, 0, -.4), yaw_end=.3)
        guy(S, 'hiro', P[0], P[1], P=P[2], expr='think')
        img = facd(S)
        return holo(img, S, (0, 4.5, -.4), pan_big('', 'CARD FACTORY', None, CYAN, WHT, '', None, 84), (440, 120), k=st / .1, col=CYAN, top=10)
    kk = k if i == 1 else .4 + .6 * k; c = cam(kk, ((.75, 2.35, 3.3), (.7, 1.85, -.9), 50), ((.75, 2.3, 2.8), (.7, 1.85, -.9), 48), pb=1.0); S = FAC(c, lt)
    h = guy(S, 'yok', YK, 0.0, P=YHOLD(lt), expr='laugh' if i == 1 else 'excited', talk=(i == 2))
    ext = 0.15 if i == 1 else cl(.15 + .85 * (.5 - .5 * math.cos(st * 3.0)))
    tip = ultrahand(S, h, 'r', ext)
    if i == 2: S.rs.ell(V(tip[0], tip[1], tip[2]), V(.06, .06, .06), M('#2a8ae0', .5))
    img = facd(S, dof=(2.4, .05))
    if i == 1: return holo(img, S, (.6, 3.6, YK[2]), pan_big('', 'A TOY?', None, YEL, YEL, '', None, 110), (360, 130), k=st / .08, col=YEL, top=10)
    return holo(img, S, (.6, 3.6, YK[2]), pan_big('', 'STRETCH + GRAB', None, YEL, WHT, '', None, 80), (480, 120), k=st / .1, col=YEL, top=10)

# s13 Hiroshi says: "Make it a product. For Christmas."
@shot('s13')
def s13(u, lt, Tn):
    t1 = Wd('s13', 'for', 1.3) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    c = two(k, 6.4, 0, 2.6, 42, -.4, 0); S = FAC(c, lt)
    Ph = I.reach('hiro', (-.8, 0, -.4), .6, pz(handR='point', armL=(.5, .3, .8), head=(-.05, .2, 0)), 'r', (-.25, 1.85, -.1))
    guy(S, 'hiro', (-.8, 0, -.4), .6, P=Ph, expr='excited', talk=True)
    P = I.reach('yok', (.8, 0, -.4), -.6, pz(handL='grab', armR=(.5, .3, .8), head=(-.05, -.2, 0)), 'l', (.45, 1.6, -.05))
    h = guy(S, 'yok', (.8, 0, -.4), -.6, P=P, expr='shock' if i == 0 else 'laugh', eyes='wide', mouth=(.15 if i == 0 else .5))
    ultrahand(S, h, 'l', .35, -1)
    img = facd(S)
    w = 'MAKE IT A PRODUCT' if i == 0 else 'FOR CHRISTMAS!'
    return holo(img, S, (0, 4.4, -.4), pan_big('', w, None, YEL, WHT if i == 0 else YEL, '', None, 74 if i == 0 else 90), (480, 130), k=st / .08, col=YEL, top=10)

# s14 The Ultra Hand sells hundreds of thousands. And that engineer, Gunpei Yokoi, later helps create the Game Boy.
@shot('s14')
def s14(u, lt, Tn):
    t1 = Wd('s14', 'and', 2.4) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = two(k, 8.6, 0, 2.5, 46, -.5, 0); S = FAC(c, lt)
        for nm, pp, yy, P in I.group_jump(['hiro', 'yok'], (0, 0, -.5), st, .1, gap=2.2, h=.7):
            guy(S, nm, pp, yy, P=P, expr='laugh')
        I.money_burst(S, (0, 0, -2.2), st, .2, 60)
        img = facd(S)
        return holo(img, S, (0, 4.4, -.5), pan_big('', 'ULTRA HAND HIT', None, GRN, GRN, '', None, 84), (460, 130), k=st / .08, col=GRN, top=10)
    YC = (.3, 0, .2)
    c = ccu(YC, k, -.3, y=2.6, ty=.0); S = FAC(c, lt)
    P = I.reach('yok', YC, -.1, pz(handR='grab', armL=(1.2, .5, 1.5), handL='point', head=(-.1, -.1, 0)), 'r', (YC[0] + .35, 2.0, YC[2] + .45))
    h = guy(S, 'yok', YC, -.1, P=P, expr='excited', talk=True); handheld(S, h, 'r', 1.4)
    img = facd(S, dof=(2.6, .05))
    img = sparkle(img, S, (YC[0] + .35, 2.3, YC[2] + .45), st, 8)
    w = 'GUNPEI YOKOI' if lt < Wd('s14', 'game', 4.6) - .05 else 'GAME BOY'
    return holo(img, S, (YC[0] - .2, 4.0, YC[2]), pan_big('', w, None, YEL, YEL, '', None, 100 if w == 'GAME BOY' else 80), (440, 130), k=st / .08, col=YEL, top=10)

# s15 Today, Nintendo has sold hundreds of millions of consoles.
@shot('s15')
def s15(u, lt, Tn):
    k = cl(lt / max(Tn, .1))
    c = cam(k, ((.3, 2.3, 5.0), (0, 1.9, -.4), 50), ((.1, 2.2, 4.2), (0, 1.95, -.4), 48), pb=1.0); S = KN24(c, lt)
    for nm, pp in (('tb', (-.6, 0, -.4)), ('tr', (.65, 0, -.5))):
        P = PADP(nm, pp, 0.0, .04 * math.sin(lt * 7 + pp[0]))
        h = guy(S, nm, pp, 0.0, P=P, expr='laugh', mouth=.5); pad(S, h)
    I.confetti(S, (0, 0, -2.3), lt, .1, 60)
    img = kn24d(S, dof=(3.4, .05))
    return holo(img, S, (0, 4.15, -.4), pan_big('', 'HUNDREDS OF MILLIONS', None, GRN, GRN, '', None, 64), (520, 120), k=lt / .1, col=GRN, top=10)

# s16 Not bad for a company that failed at taxis, rice and vacuums... because Nintendo started by selling... -> LOOP to frame 0
@shot('s16')
def s16(u, lt, Tn):
    kk = cl(lt / Tn)
    c = cam(kk, ((.05, 2.68, 4.4), (.05, 2.38, -2.4), 47), ((-.05, 2.6, 3.8), (.05, 2.4, -2.4), 46), pb=1.0)
    return hook_shot(lt - Tn, 0.0, hook=(lt > Tn - 1.7), c=c, tl=0.0)
