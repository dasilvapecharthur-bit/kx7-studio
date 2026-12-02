# ================================================================== ep10 Chocolate: wrappers + helpers
PH.update(grinder=.3, trader=1.2, buyer=2.1, monte=.7, conq=1.9, king=2.6, duchess=.5, vanh=1.4, fry=2.2, peter=.9, nestle=2.8, lindt=1.6,
          kidc1=.2, kidc2=1.5, seller=2.4, kofi=.8, ama=1.9)
BRN = (200, 130, 70)
def AZ(c, lt, shake=0.0, **kw):
    S = V4.scene_out(c, lt, shake); C.aztec(S, lt, **kw); return S
def azd(S, dof=None): return done(S, C.aztec_ground(), dof)
def CT(c, lt, shake=0.0):
    S = V4.scene_int(c, lt, shake); C.court(S, lt); return S
def ctd(S, dof=None): return done(S, C.court_ground(), dof)
def WK(c, lt, shake=0.0, view='town', mode='press'):
    S = V4.scene_int(c, lt, shake); C.works(S, lt, view, mode); return S
def wkd(S, dof=None): return done(S, C.works_ground(), dof)
def AL(c, lt, shake=0.0):
    S = V3.scene_v3(c, V3.ALPINE, shake=shake, lt=lt); V3.alpine(S, lt); return S
def ald(S, dof=None): return done(S, V3.alpine_ground(), dof)
def SP(c, lt, shake=0.0):
    S = V4.scene_int(c, lt, shake); C.shop(S, lt); return S
def spd(S, dof=None): return done(S, C.shop_ground(), dof)
def FM(c, lt, shake=0.0):
    S = V4.scene_out(c, lt, shake); C.farm(S, lt); return S
def fmd(S, dof=None): return done(S, C.farm_ground(), dof)
def hand(h, side='r', off=(0, 0, 0)):
    return tuple(np.asarray(h['hand_' + side], np.float32) + h['R_' + side] @ V(*off))
def beans_in(S, h, side='r', n=4):
    p = hand(h, side, (0, .02, .06))
    for j in range(n): C.bean(S, (p[0] + (j % 2) * .07 - .03, p[1] + .02 + (j // 2) * .04, p[2] + .03), 1.1, Ry(j))
def goblet_in(S, h, side='r', s=1.3):
    p = hand(h, side, (0, -.02, .06)); C.goblet(S, (p[0], p[1] - .12, p[2]), s)
def bar_in(S, h, side='r', s=1.5, wrap='#8a1a2a', open_=.5):
    p = hand(h, side, (0, .05, .08)); C.bar(S, p, s, h['R_' + side] @ Rx(PI / 2) @ Rz(PI / 2), wrap, '#f4e4b0', open_)
def pod_in(S, h, side='r'):
    p = hand(h, side, (0, .1, .08)); C.pod(S, p, 1.3, '#e8a030', h['R_' + side])
def cupfoam_in(S, h, side='r'):
    p = hand(h, side, (0, -.02, .07)); C.clay_pot(S, (p[0], p[1] - .2, p[2]), .55)
def ST(P, st): return padd(P, I.settle(st, 0))

# ================================================================== s00 title
@shot('s00')
def s00(u, lt, Tn):
    c = cam(u, ((.6, 3.0, 7.8), (0, 2.6, 0), 40), ((-.3, 2.8, 6.4), (0, 2.6, 0), 36), pb=1.0)
    S = AZ(c, lt)
    T2 = TITLE_T[2]; T3 = TITLE_T[3]
    h = guy(S, 'monte', (-.8, 0, .5), .3, P=A(lt, [(0, pz(armR=(1.3, .1, .9), handR='grab')), (T2, pz(armR=(2.4, .2, .6), handR='grab', armL=(1.2, .5, 1.4), handL='open'))]), expr='excited' if lt > T2 else 'happy')
    goblet_in(S, h)
    h2 = guy(S, 'trader', (1.0, 0, .4), -.3, P=A(lt, [(0, REST), (T3, pz(armR=(1.6, .1, .8), handR='grab', armL=(1.6, -.1, .8), handL='grab'))]), expr='shock' if lt > T3 else 'happy')
    beans_in(S, h2, 'r', 4)
    img = azd(S)
    img = (img.astype(np.float32) * .42).astype(np.uint8)
    pil = Image.fromarray(img).convert('RGBA')
    lay = Image.new('RGBA', pil.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    spec = [('HOW', WHT, 104, 470), ('WAS', WHT, 104, 590), ('CHOCOLATE', BRN, 112, 720), ('CREATED?', WHT, 96, 860)]
    shake = 0.0; fl = 0.0; chroma = 0.0
    for i, (txt, col, sz, y) in enumerate(spec):
        t0 = TITLE_T[i]
        if lt < t0 - .02: continue
        k = (lt - t0 + .02) / .16
        s = 2.6 - 1.6 * back(min(k, 1), 2.4) if k < 1 else 1.0 + .015 * math.sin(lt * 7 + i)
        dt = lt - t0 - .1
        if 0 < dt < .5:
            shake = max(shake, 16 * math.exp(-dt * 10) * (1.5 if i == 2 else 1)); chroma = max(chroma, 10 * math.exp(-dt * 12))
        if -0.02 < lt - t0 < .12: fl = max(fl, .55 * (1 - (lt - t0 + .02) / .14))
        fz = int(sz * s)
        while fnt(fz, 'black').getlength(txt) > 680: fz -= 4
        f = fnt(fz, 'black'); st_ = max(7, fz // 12)
        d.text((366, y + 10), txt, font=f, fill=(0, 0, 0, 160), anchor='mm', stroke_width=st_, stroke_fill=(0, 0, 0, 160))
        d.text((360, y), txt, font=f, fill=col + (255,), anchor='mm', stroke_width=st_, stroke_fill=(8, 12, 32, 255) if col != BRN else (40, 16, 6, 255))
    gl = lay.filter(ImageFilter.GaussianBlur(16))
    ga = np.array(gl).astype(np.float32); ga[..., :3] = np.array(ORG, np.float32); ga[..., 3] *= .55
    pil = Image.alpha_composite(pil, Image.fromarray(ga.astype(np.uint8)))
    pil = Image.alpha_composite(pil, lay)
    img = np.array(pil.convert('RGB'))
    if chroma > .5:
        c_ = int(chroma)
        img = np.dstack([np.roll(img[..., 0], c_, 1), img[..., 1], np.roll(img[..., 2], -c_, 1)])
    img = shakexy(img, shake, lt)
    img = flash(img, fl)
    if lt < .05: img = (img.astype(np.float32) * (lt / .05)).astype(np.uint8)
    if lt > T3 + .25: img = chips(img, [('ORIGIN STORY', CYAN), ('EP. 10', YEL)], y=.73, k=(lt - T3 - .25) / .3)
    return img

TRP = (1.15, 0, -.2); BUY = (-.95, 0, .5)
# ================================================================== s01 so precious people paid with it
@shot('s01')
def s01(u, lt, Tn):
    t1 = Wd('s01', 'people', 1.7) - .12; t2 = Wd('s01', 'for', 3.4) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = cam(k, ((-1.5, 6.5, 12.5), (0, 3.0, -2), 50), ((-.5, 3.6, 8.4), (0, 2.6, -.5), 42), pb=1.0)
        S = AZ(c, lt)
        p, y, P = I.walk(st, 0, sd * .9, (-3.6, 0, 2.6), BUY, .6)
        h = guy(S, 'buyer', p, y, P=pmix(P, pv(P, armR=(1.2, .1, .8), handR='grab'), 1.0), expr='happy'); beans_in(S, h)
        guy(S, 'trader', TRP, -.5, P=ST(A(st, [(0, REST), (.4, pv(wave(lt), handR='open'))]), st), expr='happy')
        img = azd(S)
        img = chips(img, [('ANCIENT MEXICO', YEL), ('CACAO', ORG)], k=st / .3)
        return holo(img, S, (0, 4.8, -.4), pan_big('ONCE UPON A TIME', 'CHOCOLATE', 'was so precious...', ORG, BRN, '?', YEL, 70), (480, 160), k=(st - .3) / .3, col=ORG)
    if i == 1:
        c = cam(k, ((1.1, 3.0, 3.6), (.15, 2.1, .15), 42), ((.6, 2.9, 3.0), (.15, 2.1, .15), 38), pb=1.0)
        S = AZ(c, lt)
        P = I.reach('buyer', BUY, .7, pz(handR='grab', head=(.1, .3, 0), torso=(.06, 0)), 'r', (.1, 1.75, .22))
        h = guy(S, 'buyer', BUY, .7, P=ST(P, st), expr='smug'); beans_in(S, h, 'r', 4)
        P2 = I.reach('trader', TRP, -1.0, pz(handL='flat', head=(.15, -.2, 0)), 'l', (.12, 1.60, .22))
        guy(S, 'trader', TRP, -1.0, P=ST(P2, st), expr='excited', look=(-.4, -.4))
        img = azd(S, dof=(2.6, .05))
        return holo(img, S, (.1, 3.0, .1), pan_big('PAYMENT METHOD', 'CACAO BEANS', 'accepted here', YEL, YEL, 'PAID', GRN, 48), (460, 150), k=st / .2, col=YEL)
    p = BUY; c = ccu(p, k, .35); S = AZ(c, lt)
    h = guy(S, 'buyer', p, .2, P=A(st, [(0, REST), (.1, pz(armR=(1.6, .3, .9), handR='thumbs', armL=(.5, .3, .9), handL='grab', head=(-.05, .1, .1), twist=.15))]), expr='laugh', talk=True)
    beans_in(S, h, 'l', 3)
    img = azd(S, dof=(3.0, .06))
    return bubble(img, S, (p[0], 3.5, p[2]), 'FOR REAL!', k=st / .2, col=YEL)

# ================================================================== s02 3000 years ago, roast + grind into a drink
GRP = (-1.9, 0, -2.75)
@shot('s02')
def s02(u, lt, Tn):
    t1 = Wd('s02', 'people', 2.6) - .12; t2 = Wd('s02', 'grind', 4.2) - .15; t3 = Wd('s02', 'drink', 5.8) - .3
    i, st, sd = sub(lt, [0, t1, t2, t3]); k = st / sd
    if i == 0:
        c = cam(k, ((0, 9.5, 16.0), (0, 6.0, -12), 52), ((0, 5.0, 11.0), (0, 4.0, -8), 46), pb=1.0)
        S = AZ(c, lt)
        guy(S, 'trader', TRP, -.3, P=pv(wave(lt), handR='open'), expr='happy')
        guy(S, 'buyer', BUY, .3, P=REST, expr='happy')
        img = azd(S)
        img = datehit(img, '3,000+ YEARS AGO', st - .1, .3, YEL, 1.6)
        return chips(img, [('MEXICO', GRN), ('OLMEC - MAYA - AZTEC', ORG)], k=(st - .2) / .3)
    if i == 1:
        c = cam(k, ((-.1, 3.0, 3.4), (-1.5, 2.0, -2.2), 42), ((-.5, 2.9, 2.9), (-1.5, 2.05, -2.2), 40), pb=1.0)
        S = AZ(c, lt)
        C.box(S, (-1.0, .5, -1.85), (.4, .5, .4), '#6a5a4a', .05); C.box(S, (-1.0, .35, -1.44), (.25, .15, .01), '#ff7a20', .1, em=1.8)
        S.rs.cvx(V(-1.0, 1.03, -1.85), V3._cyl(.42, .04, 12), M('#3a3430', .3)); C.beans(S, (-1.0, 1.07, -1.85), .3, 20, 7)
        _al(S, (-1.0, .6, -1.2), '#ff8a30', .6, 2.5)
        P = pz(handL='flat', handR='open', head=(.4, .1, 0), torso=(.3, 0), shrug=.2)
        P = I.reach('grinder', GRP, .3, P, 'l', (-1.05, 1.20, -1.85))
        h = guy(S, 'grinder', GRP, .3, P=ST(P, st), expr='happy', look=(.3, -.6))
        img = azd(S, dof=(3.4, .05))
        return holo(img, S, (-1.4, 4.6, -2.3), pan_big('STEP 1', 'ROAST', 'the cacao beans', ORG, ORG, 'HOT', RED, 64), (420, 140), k=st / .2, col=ORG)
    if i == 2:
        c = cam(k, ((-.6, 2.9, 1.9), (-1.9, 1.9, -2.2), 40), ((-.9, 2.8, 1.5), (-1.9, 1.95, -2.2), 38), pb=1.0)
        S = AZ(c, lt)
        s_ = .18 * math.sin(lt * 7)
        P = pz(handL='grab', handR='grab', head=(.2, 0, 0), torso=(.35, 0), shrug=.25)
        P = I.reach('grinder', GRP, .1, P, 'l', (-2.15 + s_, 1.12, -1.85)); P = I.reach('grinder', GRP, .1, P, 'r', (-1.65 + s_, 1.12, -1.85))
        guy(S, 'grinder', GRP, .1, P=P, expr='determined', look=(0, -.35))
        S.rs.cap(V(-2.3 + s_, 1.08, -1.82), V(-1.5 + s_, 1.08, -1.82), .07, M('#7a7670', .1))
        img = azd(S, dof=(3.0, .05))
        return holo(img, S, (-1.9, 3.6, -1.9), pan_big('STEP 2', 'GRIND', 'on a stone metate', CYAN, WHT, 'PASTE', ORG, 64), (420, 140), k=st / .2)
    p = (-1.2, 0, -.2); c = ccu(p, k, -.3); S = AZ(c, lt)
    h = guy(S, 'grinder', p, .2, P=A(st, [(0, pz(armR=(1.3, .1, .8), handR='grab')), (.15, pz(armR=(1.9, .2, .7), handR='grab', armL=(.8, .4, 1.3), handL='open', head=(-.05, .1, .1)))]), expr='happy', talk=True)
    cupfoam_in(S, h)
    img = azd(S, dof=(2.9, .06))
    return holo(img, S, (p[0], 3.9, p[2]), pan_big('STEP 3', 'A DRINK!', 'cacao + water', GRN, BRN, 'DRINK', GRN, 68), (440, 140), k=st / .2, col=GRN)

# ================================================================== s03 no sugar, bitter, foamy, chili. yum?
@shot('s03')
def s03(u, lt, Tn):
    t1 = Wd('s03', 'bitter', 1.0) - .1; t2 = Wd('s03', 'yum', 3.0) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    p = (.2, 0, .3)
    def pan(P):
        P.header('XOCOLATL  (recipe)', ORG, 'NO SUGAR', RED)
        rows = [('SUGAR', 'NONE', RED), ('TASTE', 'BITTER', ORG), ('TEXTURE', 'FOAMY', CYAN), ('SPICE', 'CHILI PEPPER', RED)]
        n = 1 + int(cl((lt - t1) / 1.6) * 3.99) if lt > t1 else 1
        for j, r in enumerate(rows[:n]): P.row(54 + j * 36, r[0], r[1], r[2])
    if i == 0:
        c = cam(k, ((p[0] + .9, 3.0, p[2] + 3.6), (p[0], 2.5, p[2]), 40), ((p[0] + .4, 2.9, p[2] + 3.0), (p[0], 2.6, p[2]), 36), pb=1.0)
        S = AZ(c, lt)
        P = I.reach('trader', p, 0.0, pz(handR='grab', head=(-.05, 0, 0)), 'r', (p[0] + .12, 2.45, p[2] + .45))
        h = guy(S, 'trader', p, 0.0, P=ST(P, st), expr='happy'); cupfoam_in(S, h)
        img = azd(S, dof=(3.4, .05))
        return holo(img, S, None, pan, (480, 200), k=st / .2, col=ORG, beam=False)
    if i == 1:
        c = ccu(p, k, .25); S = AZ(c, lt, shake=.4)
        P = A(st, [(0, pz(handR='grab', armR=(1.4, .1, 1.0))), (.1, pz(handR='grab', armR=(1.0, .2, 1.2), armL=(1.1, .4, 1.5), handL='open', torso=(-.06, .05), head=(.0, 0, -.15), shrug=.6))])
        h = guy(S, 'trader', p, 0.0, P=P, expr=I.expr_blend(st, [(0, 'sceptic'), (.4, 'shock')]), mshape='wavy'); cupfoam_in(S, h)
        img = azd(S, dof=(2.9, .06))
        img = sweat(img, S, h['head'], lt, 1, 3)
        return holo(img, S, None, pan, (480, 200), k=1.0, col=ORG, beam=False)
    c = ccu(p, k, -.3); S = AZ(c, lt)
    h = guy(S, 'trader', p, 0.0, P=A(st, [(0, REST), (.1, pz(armR=(1.6, .3, .9), handR='thumbs', armL=(1.2, .2, 1.0), handL='grab', head=(.05, .2, -.1)))]), expr='nervous', smile=.4, browtilt=.6)
    cupfoam_in(S, h, 'l')
    img = azd(S, dof=(2.9, .06))
    img = sweat(img, S, h['head'], lt, -1, 2)
    return bubble(img, S, (p[0], 3.55, p[2]), 'YUM...?', k=st / .2, col=ORG)

# ================================================================== s04 beans as money; 100 beans = a turkey
@shot('s04')
def s04(u, lt, Tn):
    t1 = Wd('s04', 'money', 2.6) - .3; t2 = Wd('s04', 'hundred', 3.6) - .2; t3 = Wd('s04', 'turkey', 5.0) - .3
    i, st, sd = sub(lt, [0, t1, t2, t3]); k = st / sd
    if i == 0:
        c = two(k, 8.8, -.4, 3.0, 44, .3, .1); S = AZ(c, lt)
        h = guy(S, 'buyer', BUY, .55, P=A(st, [(0, REST), (.3, pz(armR=(1.7, .3, .8), handR='grab', head=(-.05, .2, .1)))]), expr='excited', talk=True); beans_in(S, h)
        guy(S, 'trader', TRP, -.6, P=I.reach('trader', TRP, -.6, I.reach('trader', TRP, -.6, pz(handR='relax', handL='relax', head=(-.08, 0, .06)), 'r', (1.10, 1.72, .13)), 'l', (.86, 1.72, -.03)), expr='sceptic')
        img = azd(S)
        return holo(img, S, (0, 4.6, 0), pan_big('THE AZTECS', 'LOVE IT', 'so much that...', PINK, PINK, 'LOVE', PINK, 70), (440, 140), k=(st - .2) / .3, col=PINK)
    if i == 1:
        c = cam(k, ((2.9, 2.0, -.7), (2.05, .55, -2.15), 40), ((2.6, 1.8, -1.1), (2.05, .55, -2.15), 34), pb=1.0)
        S = AZ(c, lt)
        C.beans(S, (2.0, .62, -2.2), .32, 30, 21)
        img = azd(S, dof=(3.0, .05))
        img = sparkle(img, S, (2.0, .75, -2.2), st)
        return holo(img, S, (2.0, 2.0, -2.2), pan_big('AZTEC MONEY', 'CACAO BEANS', 'they grew on trees!', YEL, YEL, '$', GRN, 52), (460, 150), k=st / .2, col=YEL)
    if i == 2:
        c = cam(k, ((.9, 2.8, 3.4), (.2, 1.9, .2), 40), ((.6, 2.7, 2.8), (.2, 1.95, .2), 36), pb=1.0)
        S = AZ(c, lt)
        P = I.reach('buyer', BUY, .7, pz(handR='grab', head=(.1, .3, 0)), 'r', (.15, 1.75, .3))
        h = guy(S, 'buyer', BUY, .7, P=P, expr='happy'); beans_in(S, h, 'r', 6)
        guy(S, 'trader', TRP, -1.0, P=pz(armL=(1.2, -.2, .9), handL='flat'), expr='think')
        img = azd(S, dof=(2.8, .05))
        def pan(P):
            P.header('PRICE CHECK', YEL, 'BEANS', ORG)
            P.big(P.w / 2, 100, counter(1, 100, st, max(sd - .2, .3)) + ' BEANS', 56, YEL)
        return holo(img, S, (.2, 3.4, .2), pan, (420, 150), k=st / .15, col=YEL)
    ct = st
    c = cam(k, ((-.8, 3.2, 7.4), (0, 2.2, .3), 44), ((.4, 3.0, 6.4), (.3, 2.3, .3), 40), pb=1.0)
    S = AZ(c, lt)
    for nm, pp, yy, P in I.handshake('buyer', 'trader', (0, 0, .3), ct):
        h = guy(S, nm, pp, yy, P=P, expr='laugh')
        if nm == 'buyer': beans_in(S, h, 'l', 4)
    C.turkey(S, (1.5, 0, .2), -.9, lt)
    img = azd(S)
    return holo(img, S, (.6, 4.6, .3), pan_big('DEAL!', '100 BEANS = 1 TURKEY', None, GRN, YEL, 'TRUE', GRN, 40), (500, 130), k=st / .2, col=GRN)

# ================================================================== s05 Montezuma, cup after cup, golden goblets
MON = (0, .76, -1.7)
@shot('s05')
def s05(u, lt, Tn):
    t1 = Wd('s05', 'drank', 1.6) - .2; t2 = Wd('s05', 'golden', 3.4) - .2
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = cam(k, ((-1.6, 2.2, 7.6), (0, 2.6, -1.6), 46), ((-.6, 2.4, 6.0), (0, 2.9, -1.6), 42), pb=1.0)
        S = AZ(c, lt, throne=True, stalls=False)
        guy(S, 'monte', MON, 0.0, P=ST(A(st, [(0, REST), (.2, pz(armR=(2.2, .5, .5), handR='open', armL=(2.2, .5, .5), handL='open', head=(-.1, 0, 0), lean=(-.03, 0)))]), st), expr='smug')
        P = I.reach('servant' if False else 'trader', (1.5, 0, -.6), -.9, pz(handR='grab', torso=(.3, 0), head=(-.2, 0, 0)), 'r', (1.0, 1.9, -1.1))
        h = guy(S, 'trader', (1.5, 0, -.6), -.9, P=P, expr='nervous'); goblet_in(S, h)
        img = azd(S)
        return holo(img, S, (0, 5.2, -1.7), pan_big('EMPEROR', 'MONTEZUMA II', 'Aztec ruler', YEL, YEL, 'KING', ORG, 56), (480, 150), k=(st - .2) / .3, col=YEL)
    if i == 1:
        c = ccu((0, .74, -1.7), k, .3, 3.5); S = AZ(c, lt, throne=True, stalls=False)
        cyc = (lt * 1.6) % 1.0; up = math.sin(cyc * PI)
        P = I.reach('monte', MON, 0.0, pz(handR='grab', head=(-.15 * up, 0, 0), armL=(.6, .3, .9)), 'r', (0.02, 2.95 + .35 * up, -1.42 - .05 * up))
        h = guy(S, 'monte', MON, 0.0, P=P, expr='happy', eyes='closed' if up > .6 else 'happy'); goblet_in(S, h)
        img = azd(S, dof=(2.7, .06))
        def pan(P):
            P.header('CUPS TODAY', ORG, 'LEGEND', YEL)
            P.big(P.w / 2, 100, counter(1, 50, st, sd) + ' CUPS?!', 58, BRN)
        return holo(img, S, (0, 4.6, -1.7), pan, (420, 150), k=st / .15, col=ORG)
    c = cam(k, ((-1.6, 1.9, .2), (-.7, .9, -1.75), 40), ((-1.1, 1.75, -.2), (-.8, .9, -1.75), 34), pb=1.0)
    S = AZ(c, lt, throne=True, stalls=False)
    img = azd(S, dof=(1.6, .05))
    img = sparkle(img, S, (-.8, 1.1, -1.75), st, 10)
    return holo(img, S, (-.8, 2.3, -1.75), pan_big('MADE OF', 'GOLD', 'golden goblets', YEL, YEL, 'BLING', YEL, 74), (380, 140), k=st / .2, col=YEL)

# ================================================================== s06 the Spanish arrive, beans to Spain, add sugar, best mistake ever
@shot('s06')
def s06(u, lt, Tn):
    t1 = Wd('s06', 'they', 1.6) - .15; t2 = Wd('s06', 'add', 3.6) - .15; t3 = Wd('s06', 'best', 4.9) - .15
    i, st, sd = sub(lt, [0, t1, t2, t3]); k = st / sd
    if i == 0:
        c = cam(k, ((-1.4, 3.4, 8.6), (0, 2.5, 0), 44), ((-.4, 3.0, 7.0), (0, 2.6, .2), 40), pb=1.0)
        S = AZ(c, lt)
        p, y, P = I.walk(st, 0, sd * .8, (-4.0, 0, 2.0), (-.95, 0, .5), .9)
        guy(S, 'conq', p, y, P=P, expr='excited')
        h = guy(S, 'monte', (1.0, 0, .3), -.9, P=ST(I.reach('monte', (1.0, 0, .3), -.9, pz(handR='grab'), 'r', (.4, 1.85, .45)), st), expr='happy'); goblet_in(S, h)
        img = azd(S)
        img = datehit(img, '1500s', st - .05, .3, YEL, 1.2)
        return chips(img, [('THE SPANISH ARRIVE', RED)], k=(st - .2) / .3)
    if i == 1:
        c = two(k, 7.2, .3, 3.0, 42, -.2, 0); S = CT(c, lt)
        P = I.reach('conq', (-.9, 0, -.3), .6, pz(handR='grab', handL='open', torso=(.1, 0)), 'r', (-.25, 1.55, .15))
        h = guy(S, 'conq', (-.9, 0, -.3), .6, P=P, expr='excited', talk=True)
        p_ = hand(h, 'r', (0, -.05, .1)); S.rs.ell(V(p_[0], p_[1] - .2, p_[2]), V(.2, .24, .18), M('#b89a6a', .05)); C.beans(S, (p_[0], p_[1] - .02, p_[2]), .13, 9, 3)
        guy(S, 'king', (.95, 0, -.4), -.6, P=A(st, [(0, ARMS_CROSSED), (.4, pz(armR=(1.3, .3, 1.0), handR='open', head=(.15, -.1, 0)))]), expr=I.expr_blend(st, [(0, 'sceptic'), (.5, 'think')]))
        img = ctd(S)
        return chips(img, [('SPAIN', YEL), ('CACAO BEANS', ORG)], k=st / .3)
    if i == 2:
        DP = (0, 0, -2.95)
        c = cam(k, ((.9, 3.0, 1.8), (.15, 2.15, -2.5), 40), ((.6, 2.95, 1.3), (.15, 2.2, -2.5), 38), pb=1.0)
        S = CT(c, lt)
        s_ = .05 * math.sin(lt * 8)
        P = pz(handR='grab', handL='grab', torso=(.15, 0), head=(.35, 0, 0))
        P = I.reach('duchess', DP, 0.0, P, 'r', (.12, 1.66, -2.2)); P = I.reach('duchess', DP, 0.0, P, 'l', (.45, 1.80 + .03 * math.sin(lt * 8), -2.3))
        h = guy(S, 'duchess', DP, 0.0, P=P, expr='happy', look=(.3, -.6))
        hp = hand(h, 'l'); S.rs.cap(V(*hp), V(.45, 1.47, -2.3), .015, M('#d8dce4', .8)); S.rs.ell(V(.45, 1.47, -2.3), V(.05, .02, .04), M('#ffffff', .3))
        img = ctd(S, dof=(2.9, .05))
        return holo(img, S, None, pan_big('SPANISH RECIPE', '+ SUGAR', 'and cinnamon', PINK, WHT, 'SWEET', PINK, 76), (420, 140), k=st / .2, col=PINK, beam=False)
    c = two(k, 6.6, -.3, 2.9, 42, .2, 0); S = CT(c, lt)
    for nm, pp, yy, P in I.high_five('conq', 'king', (0, 0, .2), st, .25, d=1.7):
        P = pmix(P, pv(P, armR=(.3, .3, .5), handR='open'), cl((st - .55) / .3))
        guy(S, nm, pp, yy, P=P, expr='laugh')
    img = ctd(S)
    img = I.high_five_flash(img, st, .25)
    return holo(img, S, (0, 5.2, .2), pan_big('VERDICT', 'BEST MISTAKE', 'ever.', GRN, YEL, 'WIN', GRN, 60), (460, 140), k=(st - .2) / .2, col=GRN)

# ================================================================== s07 for centuries: kings and rich people only
@shot('s07')
def s07(u, lt, Tn):
    t1 = Wd('s07', 'kings', 2.0) - .2
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((1.5, 3.6, 8.0), (0, 2.6, -.8), 44), ((.6, 3.2, 6.6), (0, 2.6, -.6), 40), pb=1.0)
        S = CT(c, lt)
        P = I.reach('king', (-.9, 0, .1), .35, pz(handR='grab', head=(-.1, 0, 0), armL=(.5, .3, .8)), 'r', (-.75, 2.42, .6))
        h = guy(S, 'king', (-.9, 0, .1), .35, P=P, expr='smug'); I.prop_in_hand(S, h, 'r', 'cup', '#f4f0e8')
        P = I.reach('duchess', (.9, 0, 0), -.4, pz(handL='grab'), 'l', (.65, 1.9, .45))
        h2 = guy(S, 'duchess', (.9, 0, 0), -.4, P=P, expr='happy'); I.prop_in_hand(S, h2, 'l', 'cup', '#f4f0e8')
        img = ctd(S)
        img = chips(img, [('1600s', YEL), ('1700s', YEL), ('HOT CHOCOLATE', ORG)], k=st / .3)
        return holo(img, S, (0, 4.8, 0), pan_big('FOR CENTURIES', 'VIP ONLY', 'hot chocolate', YEL, YEL, 'VIP', PINK, 72), (440, 140), k=(st - .2) / .3, col=YEL)
    p = (-.9, 0, .1); c = ccu(p, k, .3); S = CT(c, lt)
    P = I.reach('king', p, .2, pz(handR='grab', head=(-.05, .15, .1), armL=(1.3, .5, 1.3), handL='open'), 'r', (-.7, 2.30, .62))
    h = guy(S, 'king', p, .2, P=ST(P, st), expr='smug', browLR=(.5, -.2), talk=True); I.prop_in_hand(S, h, 'r', 'cup', '#f4f0e8')
    img = ctd(S, dof=(2.9, .06))
    def pan(P):
        P.header('GUEST LIST', YEL, 'PRIVATE', RED)
        for j, r in enumerate([('KINGS', 'YES', GRN), ('RICH PEOPLE', 'YES', GRN), ('EVERYONE ELSE', 'NO', RED)]):
            if st > .2 + j * .35: P.row(54 + j * 36, r[0], r[1], r[2])
    return holo(img, S, None, pan, (460, 180), k=st / .2, col=YEL, beam=False)

# ================================================================== s08 1828 van Houten press -> cocoa powder
VH = (-.6, 0, -1.2)
@shot('s08')
def s08(u, lt, Tn):
    t1 = Wd('s08', 'coenraad', 1.5) - .15; t2 = Wd('s08', 'squeezes', 3.6) - .25; t3 = Wd('s08', 'cocoa', 5.6) - .15
    i, st, sd = sub(lt, [0, t1, t2, t3]); k = st / sd
    if i == 0:
        c = cam(k, ((1.6, 5.8, 11.0), (0, 2.8, -2), 48), ((.6, 3.8, 8.4), (-.5, 2.6, -1.6), 42), pb=1.0)
        S = WK(c, lt)
        p, y, P = I.walk(st, 0, sd * .85, (2.6, 0, 1.8), VH, -.3)
        guy(S, 'vanh', p, y, P=P, expr='determined')
        img = wkd(S)
        img = datehit(img, '1828', st - .05, .3, YEL, 1.3)
        return chips(img, [('THE NETHERLANDS', ORG)], k=(st - .2) / .3)
    if i == 1:
        c = ccu(VH, k, .3); S = WK(c, lt)
        guy(S, 'vanh', VH, -.1, P=ST(A(st, [(0, REST), (.15, pz(armR=(1.6, .4, .9), handR='open', armL=(.4, .2, .7), head=(.1, -.25, .05), twist=-.15))]), st), expr='excited', talk=True)
        img = wkd(S, dof=(2.9, .06))
        return holo(img, S, (VH[0], 3.9, VH[2]), pan_big('INVENTOR', 'C. J. VAN HOUTEN', 'chemist, Amsterdam', CYAN, WHT, 'DUTCH', ORG, 44), (480, 150), k=st / .2)
    if i == 2:
        c = cam(k, ((1.3, 3.1, 2.6), (-1.3, 2.4, -2.3), 42), ((1.0, 3.0, 2.0), (-1.3, 2.45, -2.3), 38), pb=1.0)
        S = WK(c, lt)
        a = PI / 2 + .6 * math.sin(lt * 1.5)
        e = (-1.9 + math.cos(a) * .9, 2.75 - .18 * (.5 + .5 * math.sin(lt * 2.2)), -2.6 - math.sin(a) * .9)
        f = (-1.9 - math.cos(a) * .9, e[1], -2.6 + math.sin(a) * .9); f2 = (-1.9 - math.cos(a) * .65, e[1], -2.6 + math.sin(a) * .65)
        p = (-.75, 0, -2.35); yw = -1.15
        P = I.reach('vanh', p, yw, pz(handR='grab', handL='grab', head=(-.05, .2, 0), lean=(.06, 0)), 'r', f)
        P = I.reach('vanh', p, yw, P, 'l', f2)
        guy(S, 'vanh', p, yw, P=P, expr='determined')
        img = wkd(S, dof=(3.4, .05))
        def pan(P):
            P.header('THE COCOA PRESS', CYAN, 'SQUEEZE', ORG)
            P.row(58, 'CACAO PASTE', 'IN', CYAN); P.row(96, 'COCOA BUTTER (fat)', 'OUT', YEL)
            if st > .6: P.row(134, 'DRY CAKE LEFT', 'POWDER', ORG)
        return holo(img, S, None, pan, (460, 190), k=st / .2, beam=False)
    p = (.4, 0, -.9); c = ccu(p, k, -.3); S = WK(c, lt)
    P = I.reach('vanh', p, .1, pz(handR='grab', handL='grab', head=(.2, 0, 0)), 'r', (.55, 2.05, -.35)); P = I.reach('vanh', p, .1, P, 'l', (.15, 2.05, -.35))
    h = guy(S, 'vanh', p, .1, P=ST(P, st), expr='laugh')
    S.rs.cvx(V(.35, 1.98, -.3), V3._cyl(.32, .16, 12, .26), M('#8a8a90', .5)); S.rs.ell(V(.35, 2.07, -.3), V(.27, .09, .27), M('#6a3a22', .8))
    img = wkd(S, dof=(2.9, .06))
    img = burst(img, 360, 520, st - .05, (220, 160, 110))
    return holo(img, S, (p[0], 3.9, p[2]), pan_big('NEW!', 'COCOA POWDER', 'cheap & easy to mix', ORG, BRN, '1828', YEL, 44), (460, 150), k=st / .2, col=ORG)

# ================================================================== s09 1847 England, Fry: butter + sugar, molds the first bar
FRY = (-1.25, 0, -1.9)
@shot('s09')
def s09(u, lt, Tn):
    t1 = Wd('s09', 'the', 1.9) - .1; t2 = Wd('s09', 'molds', 4.6) - .2; t3 = Wd('s09', 'first', 5.4) - .15
    i, st, sd = sub(lt, [0, t1, t2, t3]); k = st / sd
    if i == 0:
        c = cam(k, ((-1.4, 6.0, 11.4), (0, 2.8, -2), 48), ((-.4, 3.8, 8.6), (0, 2.6, -1.6), 42), pb=1.0)
        S = WK(c, lt, mode='fry')
        guy(S, 'fry', (.6, 0, .2), -.2, P=ST(A(st, [(0, REST), (.4, pv(wave(lt), handR='open'))]), st), expr='happy')
        img = wkd(S)
        img = datehit(img, '1847', st - .05, .3, YEL, 1.3)
        return chips(img, [('BRISTOL, ENGLAND', CYAN)], k=(st - .2) / .3)
    if i == 1:
        c = cam(k, ((-3.6, 3.2, 2.6), (-1.5, 2.7, -2.0), 40), ((-3.3, 3.15, 2.1), (-1.5, 2.75, -2.0), 38), pb=1.0)
        S = WK(c, lt, mode='fry')
        s_ = .12 * math.sin(lt * 5)
        P = pz(handR='grab', handL='grab', head=(.12, -.3, 0), torso=(.15, 0))
        tip = (-1.9 + .12 * math.sin(lt * 5), 1.45, -2.5 + .12 * math.cos(lt * 5))
        P = I.reach('fry', FRY, -.9, P, 'r', (tip[0] + .28, 1.95, tip[2] + .22))
        P = I.reach('fry', FRY, -.9, P, 'l', (-1.4, 1.75, -2.1))
        h = guy(S, 'fry', FRY, -.9, P=P, expr='think', look=(-.3, -.5))
        hp = hand(h, 'r'); S.rs.cap(V(*hp), V(*tip), .02, M('#8a5a2a', .3)); S.rs.ell(V(*tip), V(.07, .03, .07), M('#8a5a2a', .3))
        img = wkd(S, dof=(3.2, .05))
        def pan(P):
            P.header("FRY'S RECIPE", CYAN, 'MIX', ORG)
            P.row(58, 'COCOA POWDER', '+', CYAN); P.row(96, 'COCOA BUTTER', '+', YEL)
            if st > .8: P.row(134, 'SUGAR', '= PASTE', PINK)
        return holo(img, S, None, pan, (440, 190), k=st / .2, beam=False)
    if i == 2:
        FP = (1.6, 0, -3.25)
        c = cam(k, ((2.9, 3.1, 2.4), (1.6, 2.45, -2.6), 40), ((2.6, 3.0, 1.9), (1.6, 2.5, -2.6), 38), pb=1.0)
        S = WK(c, lt, mode='fry')
        P = pz(handR='grab', handL='grab', torso=(.35, 0), head=(.4, 0, 0))
        P = I.reach('fry', FP, 0.0, P, 'r', (1.95, 1.78, -2.30)); P = I.reach('fry', FP, 0.0, P, 'l', (1.70, 1.72, -2.22))
        h = guy(S, 'fry', FP, 0.0, P=P, expr='determined', look=(0, -.7))
        jp = hand(h, 'r', (0, -.08, .08)); S.rs.cvx(V(jp[0] - .1, jp[1] - .1, jp[2]), V3._cyl(.12, .26, 10, .09), M('#c8703a', .8))
        S.rs.cap(V(1.98, 1.55, -2.33), V(2.0, 1.31, -2.35), .025, M('#5a301c', .5))
        for j in range(3): S.rs.pbox(V(1.78 + j * .22, 1.322, -2.35), V(.09, .012 * cl(st / sd) + .001, .13), M('#5a301c', .5))
        img = wkd(S, dof=(3.0, .05))
        return holo(img, S, None, pan_big('POUR INTO', 'MOLDS', 'and let it set', CYAN, WHT, 'MOLD', YEL, 70), (400, 130), k=st / .2, beam=False)
    p = (.2, 0, .2); c = ccu(p, k, .3, 2.75); S = WK(c, lt, mode='fry')
    h = guy(S, 'fry', p, 0.0, P=ST(A(st, [(0, pz(armR=(1.3, .1, .9), handR='grab')), (.1, pz(armR=(2.3, .35, .6), handR='grab', armL=(1.0, .4, 1.3), handL='open', head=(-.12, .1, 0), squash=-.04))]), st), expr='excited')
    bar_in(S, h, 'r', 1.9, '#8a1a2a', .4)
    img = wkd(S, dof=(2.9, .06))
    img = burst(img, 360, 360, st - .05, (255, 220, 140))
    return holo(img, S, (p[0], 4.2, p[2]), pan_big('WORLD FIRST', 'CHOCOLATE BAR', "J.S. Fry & Sons, 1847", YEL, BRN, '#1', YEL, 44), (480, 150), k=st / .2, col=YEL)

# ================================================================== s10 eat it, not just drink it
@shot('s10')
def s10(u, lt, Tn):
    t1 = Wd('s10', 'not', 1.4) - .12
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    p = (-.3, 0, .2)
    if i == 0:
        c = ccu(p, k, -.25, 2.75); S = WK(c, lt, mode='fry')
        bite = math.sin(min(st / .5, 1) * PI)
        P = I.reach('fry', p, 0.0, pz(handR='grab', head=(-.05, 0, 0)), 'r', (p[0] + .08, 2.52 + .08 * bite, p[2] + .38))
        h = guy(S, 'fry', p, 0.0, P=P, expr='laugh' if st > .5 else 'happy', mshape='O' if bite > .5 else 'auto'); bar_in(S, h, 'r', 1.5, '#8a1a2a', .5)
        img = wkd(S, dof=(2.8, .06))
        return bubble(img, S, (p[0] + .5, 3.5, p[2]), 'CRUNCH!', k=(st - .4) / .2, col=YEL)
    c = two(k, 8.6, .3, 2.9, 44, .2, .05); S = WK(c, lt, mode='fry')
    guy(S, 'fry', (-.9, 0, .2), .3, P=padd(pv(CHEER, handR='open'), bounce(lt, 2.2)), expr='laugh')
    h = guy(S, 'vanh', (1.0, 0, .1), -.3, P=padd(pz(armR=(1.6, .2, .9), handR='grab', armL=(2.4, .5, .4), handL='open'), bounce(lt + .3, 2.2)), expr='excited'); bar_in(S, h, 'r', 1.4, '#8a1a2a', .5)
    img = wkd(S)
    def pan(P):
        P.header('CHOCOLATE 2.0', GRN, 'UPGRADE', YEL)
        P.row(58, 'DRINK IT', 'YES', GRN); P.row(96, 'EAT IT', 'NOW YES!', YEL)
    return holo(img, S, (0, 5.3, .2), pan, (420, 150), k=st / .2, col=GRN)

# ================================================================== s11 1875 Switzerland, Daniel Peter + Nestle's powdered milk
PE = (-1.25, 0, -1.9)
@shot('s11')
def s11(u, lt, Tn):
    t1 = Wd('s11', 'daniel', 1.7) - .15; t2 = Wd('s11', 'neighbor', 3.9) - .3; t3 = Wd('s11', 'milk', 5.9, 1) - .15
    i, st, sd = sub(lt, [0, t1, t2, t3]); k = st / sd
    if i == 0:
        c = cam(k, ((-2.0, 6.0, 14.0), (0, 5.0, -10), 52), ((-1.0, 4.0, 10.0), (0, 3.5, -4), 46), pb=1.0)
        S = AL(c, lt)
        guy(S, 'peter', (-.8, 0, .5), .3, P=pv(wave(lt), handR='open'), expr='happy')
        guy(S, 'nestle', (1.0, 0, .3), -.3, P=REST, expr='happy')
        img = ald(S)
        img = datehit(img, '1875', st - .05, .3, YEL, 1.3)
        return chips(img, [('VEVEY, SWITZERLAND', RED)], k=(st - .2) / .3)
    if i == 1:
        c = cam(k, ((-3.6, 3.2, 2.6), (-1.5, 2.7, -2.0), 40), ((-3.3, 3.15, 2.1), (-1.5, 2.75, -2.0), 38), pb=1.0)
        S = WK(c, lt, view='alps', mode='swiss')
        s_ = .12 * math.sin(lt * 5)
        P = pz(handR='grab', handL='open', head=(.3, -.2, 0), torso=(.15, 0), armL=(.8, .4, 1.4))
        tip = (-1.9 + .12 * math.sin(lt * 5), 1.45, -2.5 + .12 * math.cos(lt * 5))
        P = I.reach('peter', PE, -.9, P, 'r', (tip[0] + .28, 1.95, tip[2] + .22))
        h = guy(S, 'peter', PE, -.9, P=P, expr='think', look=(-.3, -.4))
        hp = hand(h, 'r'); S.rs.cap(V(*hp), V(*tip), .02, M('#8a5a2a', .3)); S.rs.ell(V(*tip), V(.07, .03, .07), M('#8a5a2a', .3))
        img = wkd(S, dof=(3.0, .05))
        return holo(img, S, (-.6, 4.1, -1.9), pan_big('CHOCOLATIER', 'DANIEL PETER', 'Vevey, Switzerland', RED, WHT, 'SWISS', RED, 50), (460, 150), k=st / .2, col=RED)
    if i == 2:
        c = two(k, 8.2, .2, 2.9, 44, .1, .1); S = WK(c, lt, view='alps', mode='swiss')
        p, y, P = I.walk(st, 0, sd * .6, (3.2, 0, .8), (1.0, 0, .2), -.9)
        P = pmix(P, pv(P, armR=(.8, .15, .5), handR='grab'), 1.0)
        h = guy(S, 'nestle', p, y, P=P, expr='happy', talk=True)
        I.prop_in_hand(S, h, 'r', 'box', '#e8e8ec', .55)
        lp = hand(h, 'r', (0, -.05, .48)); lp = (lp[0] - .12, lp[1], lp[2]); C.tbox(S, lp, (.2, .1, .01), '#ffffff', C.timg('milklab', lambda: C._sign_img('MILK', (240, 160), (240, 240, 236), (40, 90, 170), fs=70)), em=.1)
        guy(S, 'peter', (-1.0, 0, .2), .6, P=ST(A(st, [(0, REST), (.5, pz(armR=(1.4, .4, 1.1), handR='open', armL=(1.4, .4, 1.1), handL='open', head=(.1, .2, 0)))]), st), expr='excited')
        img = wkd(S)
        return holo(img, S, (1.0, 4.4, .2), pan_big('THE NEIGHBOR', 'HENRI NESTLÉ', 'powdered milk', CYAN, WHT, 'MILK', CYAN, 50), (460, 150), k=(st - .2) / .2)
    c = two(k, 6.4, -.3, 2.9, 42, .2, 0); S = WK(c, lt, view='alps', mode='swiss')
    for nm, pp, yy, P in I.hug('peter', 'nestle', (0, 0, .2), st, d=1.3):
        o = .6 if nm == 'peter' else -.6
        P = pv(P, head=(.05, -.1 if nm == 'peter' else .1, 0))
        P = I.reach(nm, pp, yy, P, 'r', (o, 2.15, .02)); P = I.reach(nm, pp, yy, P, 'l', (o, 1.85, .02))
        guy(S, nm, pp, yy, P=P, expr='love')
    C.bar(S, (.9, 1.30, -2.15), 1.8, Ry(-.3), '#2a5aa8', '#f4e4b0', .5)
    C.bar(S, (0, 1.30, -2.15), 1.6, None, '#2a5aa8', '#f4e4b0', .5)
    I.confetti(S, (0, 0, -.6), st, 0.0)
    img = wkd(S)
    return holo(img, S, (0, 4.7, .2), pan_big('INVENTED', 'MILK CHOCOLATE!', 'cocoa + sugar + milk', GRN, BRN, '1875', YEL, 40), (480, 150), k=st / .2, col=GRN)

# ================================================================== s12 Lindt leaves the mixer running for days -> super smooth
LI = (.3, 0, -1.4)
@shot('s12')
def s12(u, lt, Tn):
    t1 = Wd('s12', 'leaves', 1.4) - .15; t2 = Wd('s12', 'for', 3.0) - .1; t3 = Wd('s12', 'chocolate', 4.4) - .3
    i, st, sd = sub(lt, [0, t1, t2, t3]); k = st / sd
    if i == 0:
        c = ccu(LI, k, .3); S = WK(c, lt, mode='conche')
        guy(S, 'lindt', LI, -.2, P=ST(A(st, [(0, REST), (.2, pz(armR=(1.5, .3, .9), handR='point', armL=(.5, .3, .8), head=(.1, -.3, 0), twist=-.2))]), st), expr='smug', talk=True)
        img = wkd(S, dof=(2.9, .06))
        img = chips(img, [('LEGEND', YEL), ('1879', YEL)], k=st / .3)
        return holo(img, S, (LI[0], 3.9, LI[2]), pan_big('BERN, SWITZERLAND', 'RODOLPHE LINDT', 'young chocolate maker', RED, WHT, 'SWISS', RED, 48), (480, 150), k=st / .2, col=RED)
    if i == 1:
        c = cam(k, ((1.6, 3.6, 6.8), (-.6, 2.0, -1.8), 44), ((1.0, 3.4, 5.8), (-.6, 2.0, -1.8), 40), pb=1.0)
        S = WK(c, lt, mode='conche')
        p, y, P = I.walk(st, .1, sd, (.3, 0, -.6), (3.4, 0, 1.6), .3)
        P = padd(P, dict(armR=(2.2, .3, .6), handR='open'))
        guy(S, 'lindt', p, y, P=P, expr='happy')
        img = wkd(S)
        return bubble(img, S, (-1.6, 2.6, -2.4), 'WHIRRR...', k=st / .2, col=CYAN)
    if i == 2:
        c = cam(k, ((-.2, 2.6, 2.0), (-1.6, 1.2, -2.4), 42), ((-.5, 2.4, 1.4), (-1.6, 1.2, -2.4), 38), pb=1.0)
        S = WK(c, lt * 3.0, mode='conche')
        img = wkd(S, dof=(3.0, .05))
        img = vign(img, .5)
        def pan(P):
            P.header('MIXER RUNNING', YEL, 'NON-STOP', RED)
            d_ = 1 + int(cl(st / max(sd - .2, .3)) * 2.99)
            P.big(P.w / 2, 100, 'DAY %d' % d_, 70, YEL)
        return holo(img, S, None, pan, (400, 150), k=st / .15, col=YEL, beam=False)
    c = ccu(LI, k, -.3); S = WK(c, lt, mode='conche')
    P = I.reach('lindt', LI, 0.0, pz(handR='grab', head=(-.05, 0, 0), armL=(1.0, .5, 1.5), handL='open'), 'r', (LI[0] + .15, 2.45, LI[2] + .5))
    h = guy(S, 'lindt', LI, 0.0, P=ST(P, st), expr='love', eyes='closed')
    m = (LI[0] + .03, 2.66, LI[2] + .3); S.rs.cap(V(*hand(h, 'r', (0, 0, .04))), V(*m), .015, M('#c8ccd4', .8)); S.rs.ell(V(*m), V(.05, .02, .04), M('#5a301c', .5))
    img = wkd(S, dof=(2.8, .06))
    img = sparkle(img, S, (LI[0], 3.0, LI[2]), st, 10)
    return holo(img, S, (LI[0], 4.0, LI[2]), pan_big('RESULT', 'SUPER SMOOTH', 'melts in your mouth', PINK, WHT, 'CONCHE', PINK, 46), (460, 150), k=st / .2, col=PINK)

# ================================================================== s13 factories everywhere; royal treasure -> a snack anyone can buy
@shot('s13')
def s13(u, lt, Tn):
    t1 = Wd('s13', 'royal', 1.8) - .15; t2 = Wd('s13', 'anyone', 3.6) - .2
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = cam(k, ((-1.2, 6.4, 11.0), (0, 2.6, -2), 50), ((.2, 4.2, 8.4), (0, 2.4, -1.6), 44), pb=1.0)
        S = WK(c, lt, mode='factory')
        for j, (nm, x) in enumerate((('fry', -1.6), ('peter', -.2), ('lindt', 1.6))):
            P = pz(handR='grab', handL='grab', torso=(.3, 0), head=(.3, 0, 0))
            if nm == 'lindt': P = pv(P, torso=(.55, 0), handR='flat', handL='flat'); P = I.reach(nm, (1.4, 0, -3.05), 0.0, P, 'r', (1.05, 1.38, -2.42)); P = I.reach(nm, (1.4, 0, -3.05), 0.0, P, 'l', (1.75, 1.38, -2.48)); guy(S, nm, (1.4, 0, -3.05), 0.0, P=P, expr='determined', look=(0, -.6)); continue
            guy(S, nm, (x, 0, .1 + .3 * j), .2 - .2 * j, P=padd(pv(CHEER, handR='open'), bounce(lt + j, 2.0)), expr='laugh')
        img = wkd(S)
        def pan(P):
            P.header('1900s', ORG, 'BOOM', GRN)
            P.big(P.w / 2, 100, counter(1, 1000, st, sd) + '+ FACTORIES', 44, WHT)
        return holo(img, S, (0, 5.0, -1), pan, (480, 150), k=st / .2, col=ORG)
    if i == 1:
        c = cam(k, ((-.6, 3.3, 6.6), (0, 2.5, .1), 42), ((.3, 3.0, 5.6), (0, 2.6, .1), 38), pb=1.0)
        S = CT(c, lt)
        h = guy(S, 'king', (0, 0, .1), 0.0, P=ST(A(st, [(0, REST), (.1, pz(armR=(1.5, .3, .9), handR='grab', armL=(1.5, .3, .9), handL='open'))]), st), expr=I.expr_blend(st, [(0, 'smug'), (.6, 'shock')]))
        bar_in(S, h, 'r', 1.6, '#c8a030', .3)
        img = ctd(S)
        return holo(img, S, (0, 4.4, .1), pan_big('ROYAL TREASURE', '= SNACK', 'for everyone', YEL, YEL, 'WHAT?!', RED, 70), (440, 140), k=st / .2, col=YEL)
    c = two(k, 8.8, -.3, 2.7, 44, .2, 0); S = SP(c, lt)
    for nm, pp, yy, P in I.group_jump(['kidc1', 'seller', 'kidc2'], (0, 0, .3), st, .15, h=.55):
        h = guy(S, nm, pp, yy, P=P, expr='laugh')
    I.money_burst(S, (0, 1.5, -1.2), st, .25)
    img = spd(S)
    return holo(img, S, None, pan_big('NOW', 'ANYONE CAN BUY', 'one bar = a few coins', GRN, WHT, 'SNACK', GRN, 42), (480, 140), k=(st - .25) / .2, col=GRN, beam=False)

# ================================================================== s14 today: millions of tons every year
@shot('s14')
def s14(u, lt, Tn):
    t1 = Wd('s14', 'millions', 1.6) - .2
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        p = (-.5, 0, .3); c = ccu(p, k, .3, 2.45); S = SP(c, lt)
        bite = math.sin(min(st / .6, 1) * PI)
        P = I.reach('kidc1', p, 0.0, pz(handR='grab'), 'r', (p[0] + .06, 1.86 + .06 * bite, p[2] + .36))
        h = guy(S, 'kidc1', p, 0.0, P=P, expr='happy', mshape='O' if bite > .5 else 'auto'); bar_in(S, h, 'r', 1.3, '#2a5ad8', .5)
        img = spd(S, dof=(2.7, .06))
        return chips(img, [('TODAY', CYAN), ('WORLDWIDE', GRN)], k=st / .3)
    c = cam(k, ((1.4, 4.4, 9.0), (0, 2.4, -.5), 46), ((.4, 3.6, 7.4), (0, 2.4, -.3), 42), pb=1.0)
    S = SP(c, lt)
    for j, (nm, x, y_) in enumerate((('kidc1', -1.0, .3), ('kidc2', 1.0, -.3))):
        h = guy(S, nm, (x, 0, .4), y_, P=padd(pz(armR=(1.7, .2, .7), handR='grab', armL=(.5, .3, .8)), bounce(lt + j, 2.0)), expr='laugh'); bar_in(S, h, 'r', 1.3, ('#2a5ad8', '#c82a3a')[j], .5)
    guy(S, 'seller', (1.6, 0, -3.0), 0.0, P=pv(wave(lt), handR='open'), expr='happy')
    I.money_rain(S, (0, 0, -1.6), lt, 30, 6.0, 5, '#6a3a22')
    img = spd(S)
    return holo(img, S, (0, 4.8, .4), pan_big('EVERY YEAR', 'MILLIONS', 'of tons of chocolate', ORG, BRN, 'TONS', ORG, 74), (460, 150), k=st / .2, col=ORG)

# ================================================================== s15 small farms in Ivory Coast and Ghana
@shot('s15')
def s15(u, lt, Tn):
    t1 = Wd('s15', 'ivory', 2.0) - .2
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((-1.2, 5.0, 10.0), (0, 2.6, -2), 48), ((-.3, 3.4, 7.4), (0, 2.4, -.8), 42), pb=1.0)
        S = FM(c, lt)
        h = guy(S, 'kofi', (-.9, 0, .4), .3, P=ST(A(st, [(0, pz(armR=(1.4, .1, .8), handR='grab')), (.3, pz(armR=(2.1, .2, .6), handR='grab', armL=(.8, .4, 1.2), handL='open'))]), st), expr='happy', talk=True); pod_in(S, h)
        P = pz(handR='flat', handL='flat', torso=(.55, 0), head=(.3, 0, 0))
        P = I.reach('ama', (.9, 0, -.92), -.2, P, 'r', (.6, .93, -1.6)); P = I.reach('ama', (.9, 0, -.92), -.2, P, 'l', (1.2, .93, -1.6))
        guy(S, 'ama', (.9, 0, -.92), -.2, P=P, expr='happy', look=(0, -.6))
        img = fmd(S)
        return holo(img, S, (0, 4.8, -.4), pan_big('CACAO TODAY', 'SMALL FARMS', 'cacao pods on the trunk', GRN, WHT, 'FARM', GRN, 56), (460, 150), k=st / .2, col=GRN)
    p = (-.9, 0, .4); c = ccu(p, k, .3); S = FM(c, lt)
    h = guy(S, 'kofi', p, .1, P=ST(A(st, [(0, REST), (.1, pz(armR=(1.6, .3, .9), handR='grab', armL=(1.2, .4, 1.4), handL='open'))]), st), expr='laugh'); pod_in(S, h)
    img = fmd(S, dof=(2.9, .06))
    def pan(P):
        P.header('TOP GROWERS', GRN, 'AFRICA', YEL)
        P.row(58, 'IVORY COAST', '#1', YEL);
        if st > .5: P.row(96, 'GHANA', '#2', GRN)
    return holo(img, S, None, pan, (420, 150), k=st / .2, col=GRN, beam=False)

# ================================================================== s16 from a bitter drink used as money... to the bar in your pocket
@shot('s16')
def s16(u, lt, Tn):
    t1 = Wd('s16', 'to', 2.0) - .15
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((-.4, 2.9, 6.4), (-.3, 2.2, -.2), 44), ((.2, 2.8, 5.6), (-.3, 2.3, -.2), 40), pb=1.0)
        S = AZ(c, lt)
        h = guy(S, 'monte', (-.7, 0, -.1), .3, P=pz(armR=(1.5, .2, .9), handR='grab', armL=(1.4, .3, .9), handL='grab'), expr='smug'); goblet_in(S, h); beans_in(S, h, 'l', 5)
        img = azd(S)
        img = grey(img, .45)
        return holo(img, S, (-.3, 4.2, -.1), pan_big('THEN', 'BITTER DRINK', 'used as money', ORG, BRN, 'MONEY', YEL, 58), (460, 140), k=st / .2, col=ORG)
    p = (-.3, 0, .3); c = cam(k, ((.5, 2.5, 4.4), (-.1, 1.8, .3), 40), ((.3, 2.6, 3.9), (-.1, 1.95, .3), 38), pb=1.0)
    S = SP(c, lt)
    up = cl(st / .6)
    P = I.reach('kidc2', p, 0.0, pz(handR='grab', head=(.15, .1, 0)), 'r', (p[0] - .42, 1.10 + .35 * ease(up), p[2] + .30 + .08 * up))
    h = guy(S, 'kidc2', p, 0.0, P=P, expr=I.expr_blend(st, [(0, 'happy'), (.5, 'excited')])); bar_in(S, h, 'r', 1.3, '#c82a3a', .2)
    img = spd(S, dof=(2.9, .06))
    return holo(img, S, (p[0], 3.6, p[2]), pan_big('NOW', 'CANDY BAR', 'in your pocket', GRN, YEL, 'SNACK', GRN, 64), (440, 140), k=(st - .3) / .2, col=GRN)

# ================================================================== s17 ending: it was once money + CTA
@shot('s17')
def s17(u, lt, Tn):
    t1 = Wd('s17', 'it', 1.9) - .15; t2 = Wd('s17', 'what', 3.4) - .15
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        p = (-.2, 0, .3); c = ccu(p, k, -.3, 2.5); S = SP(c, lt)
        P = I.reach('kidc1', p, 0.0, pz(handR='grab', head=(-.05, 0, 0), armL=(.6, .3, 1.0)), 'r', (p[0] + .08, 1.82, p[2] + .40))
        h = guy(S, 'kidc1', p, 0.0, P=P, expr='happy'); bar_in(S, h, 'r', 1.3, '#2a5ad8', .6)
        img = spd(S, dof=(2.7, .06))
        return chips(img, [('NEXT TIME...', YEL)], k=st / .3)
    if i == 1:
        c = two(k, 7.0, .3, 3.0, 42, .2, 0); S = SP(c, lt)
        for nm, pp, yy, P in I.piggyback('seller', 'kidc1', (0, 0, .2), st):
            if nm == 'seller': P = pv(P, handL='open', handR='open')
            h = guy(S, nm, pp, yy, P=P, expr='laugh')
            if nm == 'kidc1': beans_in(S, h, 'r', 4)
        img = spd(S)
        return holo(img, S, (0, 5.1, .2), pan_big('REMEMBER', 'CHOCOLATE = MONEY', 'once upon a time', YEL, YEL, 'TRUE', GRN, 34), (480, 140), k=st / .2, col=YEL)
    def pan(P):
        P.header('NEXT EPISODE', YEL, 'YOU DECIDE', YEL)
        P.text(P.w / 2, 70, 'FOLLOW FOR MORE  +  COMMENT!', 18, YEL, 'mm', 'xb')
        P.text(P.w / 2, 98, 'WHAT SHOULD WE EXPLAIN NEXT?', 22, WHT, 'mm', 'xb')
        P.rr((30, 120, P.w - 30, 158), 10, fill=(255, 255, 255, 12), ol=CYAN + (255,), wd=1.6)
        P.text(46, 139, 'Tell me in the comments' + ('|' if (lt * 2) % 1 < .5 else ''), 16, (200, 220, 255), 'lm', 'semi')
    c = cam(k, ((-1.0, 3.2, 8.4), (0, 2.8, .4), 44), ((.8, 3.6, 9.6), (0, 2.7, .2), 46), pb=1.0)
    S = SP(c, lt)
    for nm, pp, yy, P in I.shoulders(['kidc2', 'seller', 'kidc1'], (0, 0, .5), st, gap=1.1):
        if nm == 'seller': P = I.reach('seller', pp, yy, I.reach('seller', pp, yy, P, 'r', (.80, 1.78, .45)), 'l', (-.80, 1.78, .45))
        h = guy(S, nm, pp, yy, P=P, expr='laugh')
    img = spd(S)
    return holo(img, S, None, pan, (520, 180), k=st / .3, col=YEL, beam=False)

