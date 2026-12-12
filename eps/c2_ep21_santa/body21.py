# ================================================================== ep21 Santa's colour (v5): cast, props, sets, shots
def _santa(top, hatcol, h=1.0, w=1.12, belly=1.3, seed=2101, pattern=None, pcol=None, pants='#2a2a30', hat='beanie'):
    d = dict(skin='#f0c4a4', hair='#f4f4f6', top=top, pants=pants, shoes='#1a1412', glasses=False, hairstyle='slick', beard='full', bcol='#f6f6f8',
             trim='#ffffff', h=h, w=w, jaw=1.08, belly=belly, seed=seed)
    if hat: d.update(hat=hat, hatcol=hatcol, pomcol='#ffffff')
    if pattern: d.update(pattern=pattern, pcol=pcol)
    return d
PM.CAST.update({
 'sgreen':  _santa('#2e8a4a', '#2e8a4a', seed=2101),
 'sred':    _santa('#d8202a', '#d8202a', seed=2102, belly=1.45, w=1.18),
 'sblue':   _santa('#2a5ad8', '#2a5ad8', seed=2103, w=.86, belly=1.0, h=1.04),
 'sbrown':  _santa('#8a5a32', '#8a5a32', seed=2104),
 'selfy':   _santa('#2e8a4a', '#d8202a', seed=2105, h=.55, w=.8, belly=1.1),
 'sflag':   _santa('#1e3a8a', '#d8202a', seed=2106, pattern='stripes', pcol='#ffffff', pants='#d8202a'),
 'nicholas': dict(skin='#d8a888', hair='#d8d8dc', top='#b8182a', pants='#b8182a', shoes='#2a1a12', glasses=False, hairstyle='slick', beard='full', bcol='#e0e0e4',
                  trim='#f0d070', hat='crown', hatcol='#f0d070', pomcol='#f0d070', h=1.0, w=1.0, jaw=1.04, seed=2107),
 'printer': dict(skin='#e8bc98', hair='#3a2a20', top='#e8e0d0', pants='#3a3028', shoes='#2a1a12', glasses=True, hairstyle='slick', beard=None, tuck=True, pattern='stripes', pcol='#c8c0b0', h=1.0, w=1.04, jaw=1.04, seed=2108),
 'painter': dict(skin='#e8bc98', hair='#4a3020', top='#e8e4dc', pants='#2a2a34', shoes='#141418', glasses=False, hairstyle='wavy', beard=None, detail='crew', h=1.0, w=1.0, jaw=1.04, seed=2109),
 'grocer':  dict(skin='#e0b490', hair='#3a3a3e', top='#e8e4d8', pants='#3a3428', shoes='#2a2018', glasses=True, hairstyle='slick', beard=None, detail='crew', h=.97, w=1.08, jaw=1.06, belly=1.15, seed=1905),
 'kidnow':  dict(skin='#c89070', hair='#1a1410', top='#ff7a1a', pants='#2a3a6a', shoes='#e8e8ea', glasses=False, hairstyle='curly', beard=None, detail='hoodie', h=.8, w=.86, jaw=.88, seed=710),
 'kidnow2': dict(skin='#f0c8a4', hair='#5a3a1e', top='#3aa0e8', pants='#3a3a44', shoes='#d8282a', glasses=False, hairstyle='long', beard=None, detail='hoodie', h=.78, w=.84, jaw=.86, seed=711),
})
PH.update(sgreen=.3, sred=1.1, sblue=2.2, sbrown=.8, selfy=1.7, sflag=.5, nicholas=1.9, printer=.6, painter=2.4)

# ---------------- textures
def _santaface(d, cx, cy, s, coat=(214, 32, 42)):
    d.ellipse((cx - 60 * s, cy - 40 * s, cx + 60 * s, cy + 70 * s), fill=(240, 196, 164))
    d.polygon([(cx - 70 * s, cy - 20 * s), (cx + 70 * s, cy - 20 * s), (cx + 40 * s, cy - 120 * s), (cx + 90 * s, cy - 90 * s)], fill=coat)
    d.ellipse((cx + 75 * s, cy - 105 * s, cx + 105 * s, cy - 75 * s), fill=(255, 255, 255))
    d.rectangle((cx - 72 * s, cy - 32 * s, cx + 72 * s, cy - 12 * s), fill=(255, 255, 255))
    d.ellipse((cx - 75 * s, cy + 20 * s, cx + 75 * s, cy + 150 * s), fill=(250, 250, 252))
    d.ellipse((cx - 30 * s, cy + 5 * s, cx - 14 * s, cy + 21 * s), fill=(30, 30, 40)); d.ellipse((cx + 14 * s, cy + 5 * s, cx + 30 * s, cy + 21 * s), fill=(30, 30, 40))
    d.ellipse((cx - 12 * s, cy + 22 * s, cx + 12 * s, cy + 44 * s), fill=(230, 120, 110))
    d.ellipse((cx - 40 * s, cy + 44 * s, cx + 40 * s, cy + 70 * s), fill=(255, 255, 255))
def _tex21(kind):
    if kind in ('cover', 'cover2'):
        W_, H_ = 400, 540; im = Image.new('RGB', (W_, H_), (250, 236, 200) if kind == 'cover' else (200, 230, 250)); d = ImageDraw.Draw(im)
        d.text((W_ / 2, 50), 'MAGAZINE', font=fnt(56, 'black'), fill=(40, 40, 60), anchor='mm')
        _santaface(d, W_ / 2, 270, 1.4)
        d.text((W_ / 2, 500), 'CHRISTMAS', font=fnt(48, 'black'), fill=(200, 30, 40), anchor='mm'); return im
    if kind == 'canvas':
        W_, H_ = 500, 640; im = Image.new('RGB', (W_, H_), (60, 40, 40)); d = ImageDraw.Draw(im)
        d.rectangle((0, 380, W_, H_), fill=(214, 32, 42)); d.rectangle((0, 450, W_, 490), fill=(30, 20, 20)); d.rectangle((220, 440, 280, 500), fill=(230, 190, 60))
        _santaface(d, W_ / 2, 230, 1.6); return im
    if kind == 'bill':
        W_, H_ = 1280, 720; im = Image.new('RGB', (W_, H_), (214, 32, 42)); d = ImageDraw.Draw(im)
        _santaface(d, 380, 300, 2.4, coat=(255, 255, 255))
        d.text((900, 260), 'MERRY', font=fnt(150, 'black'), fill=(255, 255, 255), anchor='mm')
        d.text((900, 440), 'CHRISTMAS', font=fnt(120, 'black'), fill=(255, 230, 120), anchor='mm'); return im
    if kind == 'flag':
        W_, H_ = 1280, 720; im = Image.new('RGB', (W_, H_), (255, 255, 255)); d = ImageDraw.Draw(im)
        for k in range(13): d.rectangle((0, k * 56, W_, k * 56 + 28), fill=(200, 30, 40))
        d.rectangle((0, 0, 560, 390), fill=(30, 50, 120))
        for a in range(5):
            for b in range(4): d.text((60 + a * 105, 60 + b * 90), '★', font=fnt(60, 'black'), fill=(255, 255, 255), anchor='mm')
        return im
    if kind == 'which':
        W_, H_ = 1280, 720; im = Image.new('RGB', (W_, H_), (250, 244, 230)); d = ImageDraw.Draw(im)
        for j, col in enumerate(((46, 138, 74), (42, 90, 216), (138, 90, 50), (214, 32, 42))):
            _santaface(d, 180 + j * 310, 330, 1.3, coat=col)
        d.text((W_ / 2, 640), 'WHICH SANTA?', font=fnt(90, 'black'), fill=(40, 40, 60), anchor='mm'); return im
    if kind == 'cola':
        W_, H_ = 1280, 720; im = Image.new('RGB', (W_, H_), (214, 20, 30)); d = ImageDraw.Draw(im)
        d.ellipse((840, 30, 960, 150), fill=(255, 210, 60))
        d.text((W_ / 2, 150), 'COCA-', font=fnt(150, 'black'), fill=(255, 255, 255), anchor='mm', stroke_width=6, stroke_fill=(120, 0, 10))
        d.text((W_ / 2, 300), 'COLA', font=fnt(150, 'black'), fill=(255, 255, 255), anchor='mm', stroke_width=6, stroke_fill=(120, 0, 10))
        d.text((W_ / 2, 470), 'SUMMER', font=fnt(100, 'black'), fill=(255, 230, 120), anchor='mm')
        d.text((W_ / 2, 590), 'DRINK', font=fnt(100, 'black'), fill=(255, 230, 120), anchor='mm'); return im
    if kind == 'label':
        im = Image.new('RGB', (400, 200), (214, 20, 30)); d = ImageDraw.Draw(im)
        d.text((200, 100), 'COCA-COLA', font=fnt(76, 'black'), fill=(255, 255, 255), anchor='mm'); return im
    if kind == 'holly':
        im = Image.new('RGB', (900, 200), (30, 90, 50)); d = ImageDraw.Draw(im)
        d.text((450, 100), 'MERRY CHRISTMAS', font=fnt(80, 'black'), fill=(255, 230, 140), anchor='mm'); return im
    return Image.new('RGB', (64, 64), (200, 200, 200))
def tex21(kind): return stimg('ep21_' + kind, lambda: _tex21(kind))
_scr20 = scr
def scr(kind): return tex21(kind) if kind in ('flag', 'which', 'bill', 'cola') else _scr20(kind)

# ---------------- props
def xtree(S, p, s=1.0, t=0.0):
    O = V(*p)
    S.rs.cvx(O, _cyl(.12 * s, .4 * s, 8), M('#5a3a22', .3))
    for k, (r, y, hh) in enumerate(((1.0, .35, 1.1), (.8, 1.05, 1.0), (.55, 1.7, .9))):
        S.rs.cvx(O + V(0, y * s, 0), _cyl(r * s, hh * s, 10, .05 * s), M(('#1e6a3a', '#24784a', '#2a8a52')[k], .2))
    rng = random.Random(4)
    for j in range(16):
        a = rng.uniform(0, 6.28); y = rng.uniform(.5, 2.3); r = (1.0 - (y - .35) / 2.6) * .95
        S.rs.ell(O + V(math.cos(a) * r * s, y * s, math.sin(a) * r * s), V(.07, .07, .07) * s, M(('#d8202a', '#f0c040', '#3a8ad8', '#ffffff')[j % 4], .7, .3 + .2 * math.sin(t * 3 + j)))
    S.rs.ell(O + V(0, 2.65 * s, 0), V(.13, .13, .05) * s, M('#ffd23a', .5, 1.2))
def staff(S, h, side='r'):
    a = np.asarray(hand(h, side, (0, -.02, .05)))
    S.rs.cap(V(a[0], .03, a[2]), V(a[0], a[1] + .75, a[2]), .035, M('#d8b050', .8))
    S.rs.ell(V(a[0] + .08, a[1] + .82, a[2]), V(.1, .1, .04), M('#d8b050', .8))
def redhat(S, h, side='r', col='#d8202a'):
    a = np.asarray(hand(h, side, (0, .06, .08)))
    S.rs.cvx(V(a[0], a[1], a[2]), _cyl(.15, .3, 10, .03), M(col, .2))
    S.rs.cvx(V(a[0], a[1] - .02, a[2]), _cyl(.17, .07, 10), M('#ffffff', .1))
    S.rs.ell(V(a[0], a[1] + .33, a[2]), V(.06, .06, .06), M('#ffffff', .1))
def bottle(S, h, side='r', col='#c8202a', s=1.0):
    a = np.asarray(hand(h, side, (0, -.02, .06))); O = V(a[0], a[1] - .14 * s, a[2])
    S.rs.cvx(O, _cyl(.06 * s, .2 * s, 10, .05 * s), M(col, .8, .05))
    S.rs.cvx(O + V(0, .2 * s, 0), _cyl(.05 * s, .12 * s, 10, .022 * s), M(col, .8, .05))
    S.rs.cvx(O + V(0, .32 * s, 0), _cyl(.024 * s, .02 * s, 8), M('#e8e0c8', .9))
def mag(S, h, kind='cover', side='r', s=1.0):
    a = np.asarray(hand(h, side, (0, .1, .07)))
    stbox(S, (a[0], a[1] + .18 * s, a[2] + .02), (.2 * s, .27 * s, .006), '#ffffff', tex21(kind), em=.12)
def easel(S, p, s=1.0):
    O = V(*p)
    for sx in (-1, 1): S.rs.cap(O + V(sx * .45 * s, 0, .2 * s), O + V(sx * .2 * s, 2.6 * s, 0), .035 * s, M('#8a5a32', .3))
    S.rs.cap(O + V(0, 0, -.4 * s), O + V(0, 2.4 * s, 0), .035 * s, M('#8a5a32', .3))
    sbox(S, tuple(O + V(0, 1.05 * s, .06 * s)), (.5 * s, .03 * s, .08 * s), '#8a5a32', .3)
    stbox(S, tuple(O + V(0, 1.75 * s, .1 * s)), (.48 * s, .62 * s, .02 * s), '#ffffff', tex21('canvas'), em=.1)
def brush(S, h, side='r', tip=None):
    a = np.asarray(hand(h, side, (0, .02, .04))); b = np.asarray(tip) if tip is not None else np.asarray(hand(h, side, (0, .3, .2)))
    S.rs.cap(V(*a), V(*b), .014, M('#c8a070', .3)); S.rs.ell(V(*b), V(.025, .025, .025), M('#d8202a', .5))

# ---------------- sets
def LIV(c, lt, tree=True):
    S = V4.scene_int(c, lt); S.look = dict(V4.LOOK_INT, expo=.9); home50(S, lt, False, 0.0, True, False)
    if tree: xtree(S, (2.6, 0, -2.8), 1.25, lt)
    snc(S, lambda: stbox(S, (-.2, 6.6, -4.14), (1.8, .38, .02), '#ffffff', tex21('holly'), em=.3))
    return S
def CRT(c, lt):
    S = V4.scene_int(c, lt); S.look = dict(V4.LOOK_INT, expo=.95); CH.court(S, lt); return S
def crd(S, dof=None): return done(S, CH.court_ground(), dof)
def WRK(c, lt):
    S = V4.scene_int(c, lt); S.look = dict(V4.LOOK_INT, expo=.92); CH.works(S, lt, 'town', 'press'); return S
def wkd(S, dof=None): return done(S, CH.works_ground(), dof)
def STUDIO(c, lt):
    S = V4.scene_int(c, lt); S.look = dict(V4.LOOK_INT, expo=.92); home50(S, lt, False, 0.0, False, True)
    easel(S, (.9, 0, -1.6), 1.0); return S

# ---------------- hook (frame 0 / loop)
G0 = (-.3, 0, .55)
def GHOLD(lt):
    P = pz(handR='grab', armL=(1.2, .5, 1.5), handL='point', head=(-.12, -.15, .05), shrug=.5, lean=(-.04, 0.))
    return I.reach('sgreen', G0, .15, P, 'r', (G0[0] + .42, 2.4 + .03 * math.sin(lt * 3), G0[2] + .48))
def hook_shot(lt, k, hook=True, c=None, tl=None):
    """FRAME 0 / LOOP: bright Christmas living room (tree, stove, holly sign); Santa in a GREEN suit big in the foreground,
    shocked, holding up a red Santa hat and pointing at it"""
    c = c or cam(k, ((-.05, 2.75, 3.85), (-.1, 2.55, -2.4), 44), ((-.15, 2.7, 3.5), (-.12, 2.57, -2.4), 43), pb=1.0)
    S = LIV(c, lt)
    h = guy(S, 'sgreen', G0, .15, P=GHOLD(lt), expr='shock', mouth=.6, eyes='wide', blink=0.0)
    redhat(S, h, 'r')
    img = hmd(S, dof=(2.6, .05))
    if hook: img = hooktext(img, [('SANTA WAS', WHT), ('GREEN?!', GRN)], lt if tl is None else tl, y=.11, settle=False)
    return img


def colabottle(S, h, side='r', s=1.3):
    bottle(S, h, side, '#5a2a1e', s)
    a = np.asarray(hand(h, side, (0, -.02, .06)))
    stbox(S, (a[0], a[1] - .14 * s + .1 * s, a[2] + .07 * s), (.11 * s, .055 * s, .004), '#ffffff', tex21('label'), em=.15)
C0 = (-.3, 0, .55)
def CHOLD(lt):
    P = pz(handR='grab', armL=(1.2, .5, 1.5), handL='point', head=(-.12, -.15, .05), shrug=.5, lean=(-.04, 0.))
    return I.reach('sred', C0, .15, P, 'r', (C0[0] + .42, 2.35 + .03 * math.sin(lt * 3), C0[2] + .48))
def hook_shot(lt, k, hook=True, c=None, tl=None):
    """FRAME 0 / LOOP: bright Christmas living room; red Santa big in the foreground, shocked-excited,
    holding up a cola bottle with a plain 'COCA-COLA' label and pointing at it"""
    c = c or cam(k, ((-.05, 2.75, 3.85), (-.1, 2.55, -2.4), 44), ((-.15, 2.7, 3.5), (-.12, 2.57, -2.4), 43), pb=1.0)
    S = LIV(c, lt)
    h = guy(S, 'sred', C0, .15, P=CHOLD(lt), expr='shock', mouth=.6, eyes='wide', blink=0.0)
    colabottle(S, h, 'r', 1.5)
    img = hmd(S, dof=(2.6, .05))
    if hook: img = hooktext(img, [('COCA-COLA', RED), ('MADE HIM RED?!', WHT)], lt if tl is None else tl, y=.11, settle=False)
    return img

# ================================================================== s01 Why did Coca-Cola turn Santa red? Seriously.
@shot('s01')
def s01(u, lt, Tn):
    t1 = Wd('s01', 'seriously', 1.8) - .1
    kk = cl(lt / max(Tn, .1))
    if lt < t1: return hook_shot(lt, kk)
    img = hook_shot(lt, kk, hook=False)
    return hooktext(img, [('SERIOUSLY.', YEL)], lt - t1, y=.11, settle=True)

# ================================================================== s02 In the 1920s, Coca-Cola has a problem: people mostly drink it in summer.
GRC = (.95, 0, -.2)
@shot('s02')
def s02(u, lt, Tn):
    t1 = Wd('s02', 'people', 2.2) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((.3, 3.6, 7.6), (.1, 3.4, -2.0), 52), ((.2, 3.4, 6.8), (.1, 3.4, -2.0), 50), pb=1.0); S = STG(c, lt, 'cola', False)
        guy(S, 'grocer', GRC, -.4, P=ST(pz(armR=(2.6, .5, .4), handR='point', armL=(.5, .3, .8), head=(.3, .3, 0)), st), expr='think', talk=True)
        img = stgd(S)
        return datehit(img, '1920s', st - .02, .3, YEL, 1.2)
    c = ccu(GRC, k, -.3, y=2.75, ty=.05); S = STG(c, lt, 'cola', False)
    guy(S, 'grocer', GRC, -.1, P=ST(pz(armR=(.9, .3, 1.5), handR='open', armL=(.9, .3, 1.5), handL='open', head=(.15, 0, 0), shrug=.9), st), expr='sad', talk=True)
    img = stgd(S, dof=(2.6, .05))
    return holo(img, S, (GRC[0], 4.1, GRC[2]), pan_big('', 'SUMMER ONLY', None, YEL, YEL, '', None, 100), (420, 130), k=st / .1, col=YEL, top=10)

# ================================================================== s03 So it needs a winter hero. And it picks... Santa Claus.
@shot('s03')
def s03(u, lt, Tn):
    t1 = Wd('s03', 'santa', 2.4) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = ccu(GRC, k, .3, y=2.75, ty=.05); S = STG(c, lt, 'cola', False)
        guy(S, 'grocer', GRC, -.1, P=ST(pz(armR=(.4, .3, .6), armL=(1.4, .4, 1.3), handL='open', head=(.25, .1, 0)), st), expr='think')
        img = stgd(S, dof=(2.6, .05))
        return holo(img, S, (GRC[0], 4.1, GRC[2]), pan_big('', 'WINTER HERO?', None, CYAN, CYAN, '', None, 96), (420, 130), k=st / .1, col=CYAN, top=10)
    c = two(k, 6.4, 0, 2.7, 44, -.5, 0); S = LIV(c, lt)
    for nm, pp, yy, P in I.group_jump(['sred'], (0, 0, -.5), st, .05, h=.7):
        guy(S, nm, pp, yy, P=P, expr='laugh')
    I.confetti(S, (0, 0, -.5), st, .05)
    img = hmd(S)
    return holo(img, S, (0, 4.6, -.5), pan_big('', 'SANTA!', None, RED, RED, '', None, 120), (320, 130), k=st / .08, col=RED, top=10)

# ================================================================== s04 But here's the twist: back then, Santa wasn't always red.
G0 = (-.3, 0, .55)
@shot('s04')
def s04(u, lt, Tn):
    k = cl(lt / Tn)
    c = cam(k, ((-.05, 2.75, 3.85), (-.1, 2.55, -2.4), 44), ((-.15, 2.7, 3.4), (-.12, 2.57, -2.4), 42), pb=1.0)
    S = LIV(c, lt)
    h = guy(S, 'sgreen', G0, .15, P=GHOLD(lt), expr='shock', mouth=.6, eyes='wide')
    redhat(S, h, 'r')
    img = hmd(S, dof=(2.6, .05))
    t1 = Wd('s04', 'santa', 1.6) - .1
    if lt > t1: return holo(img, S, (G0[0], 4.2, G0[2]), pan_big('', 'NOT ALWAYS RED', None, GRN, GRN, '', None, 90), (460, 130), k=(lt - t1) / .1, col=GRN, top=10)
    return holo(img, S, (G0[0], 4.2, G0[2]), pan_big('', 'TWIST', None, YEL, YEL, '', None, 110), (300, 130), k=lt / .1, col=YEL, top=10)

# ================================================================== s05 It starts with a real man: Saint Nicholas, a bishop in what's now Turkey, in red bishop robes.
NI = (0, 0, -.8)
@shot('s05')
def s05(u, lt, Tn):
    t1 = Wd('s05', 'saint', 1.4) - .1; t2 = Wd('s05', 'in', 3.6, 1) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = cam(k, ((0, 3.6, 6.2), (0, 2.8, -2.0), 50), ((0, 3.4, 5.4), (0, 2.8, -2.0), 48), pb=1.0); S = CRT(c, lt)
        h = guy(S, 'nicholas', NI, 0.0, P=ST(I.reach('nicholas', NI, 0.0, pz(handR='grab', armL=(1.2, .4, 1.4), handL='open', head=(-.1, 0, 0)), 'r', (NI[0] + .45, 1.9, NI[2] + .35)), st), expr='happy')
        staff(S, h, 'r')
        img = crd(S)
        return datehit(img, 'A REAL MAN', st - .02, .3, YEL, 1.2)
    c = ccu(NI, k, .3 if i == 1 else -.3, y=2.7, ty=.05)
    S = CRT(c, lt)
    h = guy(S, 'nicholas', NI, 0.0, P=ST(I.reach('nicholas', NI, 0.0, pz(handR='grab', armL=(1.2, .4, 1.4), handL='open', head=(-.1, .1, 0)), 'r', (NI[0] + .45, 1.9, NI[2] + .35)), st), expr='happy', talk=True)
    staff(S, h, 'r')
    img = crd(S, dof=(2.7, .05))
    word = 'SAINT NICHOLAS' if i == 1 else 'RED ROBES'
    return holo(img, S, (NI[0], 4.1, NI[2]), pan_big('', word, None, YEL if i == 1 else RED, WHT, '', None, 84), (460, 120), k=st / .1, col=YEL if i == 1 else RED, top=10)

# ================================================================== s06 Then England's Father Christmas shows up... in a long green robe with holly.
@shot('s06')
def s06(u, lt, Tn):
    t1 = Wd('s06', 'in', 1.6, 0) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((-.3, 3.2, 5.6), (0, 2.4, -1.2), 46), ((-.2, 3.0, 4.6), (0, 2.4, -1.2), 44), pb=1.0); S = LIV(c, lt)
        guy(S, 'sgreen', (-1.2 + .8 * cl(st / 1.2), 0, -.4), .2, P=pz(armR=(1.8, .9, .3), handR='open', armL=(.5, .3, .8), head=(-.1, -.2, 0)), expr='happy')
        img = hmd(S)
        return datehit(img, 'ENGLAND', st - .02, .3, YEL, 1.2)
    c = ccu((-.2, 0, -.4), k, .3, y=2.7, ty=.05); S = LIV(c, lt)
    guy(S, 'sgreen', (-.2, 0, -.4), .1, P=ST(pz(armR=(2.4, .5, .5), handR='open', armL=(.5, .3, .8), handL='open', head=(-.1, .1, 0)), st), expr='laugh', talk=True)
    img = hmd(S, dof=(2.6, .05))
    return holo(img, S, (-.2, 4.1, -.4), pan_big('', 'GREEN ROBE', None, GRN, GRN, '', None, 100), (420, 130), k=st / .1, col=GRN, top=10)

# ================================================================== s07 In America, Santa is a tiny elf. Then a skinny guy. Green, blue, brown. Total chaos.
@shot('s07')
def s07(u, lt, Tn):
    t1 = Wd('s07', 'then', 1.6) - .1; t2 = Wd('s07', 'green', 2.6) - .1; t3 = Wd('s07', 'total', 3.8) - .1
    i, st, sd = sub(lt, [0, t1, t2, t3]); k = st / sd
    if i == 0:
        c = cam(k, ((.1, 2.4, 3.6), (0, 1.6, -1.0), 46), ((.1, 2.2, 3.0), (0, 1.6, -1.0), 44), pb=1.0); S = LIV(c, lt)
        guy(S, 'selfy', (0, 0, -.6), 0.0, P=ST(pz(armR=(2.6, .5, .4), handR='open', armL=(2.6, .5, .4), handL='open', head=(-.1, .3 * math.sin(lt * 5), 0)), st), expr='laugh')
        img = hmd(S)
        return holo(img, S, (0, 2.6, -.6), pan_big('', 'TINY ELF', None, YEL, YEL, '', None, 100), (360, 120), k=st / .1, col=YEL, top=10)
    if i == 1:
        c = ccu((0, 0, -.6), k, .3, y=2.8, ty=.1); S = LIV(c, lt)
        guy(S, 'sblue', (0, 0, -.6), 0.0, P=ST(pz(armR=(.5, .3, .8), armL=(.5, .3, .8), head=(.1, .2, 0)), st), expr='think')
        img = hmd(S, dof=(2.6, .05))
        return holo(img, S, (0, 4.2, -.6), pan_big('', 'SKINNY', None, CYAN, CYAN, '', None, 110), (320, 130), k=st / .1, col=CYAN, top=10)
    c = cam(k, ((0, 3.5, 9.6), (0, 3.0, -2.0), 52), ((0, 3.3, 8.8), (0, 3.0, -2.0), 50), pb=1.0); S = STG(c, lt, 'which', False)
    if i == 2:
        for j, nm in enumerate(('sgreen', 'sblue', 'sbrown')):
            guy(S, nm, (-1.6 + j * 1.6, 0, .2), 0.0, P=ST(pz(armR=(.6, .3, .9), armL=(.6, .3, .9), head=(0, .2, 0)), st), expr='happy')
        return stgd(S)
    for j, nm in enumerate(('sgreen', 'sblue', 'sbrown')):
        guy(S, nm, (-1.6 + j * 1.6, 0, .2), (-.4, 0, .4)[j], P=ST(pz(armR=(1.4, .4, .7), handR='flat', armL=(1.4, .4, .7), handL='flat', head=(0, .35 * math.sin(lt * 7 + j), 0)), st), expr='angry', talk=True)
    img = stgd(S)
    return holo(img, S, (0, 5.4, .2), pan_big('', 'CHAOS!', None, RED, RED, '', None, 120), (340, 130), k=st / .08, col=RED, top=10)

# ================================================================== s08 During the Civil War, a cartoonist even dresses him in stars and stripes.
@shot('s08')
def s08(u, lt, Tn):
    t1 = Wd('s08', 'a', 1.4) - .1; t2 = Wd('s08', 'stars', 2.9) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i < 2:
        c = cam(k, ((0, 3.6, 6.2), (0, 3.0, -2.0), 50), ((0, 3.4, 5.4), (0, 3.0, -2.0), 48), pb=1.0); S = STG(c, lt, 'flag', False)
        guy(S, 'sflag', (0, 0, -.6), 0.0, P=ST(pz(armR=(2.6, .5, 1.0), handR='fist', armL=(.5, .3, .8), head=(-.1, -.1, 0)), st), expr='happy')
        img = stgd(S)
        return datehit(img, 'CIVIL WAR', st - .02, .3, YEL, 1.2) if i == 0 else img
    c = ccu((0, 0, -.6), k, .3, y=2.75, ty=.1); S = STG(c, lt, 'flag', False)
    guy(S, 'sflag', (0, 0, -.6), 0.0, P=ST(pz(armR=(2.6, .5, 1.0), handR='fist', armL=(.5, .3, .8), handL='open', head=(-.1, .1, 0)), st), expr='laugh', talk=True)
    img = stgd(S, dof=(2.6, .05))
    return holo(img, S, (0, 4.1, -.6), pan_big('', 'STARS + STRIPES', None, CYAN, WHT, '', None, 80), (480, 120), k=st / .1, col=CYAN, top=10)

# ================================================================== s09 Then color printing gets cheap, and magazines start putting a red Santa on their covers.
PR = (1.2, 0, -.5)
@shot('s09')
def s09(u, lt, Tn):
    t1 = Wd('s09', 'magazines', 1.0) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((0, 3.4, 5.6), (0, 2.4, -1.8), 46), ((0, 3.2, 4.8), (0, 2.4, -1.8), 44), pb=1.0); S = WRK(c, lt)
        guy(S, 'printer', (.5, 0, -.5), -.4, P=ST(pz(armR=(1.6, .5, 1.0), handR='open', armL=(.5, .3, .8), head=(.1, -.3, 0)), st), expr='happy', talk=True)
        img = wkd(S)
        return holo(img, S, (0, 4.4, -1.8), pan_big('', 'MAGAZINES', None, YEL, WHT, '', None, 96), (480, 120), k=st / .1, col=YEL, top=10)
    c = ccu(PR, k, -.3, y=2.6, ty=0.0); S = WRK(c, lt)
    P = pz(handR='grab', handL='grab', head=(0, 0, 0))
    P = I.reach('printer', PR, 0.0, P, 'r', (PR[0] + .22, 1.85, PR[2] + .45)); P = I.reach('printer', PR, 0.0, P, 'l', (PR[0] - .22, 1.85, PR[2] + .45))
    h = guy(S, 'printer', PR, 0.0, P=ST(P, st), expr='excited', eyes='wide')
    a = (np.asarray(hand(h, 'r')) + np.asarray(hand(h, 'l'))) / 2
    stbox(S, (a[0], a[1] + .16, a[2] + .07), (.27, .36, .006), '#ffffff', tex21('cover'), em=.12)
    img = wkd(S, dof=(2.6, .05))
    return holo(img, S, (PR[0], 4.0, PR[2]), pan_big('', 'RED SANTA', None, RED, RED, '', None, 100), (400, 120), k=st / .1, col=RED, top=10)

# ================================================================== s10 Even a soda brand, White Rock, sells drinks with a red Santa.
@shot('s10')
def s10(u, lt, Tn):
    t1 = Wd('s10', 'sells', 1.6) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    SP = (-.3, 0, -.4)
    c = ccu(SP, k, .3 if i == 0 else -.3, y=2.75, ty=.05)
    S = LIV(c, lt)
    P = I.reach('sred', SP, .1, pz(handR='grab', armL=(1.2, .5, 1.5), handL='point', head=(-.1, -.15, 0)), 'r', (SP[0] + .42, 2.3, SP[2] + .45))
    h = guy(S, 'sred', SP, .1, P=ST(P, st), expr='laugh' if i else 'happy', talk=True)
    bottle(S, h, 'r', '#e8f4f8', 1.3)
    img = hmd(S, dof=(2.6, .05))
    return holo(img, S, (SP[0], 4.1, SP[2]), pan_big('', 'SODA SANTA' if i == 0 else 'WHITE ROCK', None, CYAN, WHT, '', None, 96), (420, 120), k=st / .1, col=CYAN, top=10)

# ================================================================== s11 And in 1931, Coca-Cola hires the painter Haddon Sundblom.
PT = (-.8, 0, -1.2)
@shot('s11')
def s11(u, lt, Tn):
    t1 = Wd('s11', 'hires', 1.8) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((-.1, 3.4, 6.0), (.05, 2.6, -1.6), 48), ((-.1, 3.2, 5.2), (.05, 2.6, -1.6), 46), pb=1.0); S = STUDIO(c, lt)
        tip = (.75, 1.75 + .1 * math.sin(lt * 4), -1.5)
        P = I.reach('painter', PT, .6, pz(handR='grab', armL=(.5, .3, .8), head=(.2, -.5, 0)), 'r', (tip[0] - .25, tip[1] - .1, tip[2] + .1))
        h = guy(S, 'painter', PT, .6, P=P, expr='happy')
        brush(S, h, 'r', tip)
        img = hmd(S)
        return datehit(img, '1931', st - .02, .3, YEL, 1.3)
    c = ccu(PT, k, -.35, y=2.7, ty=.05); S = STUDIO(c, lt)
    guy(S, 'painter', PT, .1, P=ST(pz(armR=(1.0, .4, 1.6), handR='open', armL=(.4, .3, .6), handL='open', head=(-.1, .1, 0)), st), expr='excited', talk=True)
    img = hmd(S, dof=(2.6, .05))
    return holo(img, S, (PT[0], 4.1, PT[2]), pan_big('', 'SUNDBLOM', None, YEL, YEL, '', None, 100), (400, 120), k=st / .1, col=YEL, top=10)

# ================================================================== s12 His Santa is big, jolly, chubby... red and white. Just like the bottle.
SR = (-.6, 0, -.3)
@shot('s12')
def s12(u, lt, Tn):
    t1 = Wd('s12', 'red', 1.6) - .1; t2 = Wd('s12', 'just', 2.8) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:   # waouh: camera flies around the easel onto the painted Santa
        c = cam(k, ((2.6, 2.6, .6), (.9, 1.8, -1.5), 46), ((1.1, 2.0, -.3), (.9, 1.8, -1.5), 40), pb=1.0); S = STUDIO(c, lt)
        img = hmd(S, dof=(1.3, .05))
        return holo(img, S, (.9, 2.9, -1.5), pan_big('', 'JOLLY + CHUBBY', None, YEL, WHT, '', None, 80), (460, 120), k=st / .1, col=YEL, top=10)
    c = ccu(SR, k, .3, y=2.75, ty=.05); S = STUDIO(c, lt)
    P = pz(armR=(2.4, .6, .6), handR='open', armL=(2.4, .6, .6), handL='open', head=(-.1, 0, .1)) if i == 1 else \
        I.reach('sred', SR, .1, pz(handR='grab', armL=(1.2, .5, 1.5), handL='point', head=(-.1, -.15, 0)), 'r', (SR[0] + .42, 2.3, SR[2] + .45))
    h = guy(S, 'sred', SR, .1, P=ST(P, st), expr='laugh')
    if i == 2: bottle(S, h, 'r', '#c8202a', 1.3)
    img = hmd(S, dof=(2.6, .05))
    return holo(img, S, (SR[0], 4.2, SR[2]), pan_big('', 'RED + WHITE' if i == 1 else 'LIKE THE BOTTLE', None, RED, WHT, '', None, 90), (440, 120), k=st / .1, col=RED, top=10)

# ================================================================== s13 Coca-Cola puts him everywhere, every Christmas, for thirty-three years.
@shot('s13')
def s13(u, lt, Tn):
    t1 = Wd('s13', 'for', 2.4) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    c = cam(k, ((.3, 3.8, 8.0), (.1, 3.8, -2.0), 60), ((.2, 3.6, 7.0), (.1, 3.8, -2.0), 58), pb=1.0); S = STG(c, lt, 'bill', False)
    guy(S, 'sred', (0, 0, -.6), 0.0, P=ST(pz(armR=(2.6, .6, .5), handR='open', armL=(2.6, .6, .5), handL='open', head=(-.1, 0, 0)), st), expr='laugh')
    I.confetti(S, (0, 0, -.6), lt, .1)
    img = stgd(S)
    if i == 1: return holo(img, S, (0, 4.6, -.6), pan_big('', '33 YEARS', None, YEL, YEL, '', None, 110), (360, 130), k=st / .1, col=YEL, top=10)
    return img

# ================================================================== s14 Billboards, magazines, shop windows. The whole world sees the same Santa.
@shot('s14')
def s14(u, lt, Tn):
    t1 = Wd('s14', 'whole', .5) - .1; t2 = Wd('s14', 'same', 1.3) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = cam(k, ((0, 3.4, 6.4), (0, 4.2, -2.0), 52), ((0, 3.3, 5.8), (0, 4.4, -2.0), 50), pb=1.0); S = STG(c, lt, 'bill', False)
        guy(S, 'kidnow', (-1.0, 0, -.2), .2, P=ST(pz(armR=(2.6, .5, .4), handR='point', armL=(.5, .3, .8), head=(.3, .3, 0)), st), expr='excited')
        return stgd(S)
    if i == 1:
        c = ccu((0, 0, -.4), k, .3, y=2.45, ty=-.05, d0=2.5, d1=2.2); S = LIV(c, lt)
        P = I.reach('kidnow2', (0, 0, -.4), 0.0, pz(handR='grab', handL='open', armL=(1.0, .4, 1.4), head=(.1, .2, 0)), 'r', (.45, 1.5, .1))
        h = guy(S, 'kidnow2', (0, 0, -.4), 0.0, P=ST(P, st), expr='laugh')
        mag(S, h, 'cover2', 'r', .85)
        return hmd(S, dof=(2.3, .05))
    c = two(k, 9.0, 0, 2.6, 46, -.5, 0); S = LIV(c, lt)
    for nm, pp, yy, P in I.group_jump(['kidnow', 'sred', 'kidnow2'], (0, 0, -.5), st, .15, gap=1.3):
        guy(S, nm, pp, yy, P=P, expr='laugh')
    img = hmd(S)
    return holo(img, S, (0, 5.6, -.5), pan_big('', 'SAME SANTA', None, RED, RED, '', None, 100), (420, 130), k=st / .1, col=RED, top=10)

# ================================================================== s15 So no, Coca-Cola didn't invent the red Santa. It just made sure nobody ever forgot him.
@shot('s15')
def s15(u, lt, Tn):
    t1 = Wd('s15', 'it', 2.4) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    SP = (-.2, 0, -.4)
    if i == 0:
        c = ccu(SP, k, .3, y=2.75, ty=.05); S = LIV(c, lt)
        guy(S, 'sred', SP, .1, P=ST(pz(armR=(.9, .3, 1.5), handR='open', armL=(.9, .3, 1.5), handL='open', head=(.15, .25 * math.sin(lt * 6), 0), shrug=.9), st), expr='smug', talk=True)
        img = hmd(S, dof=(2.6, .05))
        return holo(img, S, (SP[0], 4.2, SP[2]), pan_big('', 'NOT INVENTED', None, RED, WHT, '', None, 90), (440, 120), k=st / .1, col=RED, top=10)
    c = two(k, 6.4, 0, 2.7, 42, -.5, 0); S = LIV(c, lt)
    for nm, pp, yy, P in I.shoulders(['sgreen', 'sred'], (0, 0, -.5), st, 0.0, gap=1.25):
        guy(S, nm, pp, yy, P=P, expr='laugh')
    img = hmd(S)
    return holo(img, S, (0, 4.6, -.5), pan_big('', 'NEVER FORGOT', None, YEL, YEL, '', None, 96), (420, 130), k=st / .1, col=YEL, top=10)

# ================================================================== s16 And to think, once upon a time... -> LOOP to frame 0
@shot('s16')
def s16(u, lt, Tn):
    kk = cl(lt / Tn)
    c = cam(kk, ((.1, 2.82, 4.3), (-.05, 2.53, -2.4), 45), ((-.05, 2.75, 3.85), (-.1, 2.55, -2.4), 44), pb=1.0)
    return hook_shot(lt - Tn, 0.0, hook=(Tn - lt < .55), c=c, tl=0.0)
