# ================================================================== ep14 Minecraft (v5 "PERCER"): cast, wrappers, helpers
import mine_sets as MS
from sets_v3 import _cyl
PM.CAST.update({
 'notch':   dict(skin='#f0c8a8', hair='#8a5a32', top='#4e5f80', pants='#34343e', shoes='#1a1a20', glasses=True, hairstyle='slick', beard='full', bcol='#8a5a32', detail='crew', hat='fedora', hatcol='#26262c', bandcol='#141418', belly=1.15, h=1.0, w=1.08, jaw=1.06, seed=801),
 'dev1':    dict(skin='#e8b898', hair='#d8b060', top='#5aa83a', pants='#3a3a44', shoes='#e8e8ea', glasses=False, hairstyle='spiky', beard='stubble', bcol='#c8a050', detail='hoodie', h=1.0, w=1.0, jaw=1.02, seed=802),
 'dev2':    dict(skin='#d8a07a', hair='#2a1e16', top='#c84a3a', pants='#2a2c34', shoes='#2a2420', glasses=True, hairstyle='long', beard=None, detail='crew', h=.95, w=.94, jaw=.94, seed=803),
 'exec14':  dict(skin='#ecc4a4', hair='#5a5a62', top='#22242c', pants='#22242c', shoes='#101014', glasses=True, hairstyle='slick', beard=None, tie='#2a6ac8', tuck=True, h=1.04, w=1.02, jaw=1.08, seed=804),
 'realtor': dict(skin='#e4b494', hair='#e0c080', top='#f0e8dc', pants='#2a2a30', shoes='#101014', glasses=False, hairstyle='long', beard=None, tuck=True, h=.98, w=.94, jaw=.92, seed=805),
 'kidA':    dict(skin='#c89070', hair='#1a1410', top='#ff7a1a', pants='#2a3a6a', shoes='#e8e8ea', glasses=False, hairstyle='curly', beard=None, detail='hoodie', h=.82, w=.86, jaw=.88, seed=806),
 'kidB':    dict(skin='#f0c8a4', hair='#5a3a1e', top='#3aa0e8', pants='#3a3a44', shoes='#d8282a', glasses=False, hairstyle='long', beard=None, detail='hoodie', h=.8, w=.84, jaw=.86, seed=807),
})
PH.update(notch=.3, dev1=1.4, dev2=2.2, exec14=.8, realtor=1.7, kidA=.5, kidB=1.9, fan1=2.6, fan2=1.1)
INT_NIGHT = dict(sky=('#0a1238', '#2a3a78'), sun=(-.45, .72, .55), sun_col='#ffe8c8', amb_col='#8a7a90', fog=0.0, fogc='#1a2050')
LOOK_NIGHT = dict(base='warm', bg=.1, haze=('#1a1430', .01, 4.0), expo=.86)
def scene_night(c, lt=0.0, shake=0.0):
    S = V3.scene_v3(c, INT_NIGHT, shake=shake, lt=lt)
    SX.warm_light(S); S.L.sun_col = r3.hexc('#ffe8c8') * 1.0
    S.look = LOOK_NIGHT; return S
def RM(c, lt, scr='code', front=False, shake=0.0):
    S = scene_night(c, lt, shake); MS.room09(S, lt, scr, front); return S
def rmd(S, dof=None): return done(S, MS.room_ground(), dof)
BWENV = dict(V3.TROPIC, sun=(.42, .78, .45))
BWENV2 = dict(V3.TROPIC, sun=(.42, .78, .45))
def BW(c, lt, extra=()):
    S = V3.scene_v3(c, BWENV, lt=lt, look='day')
    S.L.sun_col = r3.hexc(BWENV['sun_col']) * 1.3; S.L.fill = r3.hexc(BWENV['amb_col']) * .62; S.L.bounce = r3.hexc('#e8c898') * .25
    MS.blockworld(S, lt, extra=extra); return S
def bwd(S, dof=None): return done(S, MS.block_ground(), dof)
def OF(c, lt):
    S = V4.scene_int(c, lt); MS.office11(S, lt); return S
def ofd(S, dof=None): return done(S, MS.office_ground(), dof)
def BR(c, lt, scr='tweet'):
    S = V4.scene_int(c, lt); S.look = dict(V4.LOOK_INT); S.look['expo'] = .66; MS.board14(S, lt, scr); return S
def brd(S, dof=None): return done(S, MS.board_ground(), dof)
def MN(c, lt):
    S = V4.scene_int(c, lt); MS.mansion(S, lt); return S
def mnd(S, dof=None): return done(S, MS.mansion_ground(), dof)
def KR(c, lt):
    S = V4.scene_int(c, lt); MS.kids_now(S, lt); return S
def krd(S, dof=None): return done(S, MS.kids_ground(), dof)
def hand(h, side='r', off=(0, 0, 0)):
    return tuple(np.asarray(h['hand_' + side], np.float32) + h['R_' + side] @ V(*off))
def ST(P, st): return padd(P, I.settle(st, 0))
NT = MS.NT; KBD = MS.KBD
def typing_at(nm, pos, yaw, kb, t, fast=1.0):
    P = pz(head=(.3, 0, 0), torso=(.12, 0), handL='flat', handR='flat')
    s = .025 * math.sin(t * 17 * fast); s2 = .025 * math.sin(t * 13 * fast + 1)
    P = I.reach(nm, pos, yaw, P, 'r', (kb[0] + .17, kb[1] + .05 + abs(s), kb[2]))
    P = I.reach(nm, pos, yaw, P, 'l', (kb[0] - .17, kb[1] + .05 + abs(s2), kb[2]))
    return P
def pad(S, h):
    """game controller held in both hands"""
    a = np.asarray(hand(h, 'r', (0, 0, .05))); b = np.asarray(hand(h, 'l', (0, 0, .05)))
    MS.controller(S, tuple((a + b) / 2), Ry(0.0))
def PADP(nm, pos, yaw=0.0, bob=0.0):
    P = pz(handR='grab', handL='grab', head=(.2, 0, 0))
    P = I.reach(nm, pos, yaw, P, 'r', (pos[0] + .13, 1.55 + bob, pos[2] + .45))
    return I.reach(nm, pos, yaw, P, 'l', (pos[0] - .13, 1.55 + bob, pos[2] + .45))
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
def screenpan(img, pim, k, y=.25, wf=.84, col=(120, 200, 255)):
    """a screen image (PIL texture) floating as a big glowing panel, centre y (fraction of height); k 0..1 scale-in"""
    if k <= .01: return img
    H_, W_ = img.shape[:2]; kk = back(cl(k)) if k < 1 else 1.0
    w = int(W_ * wf * (.6 + .4 * kk)); h = int(w * pim.size[1] / pim.size[0])
    pil = Image.fromarray(img).convert('RGBA')
    p2 = pim.convert('RGBA').resize((w, h), Image.LANCZOS)
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), int(w * .04), fill=int(255 * cl(k * 2)))
    lay = Image.new('RGBA', pil.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    x0 = (W_ - w) // 2; y0 = int(H_ * y - h / 2); bw = max(4, W_ // 180)
    d.rounded_rectangle((x0 - bw * 2, y0 - bw * 2, x0 + w + bw * 2, y0 + h + bw * 2), int(w * .05), fill=(10, 14, 30, int(200 * cl(k * 2))), outline=col + (int(255 * cl(k * 2)),), width=bw)
    pil = Image.alpha_composite(pil, lay); pil.paste(p2, (x0, y0), m)
    return np.array(pil.convert('RGB'))
def stex(scr): return MS.scr_tex(scr)
def PIL_(scr):
    t = stex(scr)
    return t if isinstance(t, Image.Image) else Image.fromarray((np.asarray(t)[..., :3] * (255 if np.asarray(t).max() <= 1.01 else 1)).astype(np.uint8))

def hook_shot(lt, k, hook=True, c=None, tl=None):
    """FRAME 0 / LOOP: Notch at night presses ENTER on the laptop -> cash explodes out of the laptop"""
    c = c or cam(k, ((.55, 3.15, 2.25), (0, 2.25, -2.2), 42), ((.45, 3.1, 1.9), (0, 2.3, -2.2), 40), pb=1.0)
    S = RM(c, lt, ('tweet', 1.0))
    pr = .03 * max(0, math.sin(min(lt, .25) / .25 * PI)) if lt >= 0 else 0.0
    P = pz(handR='open', handL='grab', head=(.12, 0, 0), torso=(.1, 0), armL=(.4, .3, .6))
    P = I.reach('notch', NT, 0.0, P, 'r', (KBD[0] + .2, KBD[1] + .05 - pr, KBD[2]))
    h = guy(S, 'notch', NT, 0.0, P=P, expr='shock' if lt < 1.2 else 'excited', look=(0, -.15))
    I.money_burst(S, (MS.LAP[0], -.3, MS.LAP[2] + .1), lt + .35, -.18, n=60, power=.45)
    I.money_rain(S, (0, 0, -1.4), lt, n=22, w=3.4)
    img = rmd(S, dof=(3.2, .05))
    if hook: img = hooktext(img, [('ONE TWEET =', WHT), ('$2.5 BILLION?!', YEL)], lt if tl is None else tl, y=.11, settle=False)
    return img

# ================================================================== s01 This tweet sold a video game for two and a half billion dollars.
@shot('s01')
def s01(u, lt, Tn):
    t1 = Wd('s01', 'billion', 2.7) - .25
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0: return hook_shot(lt, k)
    c = ccu(NT, k, -.3, y=2.75, ty=.05); S = RM(c, lt, ('tweet', 1.0))
    P = pz(armR=(2.2, .3, .8), handR='open', armL=(2.2, .3, .8), handL='open', head=(-.1, 0, 0))
    guy(S, 'notch', NT, 0.0, P=ST(P, st), expr='laugh')
    I.money_rain(S, (0, 0, -1.6), lt, n=36, w=4.0)
    img = rmd(S, dof=(2.7, .06))
    return screenpan(img, PIL_(('tweet', 1.0)), st / .2, y=.19, wf=.78)

# ================================================================== s02 The game? Minecraft. And you've probably played it.
@shot('s02')
def s02(u, lt, Tn):
    t1 = Wd('s02', 'and', 1.6) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((0, 3.2, 5.6), (0, 2.6, -3.0), 44), ((0, 3.0, 4.4), (0, 2.7, -3.0), 40), pb=1.0); S = KR(c, lt)
        for nm, x, yw in (('kidA', -.8, .25), ('kidB', .8, -.25)):
            h = guy(S, nm, (x, 0, -1.2), yw, P=PADP(nm, (x, 0, -1.2), yw, .03 * math.sin(lt * 9 + x)), expr='laugh')
            pad(S, h)
        img = krd(S)
        return holo(img, S, (0, 5.6, -3.0), pan_big('', 'MINECRAFT', None, GRN, WHT, '', None, 90), (460, 120), k=st / .12, col=GRN)
    c = ccu((-.3, 0, -.2), k, .3, y=2.2, ty=.1); S = KR(c, lt)
    P = pz(armR=(1.5, -.1, .3), handR='open', armL=(.5, .3, .6), handL='grab', head=(0, .05, 0))
    h = guy(S, 'kidA', (-.3, 0, -.2), 0.0, P=ST(P, st), expr='laugh', talk=True)
    MS.controller(S, hand(h, 'l', (0, 0, .05)))
    return krd(S, dof=(2.6, .06))

# ================================================================== s03 Sweden. A programmer called Markus, nicknamed Notch, codes at night.
@shot('s03')
def s03(u, lt, Tn):
    t1 = Wd('s03', 'a', .69) - .05; t2 = Wd('s03', 'nicknamed', 2.27) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = cam(k, ((-1.5, 4.4, 7.4), (0, 3.4, -3.0), 50), ((-.8, 3.8, 6.2), (0, 3.0, -2.6), 46), pb=1.0); S = RM(c, lt, 'code')
        guy(S, 'notch', NT, 0.0, P=typing_at('notch', NT, 0.0, KBD, lt), expr='think')
        img = rmd(S)
        return datehit(img, 'SWEDEN · 2009', st - .02, .2, YEL, 1.6)
    if i == 1:
        c = mid(k, NT, .5, 5.0, 3.0, 38, 2.55); S = RM(c, lt, 'code')
        guy(S, 'notch', NT, 0.0, P=typing_at('notch', NT, 0.0, KBD, lt), expr='think', look=(0, -.4))
        return rmd(S, dof=(5.0, .05))
    c = ccu(NT, k, .35, y=2.75, ty=.1); S = RM(c, lt, 'code')
    guy(S, 'notch', NT, 0.0, P=typing_at('notch', NT, 0.0, KBD, lt), expr='smug', look=(.2, -.2))
    img = rmd(S, dof=(2.8, .06))
    return holo(img, S, (0, 4.1, -2.25), pan_big('', 'NOTCH', None, YEL, YEL, '', None, 90), (420, 120), k=st / .12, col=YEL)

# ================================================================== s04 In about a week, he builds a tiny game. A world made of blocks.
@shot('s04')
def s04(u, lt, Tn):
    t1 = Wd('s04', 'a', 2.34, 2) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((1.4, 3.2, 2.4), (0, 2.4, -2.2), 40), ((-1.2, 3.1, 2.2), (0, 2.4, -2.2), 38), pb=1.0); S = RM(c, lt, 'blocks')
        guy(S, 'notch', NT, 0.0, P=typing_at('notch', NT, 0.0, KBD, lt, 1.8), expr='determined', look=(0, -.4))
        img = rmd(S, dof=(3.4, .05))
        def pan(Pn): Pn.big(Pn.w / 2, 70, 'DAY ' + counter(1, 7, st, max(sd * .8, .3)), 80, YEL)
        return holo(img, S, (0, 4.2, -2.25), pan, (420, 130), k=st / .12, col=YEL, top=10)
    # WAOUH: Notch inside the world of blocks, crane up + orbit
    c = cam(k, ((1.0, 3.0, 3.8), (0, 2.6, 0), 42), ((3.4, 8.0, 10.5), (0, 2.0, -3.0), 50), pb=1.0)
    S = BW(c, lt)
    P = A(st, [(0, REST), (.15, pz(armR=(2.5, .85, .3), handR='open', armL=(2.5, .85, .3), handL='open', head=(-.2, 0, 0)))])
    guy(S, 'notch', (0, 0, 0), .2, P=P, expr=I.expr_blend(st, [(0, 'shock'), (.5, 'excited')]))
    return bwd(S)

# ================================================================== s05 No story. No goal. Just dig, and build.
@shot('s05')
def s05(u, lt, Tn):
    t1 = Wd('s05', 'just', 1.5) - .1; t2 = Wd('s05', 'and', 2.25) - .05
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = ccu((0, 0, 0), k, .3, y=2.8, ty=.0); S = BW(c, lt)
        guy(S, 'notch', (0, 0, 0), 0.0, P=ST(pz(shrug=.8, armL=(.7, -.6, 1.3), armR=(.7, .6, 1.3), handL='open', handR='open', head=(0, .15, .1)), st), expr='happy')
        img = bwd(S, dof=(2.8, .06))
        return holo(img, S, (0, 4.2, 0), pan_big('', 'NO GOAL', None, RED, WHT, '', None, 90), (420, 120), k=st / .12, col=RED)
    if i == 1:
        BX = (.55, .5, .95)
        hit = cl((st - .35) / .1)
        c = mid(k, (0, 0, 0), 3.0, 5.0, 2.6, 42, 1.4)
        extra = [] if hit >= 1 else [(BX, 1.0, 'grass')]
        S = BW(c, lt, extra)
        e = cl(st / .35)
        P = pz(handR='grab', handL='grab', head=(.3, 0, 0), torso=(.2, 0))
        P = I.reach('notch', (0, 0, -.2), .3, P, 'r', (.25, 1.85 - .45 * e, .40))
        P = I.reach('notch', (0, 0, -.2), .3, P, 'l', (.05, 2.10 - .35 * e, .15))
        h = guy(S, 'notch', (0, 0, -.2), .3, P=pv(P, head=(.1, 0, 0)), expr='determined', look=(.2, -.3))
        a = np.asarray(hand(h, 'l')); b = np.asarray(hand(h, 'r'))
        dv = (b - a) / max(np.linalg.norm(b - a), 1e-4)
        MS.shovel(S, tuple(a - dv * .1), tuple(b + dv * .55))
        if hit >= 1:
            rng = random.Random(4); u_ = st - .45
            for j in range(10):
                d_ = V(rng.uniform(-1, 1), rng.uniform(.6, 1.6), rng.uniform(-.5, 1))
                p_ = V(*BX) + d_ * u_ * 1.6 + V(0, -4.0 * u_ * u_, 0)
                if p_[1] > .1: MS.cube(S, tuple(p_), .16, ('dirt', 'grass')[j % 2])
        return bwd(S, dof=(4.4, .05))
    # build: Notch places a stone block on top of a small stack
    c = mid(k, (0, 0, 0), 3.2, 3.6, 3.0, 44, 1.7)
    down = ease(cl(st / .35))
    BP = (.0, 1.5 + .45 * (1 - down), .95)
    S = BW(c, lt, [((0, .5, .95), 1.0, 'stone')] + ([] if down < 1 else [(BP, 1.0, 'stone')]))
    P = pz(handR='grab', handL='grab', head=(.3, 0, 0), torso=(.2, 0))
    P = I.reach('notch', (0, 0, -.35), 0.0, P, 'r', (BP[0] + .52, BP[1], BP[2] - .1))
    P = I.reach('notch', (0, 0, -.35), 0.0, P, 'l', (BP[0] - .52, BP[1], BP[2] - .1))
    guy(S, 'notch', (0, 0, -.35), 0.0, P=P, expr='happy', look=(0, -.6))
    if down < 1: MS.cube(S, BP, 1.0, 'stone')
    return bwd(S, dof=(4.4, .05))

# ================================================================== s06 He sells it online for about ten euros, before it's even finished.
@shot('s06')
def s06(u, lt, Tn):
    t1 = Wd('s06', 'before', 2.2) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = mid(k, NT, -.5, 5.2, 3.0, 38, 2.5); S = RM(c, lt, 'shop')
        guy(S, 'notch', NT, 0.0, P=typing_at('notch', NT, 0.0, KBD, lt), expr='smug', look=(0, -.4))
        img = rmd(S, dof=(5.2, .05))
        return screenpan(img, PIL_('shop'), st / .2, y=.24)
    c = ccu(NT, k, .3, y=2.75, ty=.1); S = RM(c, lt, 'shop')
    guy(S, 'notch', NT, 0.0, P=ST(pz(shrug=.9, armL=(.7, -.6, 1.3), armR=(.7, .6, 1.3), handL='open', handR='open', head=(0, .2, .15)), st), expr='laugh')
    img = rmd(S, dof=(2.8, .06))
    return holo(img, S, (0, 4.1, -2.25), pan_big('', 'NOT FINISHED', None, YEL, YEL, '', None, 80), (460, 120), k=st / .12, col=YEL)

# ================================================================== s07 And people go crazy. Thousands buy it. Then millions.
@shot('s07')
def s07(u, lt, Tn):
    t1 = Wd('s07', 'thousands', 1.77) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = two(k, 8.2, .2, 2.8, 44, -.6, 0); S = KR(c, lt)
        for nm, pp, yy, P in I.group_jump(['fan1', 'kidA', 'fan2'], (0, 0, -.6), st, .1, gap=1.0):
            guy(S, nm, pp, yy, P=P, expr='laugh')
        I.confetti(S, (0, 0, -1.6), st, .15)
        return krd(S)
    c = ccu(NT, k, -.3, y=2.75, ty=.1); S = RM(c, lt, ('sales', 1000 + 999000 * ease(cl(st / (sd * .85)))))
    guy(S, 'notch', NT, 0.0, P=ST(pz(armR=(2.6, .4, .3), handR='fist', armL=(.5, .3, .6), head=(-.15, 0, 0)), st), expr='laugh')
    I.money_rain(S, (0, 0, -1.6), lt, n=30, w=4.0)
    img = rmd(S, dof=(2.8, .06))
    return screenpan(img, PIL_(('sales', int(1000 + 999000 * ease(cl(st / (sd * .85)))))), st / .15, y=.22)

# ================================================================== s08 Notch quits his job, starts a company, and becomes a gaming legend.
@shot('s08')
def s08(u, lt, Tn):
    t1 = Wd('s08', 'starts', 1.21) - .1; t2 = Wd('s08', 'becomes', 2.35) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        # quits: walks out of the office carrying his box
        c = cam(k, ((-1.0, 3.0, 6.2), (-1.2, 2.4, -.6), 42), ((1.6, 2.9, 5.6), (1.2, 2.4, .2), 40), pb=1.0); S = OF(c, lt)
        p, y, P = I.walk(st, 0, sd, (-1.6, 0, -.6), (1.4, 0, .4))
        P = pv(P, armL=(1.1, -.5, 1.0), armR=(1.1, .5, 1.0), handL='open', handR='open')
        h = guy(S, 'notch', p, y, P=P, expr='happy')
        a = np.asarray(hand(h, 'l')); b = np.asarray(hand(h, 'r')); m_ = (a + b) / 2
        S.rs.pbox(V(*m_) + V(0, .05, 0), V(.36, .2, .22), M('#b8864a', .15), Ry(y))
        S.rs.ell(V(*m_) + V(0, .3, 0), V(.12, .1, .1), M('#3a8a3a', .1))
        return ofd(S)
    if i == 1:
        c = two(k, 7.4, 0, 2.9, 44, -.4, 0); S = OF(c, lt)
        for nm, pp, yy, P in I.high_five('notch', 'dev1', (-.4, 0, -.4), st, .45, d=1.0):
            kk = ease(cl((st - .15) / .3))
            if kk > 0: P = pmix(P, I.reach(nm, pp, yy, P, 'r', (-.4, 3.2, -.1)), kk)
            guy(S, nm, pp, yy, P=P, expr='laugh')
        guy(S, 'dev2', (1.9, 0, -1.2), -.4, P=A(st, [(0, REST), (.3, pz(armR=(2.6, .5, .3), handR='fist', armL=(.4, .3, .6)))]), expr='laugh')
        img = ofd(S)
        return I.high_five_flash(img, st, .45)
    c = ccu((0, 0, -.4), k, .3, y=2.8, ty=.1); S = OF(c, lt)
    guy(S, 'notch', (0, 0, -.4), 0.0, P=ST(pz(armR=(2.5, .8, .3), handR='fist', armL=(2.5, .8, .3), handL='fist', head=(-.15, 0, 0)), st), expr='laugh')
    I.confetti(S, (0, 0, -1.0), st, .05)
    img = ofd(S, dof=(2.8, .06))
    return holo(img, S, (0, 4.2, -.4), pan_big('', 'LEGEND', None, YEL, YEL, '', None, 96), (420, 120), k=st / .12, col=YEL)

# ================================================================== s09 But fame gets heavy. Millions of fans... and haters.
@shot('s09')
def s09(u, lt, Tn):
    t1 = Wd('s09', 'millions', 1.26) - .1; t2 = Wd('s09', 'and', 2.54) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = cam(k, ((.3, 3.6, 3.6), (0, 2.4, -2.2), 42), ((.2, 3.3, 2.8), (0, 2.4, -2.2), 40), pb=1.0); S = RM(c, lt, 'code')
        guy(S, 'notch', NT, 0.0, P=pz(shrug=-.5, armL=(.3, .2, .4), armR=(.3, .2, .4), head=(.4, 0, 0), torso=(.15, 0)), expr='sad', look=(0, -.6))
        img = rmd(S, dof=(3.6, .05))
        return grey(img, .35)
    if i == 1:
        c = two(k, 7.4, 0, 2.6, 42, -.4, 0); S = KR(c, lt)
        for nm, x, yw in (('fan1', -.75, .2), ('fan2', .75, -.2)):
            guy(S, nm, (x, 0, -.4), yw, P=A(st, [(0, REST), (.1, pz(armR=(2.7, .5, .2), handR='open', armL=(2.7, .5, .2), handL='open'))]), expr='laugh')
        img = krd(S)
        return bubble(img, S, (0, 4.0, -.4), 'WE LOVE YOU!', k=st / .12, col=GRN, sz=40)
    c = ccu(NT, k, .3, y=2.7, ty=.0); S = RM(c, lt, 'hate')
    guy(S, 'notch', NT, 0.0, P=pz(shrug=-.5, armL=(.3, .2, .4), armR=(.3, .2, .4), head=(.3, 0, 0), torso=(.12, 0)), expr='sad', look=(0, -.4))
    img = rmd(S, dof=(2.6, .06))
    img = flash(img, .4 * max(0, 1 - st / .2), (255, 40, 40))
    return screenpan(img, PIL_('hate'), st / .15, y=.2, col=(255, 70, 70))

# ================================================================== s10 So one night in twenty fourteen, he tweets: anyone want to buy my share, so I can move on with my life?
@shot('s10')
def s10(u, lt, Tn):
    t1 = Wd('s10', 'he', 1.8) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((-1.6, 4.2, 6.6), (0, 3.2, -3.0), 48), ((-.9, 3.6, 5.4), (0, 2.9, -2.6), 44), pb=1.0); S = RM(c, lt, ('tweet', 0.0))
        guy(S, 'notch', NT, 0.0, P=typing_at('notch', NT, 0.0, KBD, lt, .5), expr='sad', look=(0, -.4))
        img = rmd(S)
        return datehit(img, '2014', st - .02, .2, YEL, 1.4)
    kt = cl((st - .15) / (sd * .82))
    c = ccu(NT, k, .3, y=2.7, ty=.05); S = RM(c, lt, ('tweet', kt))
    guy(S, 'notch', NT, 0.0, P=typing_at('notch', NT, 0.0, KBD, lt), expr='determined', look=(0, -.45))
    img = rmd(S, dof=(2.7, .06))
    return screenpan(img, PIL_(('tweet', kt)), st / .15, y=.22)

# ================================================================== s11 And Microsoft sees it.
EX = (-1.3, 0, -2.6)
@shot('s11')
def s11(u, lt, Tn):
    k = cl(lt / Tn)
    c = ccu(EX, k, -.35, y=2.8, ty=.1); S = BR(c, lt, 'tweet')
    P = typing_at('exec14', EX, 0.0, (-1.3, 1.29, -1.85), lt, .4)
    h = guy(S, 'exec14', EX, 0.0, P=P, expr=I.expr_blend(lt, [(0, 'think'), (.35, 'shock'), (.9, 'smug')]), look=(-.3, -.3))
    img = brd(S, dof=(2.8, .06))
    return bubble(img, S, (EX[0], 4.0, EX[2]), '!!', k=(lt - .3) / .1, col=YEL, sz=56)

# ================================================================== s12 Three months later, Minecraft is sold for two and a half billion dollars.
@shot('s12')
def s12(u, lt, Tn):
    t1 = Wd('s12', 'minecraft', .99) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((-1.6, 3.6, 8.4), (-.9, 2.6, .4), 46), ((-.8, 3.3, 7.4), (-.4, 2.6, .4), 44), pb=1.0); S = BR(c, lt, 'tweet')
        p, y, P = I.walk(st, 0, sd, (-2.4, 0, 1.0), (-1.1, 0, .5))
        guy(S, 'notch', p, y, P=P, expr='nervous')
        guy(S, 'exec14', (.2, 0, .3), -.6, P=pz(armR=(.9, .3, .9), handR='open'), expr='smug')
        return brd(S)
    c = cam(k, ((-.5, 3.2, 5.6), (0, 2.6, -.2), 42), ((.4, 3.0, 4.6), (0, 2.6, -.2), 40), pb=1.0); S = BR(c, lt, 'deal')
    for nm, pp, yy, P in I.handshake('notch', 'exec14', (0, 0, .2), st):
        guy(S, nm, pp, yy, P=P, expr='laugh' if nm == 'notch' else 'smug')
    I.money_burst(S, (0, 2.2, .2), st, .3, n=50)
    img = brd(S)
    def pan(Pn): Pn.big(Pn.w / 2, 75, '$' + counter(0, 2500000000, st, max(sd * .7, .3)), 64, GRN)
    return holo(img, S, (0, 4.6, .2), pan, (500, 140), k=st / .12, col=GRN, top=10)

# ================================================================== s13 Notch walks away... and buys a seventy million dollar mansion, beating Beyoncé and Jay-Z.
@shot('s13')
def s13(u, lt, Tn):
    t1 = Wd('s13', 'and', 1.22) - .1; t2 = Wd('s13', 'beating', 3.45) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = cam(k, ((.2, 4.0, 7.8), (-.6, 2.4, -1.0), 48), ((1.4, 3.8, 6.8), (.8, 2.4, -1.0), 46), pb=1.0); S = MN(c, lt)
        p, y, P = I.walk(st, 0, sd, (-1.4, 0, 1.4), (1.0, 0, .2), 0.0)
        guy(S, 'notch', p, y, P=pv(P, head=(-.2, .3, 0)), expr='excited')
        return mnd(S)
    if i == 1:
        c = two(k, 6.6, .2, 2.8, 42, .2, .9); S = MN(c, lt)
        for nm, pp, yy, P in I.handshake('realtor', 'notch', (.9, 0, .2), st):
            h = guy(S, nm, pp, yy, P=P, expr='happy' if nm == 'realtor' else 'laugh')
            if nm == 'realtor': MS.keys(S, hand(h, 'r', (0, -.06, .08)))
        img = mnd(S)
        def pan(Pn):
            Pn.big(Pn.w / 2, 75, '$' + counter(1000000, 70000000, st, max(sd * .6, .3)), 64, GRN)
            if st > sd * .6: Pn.big(Pn.w / 2, 160, 'SOLD!', 44, YEL)
        return holo(img, S, (.9, 4.5, .2), pan, (480, 200), k=st / .12, col=GRN, top=10)
    c = ccu((1.0, 0, .2), k, -.3, y=2.8, ty=.1); S = MN(c, lt)
    guy(S, 'notch', (1.0, 0, .2), 0.0, P=ST(pz(armR=(2.6, .4, .3), handR='fist', armL=(.5, .3, .6), head=(-.12, 0, 0)), st), expr='laugh')
    img = mnd(S, dof=(2.8, .06))
    return holo(img, S, (1.0, 4.3, .2), pan_big('', 'OUTBID BEYONCÉ & JAY-Z', None, YEL, WHT, '', None, 60), (520, 120), k=st / .12, col=YEL)

# ================================================================== s14 It even has a wall of candy. Seriously.
CN = (-3.25, 0, -3.3)
@shot('s14')
def s14(u, lt, Tn):
    t1 = Wd('s14', 'seriously', 1.64) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    D = MS.DISP[1]; SP = (D[0], D[1] + .18, D[2] - .3)
    if i == 0:
        c = cam(k, ((-2.4, 3.9, 2.2), (-3.5, 2.5, -3.0), 42), ((-2.7, 3.7, 1.3), (-3.5, 2.45, -3.0), 38), pb=1.0); S = MN(c, lt)
        P = pz(handR='open', armL=(.5, .3, .6), head=(.35, -.1, 0), torso=(.12, 0))
        P = I.reach('notch', CN, 0.0, P, 'r', (SP[0] + .03, SP[1] - .12, SP[2] - .02))
        h = guy(S, 'notch', CN, 0.0, P=P, expr='laugh', look=(0, -.6))
        hp = np.asarray(hand(h, 'r', (0, .02, .02)))
        rng = random.Random(2)
        for j in range(9):
            ph = (st * 2.2 + j / 9) % 1
            S.rs.ell(V(SP[0] + rng.uniform(-.03, .03), SP[1] - .04 - ph * (SP[1] - .04 - hp[1]), SP[2] + rng.uniform(-.03, .03)), V(.045, .045, .045), M(MS.CANDYC[j % 6], .4))
        for j in range(min(8, int(st * 6))): S.rs.ell(V(hp[0] + .05 * math.cos(j * 2.1), hp[1] + .05 + .02 * (j % 2), hp[2] + .05 * math.sin(j * 2.1)), V(.045, .045, .045), M(MS.CANDYC[j % 6], .4))
        return mnd(S, dof=(3.6, .05))
    c = ccu(CN, k, .45, y=2.95, ty=.0, d0=2.6, d1=2.3); S = MN(c, lt)
    eat = ease(cl(st / .3))
    P = pz(handR='grab', armL=(.5, .3, .6), head=(-.05, 0, 0))
    P = pmix(pz(armR=(1.0, .1, .9), handR='grab'), I.reach('notch', CN, 0.0, P, 'r', (CN[0] + .12, 2.62, CN[2] + .42)), eat)
    h = guy(S, 'notch', CN, 0.0, P=ST(P, st), expr='happy', mouth=.5 * eat)
    for j in range(3): S.rs.ell(V(*hand(h, 'r', (0, .03 * j - .03, .06))), V(.045, .045, .045), M(MS.CANDYC[j], .4))
    img = mnd(S, dof=(2.6, .06))
    return bubble(img, S, (CN[0], 3.9, CN[2]), 'SERIOUSLY.', k=(st - .1) / .12, col=YEL, sz=42)

# ================================================================== s15 Today, Minecraft has sold over three hundred million copies. The best-selling game ever.
@shot('s15')
def s15(u, lt, Tn):
    t1 = Wd('s15', 'the', 3.51) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = two(k, 6.2, -.2, 2.7, 42, -.4, 0); S = KR(c, lt)
        for nm, pp, yy, P in I.high_five('kidA', 'kidB', (0, 0, -.4), st, .8, d=.9):
            kk = ease(cl((st - .5) / .3))
            if kk > 0: P = pmix(P, I.reach(nm, pp, yy, P, 'r', (0, 2.5, -.15)), kk)
            guy(S, nm, pp, yy, P=P, expr='laugh')
        img = krd(S)
        img = I.high_five_flash(img, st, .8)
        def pan(Pn): Pn.big(Pn.w / 2, 75, counter(1000000, 300000000, st, max(sd * .75, .3)) + '+', 66, GRN)
        img = holo(img, S, (0, 4.5, -.4), pan, (480, 140), k=st / .12, col=GRN, top=10)
        return img
    c = two(k, 8.8, .2, 2.7, 44, -.4, 0); S = KR(c, lt)
    for nm, pp, yy, P in I.group_jump(['kidA', 'fan1', 'kidB'], (0, 0, -.4), st, .05, gap=1.0):
        guy(S, nm, pp, yy, P=P, expr='laugh')
    I.confetti(S, (0, 0, -1.4), st, .05)
    img = krd(S)
    return holo(img, S, (0, 5.3, -.4), pan_big('', '#1 GAME EVER', None, YEL, YEL, '', None, 84), (460, 120), k=st / .12, col=YEL, top=10)

# ================================================================== s16 And Microsoft only showed up because of... -> LOOP to frame 0
@shot('s16')
def s16(u, lt, Tn):
    t1 = Wd('s16', 'showed', 1.01) - .05
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = ccu(EX, k, -.35, y=2.8, ty=.1); S = BR(c, lt, 'tweet')
        guy(S, 'exec14', EX, 0.0, P=ST(pz(armR=(1.1, -1.2, .3), handR='open', armL=(.4, .3, .6), head=(0, -.4, 0)), st), expr='smug', look=(-.6, 0))
        return brd(S, dof=(2.8, .06))
    kk = cl(st / sd)
    c = cam(kk, ((.75, 3.25, 2.8), (0, 2.3, -2.2), 44), ((.55, 3.15, 2.25), (0, 2.25, -2.2), 42), pb=1.0)
    return hook_shot(lt - Tn, 0.0, hook=(Tn - lt < .55), c=c, tl=0.0)
