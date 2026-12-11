# ================================================================== ep20 Barbie (v5 "PERCER"): cast, props, sets, shots
import choc_sets as CH
PM.CAST.update({
 'ruth':    dict(skin='#f0c8a4', hair='#4a2a1a', top='#d8304a', pants='#2a2a3a', shoes='#2a1a1a', glasses=False, hairstyle='long', beard=None, detail='crew', trim='#f4f0e4', h=.92, w=.9, jaw=.9, seed=2001),
 'elliot':  dict(skin='#e8bc98', hair='#3a2a20', top='#3a4a6a', pants='#2a2a34', shoes='#141418', glasses=True, hairstyle='slick', beard=None, tie='#c8302a', tuck=True, h=1.0, w=1.0, jaw=1.02, seed=2002),
 'barbara': dict(skin='#f0c8a4', hair='#6a4020', top='#ff8ac0', pants='#3a4a8a', shoes='#d8282a', glasses=False, hairstyle='long', beard=None, detail='crew', h=.7, w=.82, jaw=.86, seed=2003),
 'kenkid':  dict(skin='#f0c8a4', hair='#5a3a1e', top='#3a8ad8', pants='#2a2a3a', shoes='#e8e8ea', glasses=False, hairstyle='spiky', beard=None, detail='crew', h=.72, w=.84, jaw=.88, seed=2004),
 'exec1':   dict(skin='#e4b494', hair='#2a2a2e', top='#4a4a52', pants='#2a2a30', shoes='#141418', glasses=True, hairstyle='slick', beard=None, tie='#2a6ad8', tuck=True, h=1.02, w=1.04, jaw=1.06, seed=2005),
 'exec2':   dict(skin='#d8a888', hair='#8a8a90', top='#5a4a3a', pants='#2a2a30', shoes='#141418', glasses=False, hairstyle='slick', beard=None, tie='#e8c040', tuck=True, h=.98, w=1.08, jaw=1.04, belly=1.1, seed=2006),
 'clerk':   dict(skin='#f0c8a8', hair='#c8a060', top='#2a6a4a', pants='#3a3428', shoes='#2a2018', glasses=True, hairstyle='slick', beard='mustache', detail='crew', h=.97, w=1.04, jaw=1.06, seed=2007),
 'lawyer':  dict(skin='#e4b898', hair='#1a1a1e', top='#1e2028', pants='#1e2028', shoes='#101014', glasses=True, hairstyle='slick', beard=None, tie='#8a2a2a', tuck=True, h=1.02, w=1.0, jaw=1.06, seed=2008),
 'buyer1':  dict(skin='#f0c8a8', hair='#c8a060', top='#5a5a62', pants='#2a2a30', shoes='#141418', glasses=False, hairstyle='wavy', beard=None, tie='#2a6ad8', tuck=True, h=1.02, w=1.0, jaw=1.04, seed=1908),
 'buyer2':  dict(skin='#c89070', hair='#1a1410', top='#8a3a2a', pants='#2a2a30', shoes='#141418', glasses=True, hairstyle='curly', beard=None, tie='#e8c040', tuck=True, h=1.0, w=1.04, jaw=1.02, seed=1909),
 'kidnow':  dict(skin='#c89070', hair='#1a1410', top='#ff7a1a', pants='#2a3a6a', shoes='#e8e8ea', glasses=False, hairstyle='curly', beard=None, detail='hoodie', h=.8, w=.86, jaw=.88, seed=710),
 'kidnow2': dict(skin='#f0c8a4', hair='#5a3a1e', top='#3aa0e8', pants='#3a3a44', shoes='#d8282a', glasses=False, hairstyle='long', beard=None, detail='hoodie', h=.78, w=.84, jaw=.86, seed=711),
})
PH.update(ruth=.3, elliot=1.1, barbara=2.2, kenkid=.8, exec1=1.7, exec2=.5, clerk=1.9, lawyer=.6, buyer1=.6, buyer2=2.4)
DPINK = '#ff4fa0'; BLOND = '#f6d66a'

# ---------------- textures
def _tex20(kind):
    if kind == 'fair':
        W_, H_ = 1280, 720; im = Image.new('RGB', (W_, H_), (250, 230, 240)); d = ImageDraw.Draw(im)
        d.rectangle((0, 0, W_, 150), fill=(230, 60, 140))
        d.text((W_ / 2, 75), 'TOY FAIR', font=fnt(110, 'black'), fill=(255, 255, 255), anchor='mm')
        d.text((W_ / 2, 300), 'NEW YORK', font=fnt(130, 'black'), fill=(40, 40, 70), anchor='mm')
        d.text((W_ / 2, 500), '1959', font=fnt(170, 'black'), fill=(230, 60, 140), anchor='mm')
        return im
    if kind == 'movie':
        W_, H_ = 1280, 720; im = Image.new('RGB', (W_, H_), (255, 120, 190)); d = ImageDraw.Draw(im)
        for k in range(14): d.rectangle((k * 100, 0, k * 100 + 50, H_), fill=(255, 140, 200))
        d.text((W_ / 2, 260), '$1 BILLION', font=fnt(120, 'black'), fill=(255, 255, 255), anchor='mm', stroke_width=7, stroke_fill=(150, 20, 90))
        d.text((W_ / 2, 500), 'BOX OFFICE', font=fnt(90, 'black'), fill=(255, 240, 120), anchor='mm', stroke_width=6, stroke_fill=(150, 20, 90))
        return im
    if kind == 'mattel':
        im = Image.new('RGB', (1280, 240), (200, 30, 40)); d = ImageDraw.Draw(im)
        d.text((640, 120), 'TOY COMPANY · CALIFORNIA', font=fnt(74, 'black'), fill=(255, 240, 220), anchor='mm'); return im
    if kind == 'sales':
        W_, H_ = 1280, 720; im = Image.new('RGB', (W_, H_), (244, 240, 228)); d = ImageDraw.Draw(im)
        d.text((W_ / 2, 90), 'DOLLS', font=fnt(100, 'black'), fill=(40, 40, 44), anchor='mm')
        pts = [(120, 650), (360, 600), (600, 470), (840, 330), (1100, 180)]
        d.line(pts, fill=(230, 60, 140), width=26); d.polygon([(1160, 140), (1050, 160), (1120, 240)], fill=(230, 60, 140))
        return im
    if kind == 'shop':
        im = Image.new('RGB', (1100, 200), (255, 240, 246)); d = ImageDraw.Draw(im)
        d.rectangle((0, 0, 1100, 200), outline=(230, 60, 140), width=14)
        d.text((550, 100), 'SPIELWAREN · TOYS', font=fnt(86, 'black'), fill=(230, 60, 140), anchor='mm'); return im
    if kind == 'paperdoll':
        im = Image.new('RGBA', (200, 400), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.ellipse((70, 10, 130, 75), fill=(240, 200, 164, 255), outline=(60, 40, 40, 255), width=4)
        d.pieslice((62, 2, 138, 70), 180, 360, fill=(90, 50, 30, 255))
        d.polygon([(100, 75), (30, 300), (170, 300)], fill=(60, 140, 230, 255), outline=(30, 40, 80, 255))
        d.rectangle((70, 300, 85, 390), fill=(240, 200, 164, 255)); d.rectangle((115, 300, 130, 390), fill=(240, 200, 164, 255))
        d.line((60, 110, 20, 230), fill=(240, 200, 164, 255), width=12); d.line((140, 110, 180, 230), fill=(240, 200, 164, 255), width=12)
        return im
    if kind == 'comic':
        W_, H_ = 600, 420; im = Image.new('RGB', (W_, H_), (246, 242, 230)); d = ImageDraw.Draw(im)
        d.rectangle((0, 0, W_, 70), fill=(214, 30, 30)); d.text((W_ / 2, 35), 'NEWS', font=fnt(56, 'black'), fill=(255, 255, 255), anchor='mm')
        for k in range(3):
            x0 = 20 + k * 190; d.rectangle((x0, 100, x0 + 170, 300), outline=(30, 30, 30), width=5)
            d.ellipse((x0 + 60, 140, x0 + 110, 190), fill=(240, 200, 164)); d.pieslice((x0 + 52, 128, x0 + 118, 182), 180, 360, fill=(240, 210, 90))
            d.polygon([(x0 + 85, 190), (x0 + 50, 290), (x0 + 120, 290)], fill=(40, 40, 40))
            d.ellipse((x0 + 100, 108, x0 + 165, 140), fill=(255, 255, 255), outline=(30, 30, 30), width=3)
        for k in range(4): d.rectangle((20, 320 + k * 22, W_ - 20, 330 + k * 22), fill=(150, 150, 150))
        return im
    if kind == 'letter':
        im = Image.new('RGB', (400, 520), (248, 246, 240)); d = ImageDraw.Draw(im)
        d.text((200, 70), 'LAWSUIT', font=fnt(70, 'black'), fill=(200, 20, 30), anchor='mm')
        for k in range(9): d.rectangle((40, 150 + k * 36, 360 - (k % 3) * 40, 162 + k * 36), fill=(120, 120, 130))
        return im
    return Image.new('RGB', (64, 64), (200, 200, 200))
def tex20(kind): return stimg('ep20_' + kind, lambda: _tex20(kind))
_scr19 = scr
def scr(kind): return tex20(kind) if kind in ('fair', 'movie') else _scr19(kind)

# ---------------- props
def doll(S, p, s=1.0, dress=DPINK, hair=BLOND, ken=False, R=None, lilli=False):
    """generic 11-inch fashion doll standing, feet at base point p (no logo, no real costume design)"""
    O = V(*p); R = R if R is not None else np.eye(3, dtype=np.float32); u = s
    sk = '#f6d2b8'
    def P_(x, y, z=0.0): return O + R @ V(x * u, y * u, z * u)
    for sx in (-1, 1):
        S.rs.cap(P_(sx * .024, .02), P_(sx * .022, .2), .017 * u, M(sk if not ken else '#2a3a6a', .4))
        S.rs.ell(P_(sx * .024, .012, .012), V(.02, .013, .03) * u, M('#e83a8a' if not ken else '#2a2018', .5))
    if ken:
        S.rs.cap(P_(0, .2), P_(0, .3), .05 * u, M('#3a7ad8', .4))
        S.rs.cap(P_(0, .3), P_(0, .34), .045 * u, M('#3a7ad8', .4))
    else:
        S.rs.cvx(P_(0, .14), _cyl(.075 * u, .13 * u, 12, .036 * u), M(dress if not lilli else '#1a1a1e', .4), R)
        S.rs.cap(P_(0, .27), P_(0, .33), .036 * u, M(dress if not lilli else '#1a1a1e', .4))
    for sx in (-1, 1):
        S.rs.cap(P_(sx * .05, .33), P_(sx * .07, .2), .012 * u, M(sk, .4))
    S.rs.cap(P_(0, .34), P_(0, .37), .012 * u, M(sk, .4))
    S.rs.ell(P_(0, .41), V(.042, .052, .044) * u, M(sk, .4))
    if ken:
        S.rs.ell(P_(0, .435, -.006), V(.046, .035, .046) * u, M('#6a4020', .3))
    else:
        S.rs.ell(P_(0, .43, -.008), V(.05, .045, .05) * u, M(hair, .35))
        S.rs.cap(P_(0, .45, -.04), P_(0, .33, -.06), .022 * u, M(hair, .35))
        S.rs.ell(P_(0, .465, -.035), V(.022, .02, .022) * u, M(hair, .35))
    for sx in (-1, 1):
        S.rs.ell(P_(sx * .016, .415, .04), V(.008, .01, .004) * u, M('#2a4a8a', .6))
    S.rs.ell(P_(0, .39, .042), V(.012, .005, .003) * u, M('#e83a6a', .5))
def dollbox(S, p, s=1.0, dress=DPINK, lilli=False):
    """open-front display box with a doll inside; base point p"""
    O = V(*p); u = s
    sbox(S, tuple(O + V(0, .26 * u, -.07 * u)), (.13 * u, .26 * u, .01 * u), '#ffb0d4' if not lilli else '#e8e4dc', .3)
    for sx in (-1, 1): sbox(S, tuple(O + V(sx * .13 * u, .26 * u, 0)), (.01 * u, .26 * u, .07 * u), '#ff4fa0' if not lilli else '#2a2a30', .3)
    sbox(S, tuple(O + V(0, .015 * u, 0)), (.13 * u, .015 * u, .07 * u), '#ff4fa0' if not lilli else '#2a2a30', .3)
    sbox(S, tuple(O + V(0, .505 * u, 0)), (.13 * u, .015 * u, .07 * u), '#ff4fa0' if not lilli else '#2a2a30', .3)
    doll(S, tuple(O + V(0, .03 * u, 0)), .95 * u, dress, lilli=lilli)
def hdoll(S, h, side='r', s=1.0, **kw):
    """doll held by the waist in a hand"""
    a = np.asarray(hand(h, side, (0, -.02, .05)))
    doll(S, (a[0], a[1] - .23 * s, a[2]), s, **kw)
def paperdoll(S, h, side='r', s=1.0):
    a = np.asarray(hand(h, side, (0, .1, .06)))
    stbox(S, (a[0], a[1] + .02, a[2] + .02), (.1 * s, .2 * s, .004), '#ffffff', tex20('paperdoll'), em=.08)
def held_sheet(S, h, kind, side='r', s=1.0):
    a = np.asarray(hand(h, side, (0, .12, .07)))
    w = .3 * s; hh = .22 * s if kind == 'comic' else .32 * s
    stbox(S, (a[0], a[1] + hh * .7, a[2] + .02), (w, hh, .005), '#ffffff', tex20(kind), em=.12)

# ---------------- sets
def toyshop(S, t=0.0, many=True):
    """bright 1950s Swiss toy shop (Lucerne): pink-cream walls, big shop window onto an alpine town, shelves of doll boxes,
    counter with a pyramid of boxed dolls, pendant lamps"""
    V4.window_wall(S, -4.4, [(-3.6, 4.5, 1.6, 2.0)], col='#f2dce4', frame='#ffffff', curtains='#ff7ab0', glare=False, motes_t=t)
    V4.side_walls(S, '#ead0da'); V4.ceiling(S, 8.8, '#f8eef2')
    CH._alps_view(S, -6.0)
    def deco():
        stbox(S, (3.2, 6.9, -4.12), (2.4, .44, .02), '#ffffff', tex20('shop'), em=.35)
        for k in range(3):
            y = 2.2 + k * 1.2
            sbox(S, (3.4, y, -3.95), (2.4, .04, .32), '#ffffff', .3)
            for j in range(7):
                dollbox(S, (1.35 + j * .68, y + .04, -3.92), 1.35, ('#ff4fa0', '#3aa0e8', '#ffd23a', '#3ac88a')[(j + k) % 4])
        V4.string_lights(S, (-7.5, 8.0, -4.0), (7.5, 8.0, -4.0), 16, .4, t)
    snc(S, deco)
    sbox(S, (0, .7, -2.6), (2.6, .7, .45), '#f4f0ec', .3)
    sbox(S, (0, 1.43, -2.6), (2.7, .04, .5), '#ff7ab0', .4)
    if many:
        for r_ in range(3):
            for j in range(4 - r_): dollbox(S, (-1.55 + .44 * j + .22 * r_, 1.47 + .56 * r_, -2.65), 1.0, lilli=True)
    sbox(S, (1.7, 1.7, -2.7), (.35, .25, .3), '#c8a040', .8)
    F.SX.plant(S, (-6.4, 0, -3.0), 1.4, seed=11)
    pendant(S, (-1.6, 8.8, -1.4), 1.0, 1.0, '#ffe8d0', 3.6, '#ff7ab0'); pendant(S, (1.8, 8.8, -1.4), 1.0, 1.0, '#ffe8d0', 3.6, '#ff7ab0')
def shop_ground(): return V4.rug_ground(('#e8d8c8', '#e0d0c0'), ('#ff7ab0', '#ffe0ec'), rx=(-2.8, 2.8), rz=(-1.6, 2.4), tile=True)
def TS(c, lt, many=True, shake=0.0):
    S = V4.scene_int(c, lt, shake=shake); S.look = dict(V4.LOOK_INT, expo=.92); toyshop(S, lt, many); return S
def tsd(S, dof=None): return done(S, shop_ground(), dof)

def HOME(c, lt):
    S = V4.scene_int(c, lt); S.look = dict(V4.LOOK_INT, expo=.85); home50(S, lt, False, 0.0, False, True); return S

NODESK = [False]
def _deskbox(S, p, s=1.0, col='#ffd23a', lid=None, open_=False, fill=None):
    if NODESK[0]: return
    dollbox(S, (p[0], p[1], p[2]), 1.0, (DPINK, '#3aa0e8')[int(abs(p[0]) * 10) % 2])
def _nodough(S, p, col=None, s=1.0, squish=0.0): pass
def scr_m(kind):
    if kind == 'kutol': return tex20('mattel')
    if kind in ('sales',): return tex20(kind)
    return tex(kind)
def OFF20(c, lt, kind='sales'):
    S = V4.scene_int(c, lt); S.look = dict(V4.LOOK_INT, expo=.95)
    g = office50.__globals__; old = (g['tex'], g['can'], g['dough']); g['tex'] = scr_m; g['can'] = _deskbox; g['dough'] = _nodough
    try: office50(S, lt, kind)
    finally: g['tex'], g['can'], g['dough'] = old
    return S
def KN20(c, lt):
    S = V4.scene_int(c, lt); S.look = dict(V4.LOOK_INT, expo=.95); MS.kids_now(S, lt)
    for j, x in enumerate((-1.9, -1.3, 1.3, 1.9)): dollbox(S, (x, 0, -1.4 + .3 * (j % 2)), 2.2, ('#ff4fa0', '#3aa0e8', '#ffd23a', '#3ac88a')[j])
    return S

# ---------------- hook (frame 0 / loop)
R0 = (-.3, 0, .55)
def RUTHHOLD(lt):
    P = pz(handR='grab', armL=(1.2, .5, 1.5), handL='point', head=(-.12, -.15, .05), shrug=.5, lean=(-.04, 0.))
    return I.reach('ruth', R0, .15, P, 'r', (R0[0] + .4, 2.35 + .03 * math.sin(lt * 3), R0[2] + .48))
def hook_shot(lt, k, hook=True, c=None, tl=None):
    """FRAME 0 / LOOP: bright pink Swiss toy shop, shelves of boxed dolls; Ruth big in the foreground, shocked-excited,
    holding up a blonde fashion doll and pointing at it"""
    c = c or cam(k, ((-.05, 2.62, 3.75), (-.1, 2.45, -2.4), 44), ((-.15, 2.58, 3.4), (-.12, 2.47, -2.4), 43), pb=1.0)
    S = TS(c, lt)
    h = guy(S, 'ruth', R0, .15, P=RUTHHOLD(lt), expr='excited', mouth=.6, eyes='wide', blink=0.0)
    hdoll(S, h, 'r', 1.45)
    img = tsd(S, dof=(2.6, .05))
    if hook: img = hooktext(img, [('COPIED FROM', WHT), ('A JOKE GIFT?!', YEL)], lt if tl is None else tl, y=.11, settle=False)
    return img

# ================================================================== s01 Barbie was copied from a joke gift for grown-ups. Seriously.
@shot('s01')
def s01(u, lt, Tn):
    t1 = Wd('s01', 'seriously', 2.6) - .1
    kk = cl(lt / max(Tn, .1))
    if lt < t1: return hook_shot(lt, kk)
    img = hook_shot(lt, kk, hook=False)
    return hooktext(img, [('SERIOUSLY.', YEL)], lt - t1, y=.11, settle=True)

# ================================================================== s02 Over a billion sold. You've probably owned one. But it starts in 1956.
KA = (-.8, 0, -.4); KB = (.9, 0, -.6); BA = (.3, 0, -.4); RW = (-1.0, 0, -1.6)
@shot('s02')
def s02(u, lt, Tn):
    t1 = Wd('s02', "you've", 1.4) - .1; t2 = Wd('s02', 'but', 3.0) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = cam(k, ((-.3, 3.2, 5.6), (0, 2.3, -1.2), 46), ((-.2, 3.0, 4.6), (0, 2.3, -1.2), 44), pb=1.0); S = TS(c, lt, False)
        for nm, pp, yy, P in I.group_jump(['kidnow', 'kidnow2'], (0, 0, -.5), st, .2, gap=1.6):
            guy(S, nm, pp, yy, P=P, expr='laugh')
        I.confetti(S, (0, 0, -.5), st, .15)
        img = tsd(S)
        return holo(img, S, (0, 4.4, -.5), pan_big('', '1 BILLION+', None, PINK, PINK, '', None, 104), (440, 130), k=st / .1, col=PINK, top=10)
    if i == 1:
        c = ccu(KB, k, -.3, y=2.45, ty=-.05, d0=2.5, d1=2.2); S = TS(c, lt, False)
        P = I.reach('kidnow2', KB, -.2, pz(handR='grab', armL=(.9, .4, 1.2), handL='open', head=(.1, .2, 0)), 'r', (KB[0] + .32, 1.95, KB[2] + .42))
        h = guy(S, 'kidnow2', KB, -.2, P=ST(P, st), expr='laugh', eyes='happy')
        hdoll(S, h, 'r', 1.3)
        return tsd(S, dof=(2.3, .05))
    c = ccu(BA, k, -.3, y=2.05, ty=-.25, d0=2.6, d1=2.3); S = HOME(c, lt); S.look['expo'] = .75
    P = pz(handR='grab', handL='grab', head=(.2, .3, 0))
    P = I.reach('barbara', BA, -.2, P, 'r', (BA[0] + .3, 1.55, BA[2] + .45)); P = I.reach('barbara', BA, -.2, P, 'l', (BA[0] - .3, 1.55, BA[2] + .45))
    h = guy(S, 'barbara', BA, -.2, P=P, expr='happy')
    paperdoll(S, h, 'r', .8); paperdoll(S, h, 'l', .8)
    img = hmd(S)
    return datehit(img, '1956', st - .02, .3, YEL, 1.3)

# ================================================================== s03 Ruth Handler runs the toy company Mattel with her husband.
RO = (-.7, 0, -.6); EO = (.7, 0, -.6)
@shot('s03')
def s03(u, lt, Tn):
    t1 = Wd('s03', 'with', 1.7) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = ccu(RO, k, .3, y=2.62, ty=0.0); S = OFF20(c, lt, 'sales')
        guy(S, 'ruth', RO, .15, P=ST(pz(armR=(1.0, .4, 1.6), handR='open', armL=(.4, .3, .6), handL='open', head=(-.1, .1, 0)), st), expr='happy', talk=True)
        img = done(S, office_ground(), dof=(2.6, .05))
        return holo(img, S, (RO[0], 3.9, RO[2]), pan_big('', 'MATTEL', None, RED, WHT, '', None, 110), (360, 130), k=st / .1, col=RED, top=10)
    c = two(k, 6.4, 0, 2.7, 42, -.6, 0); S = OFF20(c, lt, 'sales')
    for nm, pp, yy, P in I.shoulders(['ruth', 'elliot'], (0, 0, -.6), st, 0.0, gap=1.15):
        guy(S, nm, pp, yy, P=P, expr='happy')
    img = done(S, office_ground())
    return holo(img, S, (0, 4.5, -.6), pan_big('', 'HUSBAND + WIFE', None, YEL, WHT, '', None, 80), (480, 120), k=st / .1, col=YEL, top=10)

# ================================================================== s04 She watches her daughter Barbara play with paper dolls, pretending they're grown women.
@shot('s04')
def s04(u, lt, Tn):
    t1 = Wd('s04', 'paper', 1.6) - .1; t2 = Wd('s04', 'pretending', 2.4) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = cam(k, ((.2, 3.2, 4.8), (-.4, 2.2, -1.4), 44), ((.0, 3.0, 4.2), (-.4, 2.2, -1.4), 42), pb=1.0); S = HOME(c, lt)
        guy(S, 'ruth', RW, .35, P=ST(pz(armR=(.6, .3, .9), armL=(.6, .3, .9), head=(.1, -.25, 0)), st), expr='happy')
        P = pz(handR='grab', handL='grab', head=(.2, .3, 0))
        P = I.reach('barbara', BA, -.2, P, 'r', (BA[0] + .3, 1.55 + .05 * math.sin(lt * 4), BA[2] + .45)); P = I.reach('barbara', BA, -.2, P, 'l', (BA[0] - .3, 1.55 + .05 * math.cos(lt * 4), BA[2] + .45))
        h = guy(S, 'barbara', BA, -.2, P=P, expr='happy', talk=True)
        paperdoll(S, h, 'r', .8); paperdoll(S, h, 'l', .8)
        img = hmd(S, dof=(3.0, .05))
        return holo(img, S, (-1.6, 4.2, -1.4), pan_big('', 'BARBARA', None, PINK, WHT, '', None, 96), (380, 120), k=st / .1, col=PINK, top=10) if False else img
    c = ccu(BA, k, -.3, y=2.05, ty=-.25, d0=2.3, d1=2.0); S = HOME(c, lt)
    P = pz(handR='grab', handL='grab', head=(.15, .1, 0))
    P = I.reach('barbara', BA, 0.0, P, 'r', (BA[0] + .28, 1.5 + .06 * math.sin(lt * 5), BA[2] + .42)); P = I.reach('barbara', BA, 0.0, P, 'l', (BA[0] - .28, 1.5 + .06 * math.cos(lt * 5), BA[2] + .42))
    h = guy(S, 'barbara', BA, 0.0, P=P, expr='happy', talk=True)
    paperdoll(S, h, 'r', .8); paperdoll(S, h, 'l', .8)
    img = hmd(S, dof=(2.1, .05))
    word = 'PAPER DOLLS' if i == 1 else 'GROWN-UPS'
    return holo(img, S, (BA[0], 3.25, BA[2]), pan_big('', word, None, PINK if i == 1 else YEL, WHT, '', None, 92), (440, 120), k=st / .1, col=PINK if i == 1 else YEL, top=10)

# ================================================================== s05 Ruth wants a real grown-up doll. Her team says: no way. Moms will hate it.
X1 = (-.75, 0, -.7); X2 = (.75, 0, -.7)
@shot('s05')
def s05(u, lt, Tn):
    t1 = Wd('s05', 'her', 1.6) - .1; t2 = Wd('s05', 'moms', 2.8) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = ccu(RO, k, .3, y=2.62, ty=0.0); S = OFF20(c, lt, 'sales')
        guy(S, 'ruth', RO, .15, P=ST(pz(armR=(2.6, .3, .3), handR='point', armL=(.4, .3, .6), handL='open', head=(-.15, 0, 0)), st), expr='excited', talk=True)
        img = done(S, office_ground(), dof=(2.6, .05))
        return holo(img, S, (RO[0], 3.9, RO[2]), pan_big('', 'GROWN-UP DOLL', None, PINK, PINK, '', None, 84), (480, 120), k=st / .1, col=PINK, top=10)
    c = two(k, 6.0, 0, 2.7, 42, -.7, 0); S = OFF20(c, lt, 'sales')
    shake = .35 * math.sin(lt * 9)
    guy(S, 'exec1', X1, .15, P=ST(pz(armR=(1.2, .4, 1.8), handR='flat', armL=(1.2, .4, 1.8), handL='flat', head=(0, shake, 0)), st), expr='sceptic', talk=(i == 1))
    guy(S, 'exec2', X2, -.15, P=ST(pz(armR=(.5, .3, .8), armL=(.5, .3, .8), head=(0, -shake, 0)), st), expr='angry', talk=(i == 2))
    img = done(S, office_ground())
    if i == 1: return bubble(img, S, (X1[0], 3.7, X1[2]), 'NO WAY!', k=st / .08, col=RED, sz=48)
    return bubble(img, S, (X2[0], 3.7, X2[2]), 'MOMS WILL HATE IT!', k=st / .08, col=RED, sz=40)

# ================================================================== s06 Then, on a trip to Switzerland, she spots her in a shop window. Lilli.
RS = (-.9, 0, .2)
@shot('s06')
def s06(u, lt, Tn):
    t1 = Wd('s06', 'she', 1.6) - .1; t2 = Wd('s06', 'lilli', 3.4) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = cam(k, ((0, 3.6, 6.4), (0, 2.8, -2.0), 50), ((0, 3.4, 5.6), (0, 2.8, -2.0), 48), pb=1.0); S = TS(c, lt); S.look['expo'] = .78
        guy(S, 'clerk', (.9, 0, -3.35), 0.0, P=ST(pz(armL=(.4, .3, .6), armR=(.4, .3, .6)), st), expr='happy')
        guy(S, 'ruth', (-.8 + .4 * cl(st / 1.2), 0, .6 - .5 * cl(st / 1.2)), -.4, P=pz(armL=(.4, .3, .6), armR=(.4, .3, .6), head=(-.1, 0, 0)), expr='happy')
        img = tsd(S)
        return datehit(img, 'SWITZERLAND', st - .02, .3, YEL, 1.3)
    if i == 1:
        c = ccu(RS, k, .5, y=2.6, ty=0.0); S = TS(c, lt)
        guy(S, 'ruth', RS, .1, P=ST(pz(armR=(2.6, .5, .4), handR='point', armL=(.4, .3, .6), handL='open', head=(.15, .1, 0)), st), expr='shock', eyes='wide')
        return tsd(S, dof=(2.6, .05))
    c = cam(k, ((-.75, 2.75, -.55), (-.88, 2.25, -2.65), 40), ((-.8, 2.65, -.95), (-.88, 2.25, -2.65), 38), pb=1.0); S = TS(c, lt)
    img = tsd(S, dof=(1.6, .05))
    return holo(img, S, (-.88, 3.1, -2.65), pan_big('', 'LILLI', None, PINK, PINK, '', None, 100), (320, 140), k=st / .1, col=PINK, top=10)

# ================================================================== s07 A German doll from a newspaper comic, sold in bars and tobacco shops... as a joke gift for men.
CK = (.9, 0, -3.35)
@shot('s07')
def s07(u, lt, Tn):
    t1 = Wd('s07', 'sold', 1.6) - .1; t2 = Wd('s07', 'as', 3.4) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = ccu(CK, k, -.25, y=2.7, ty=0.0, d0=3.0, d1=2.6); S = TS(c, lt); S.look['expo'] = .85
        P = pz(handR='grab', handL='grab', head=(.0, .1, 0))
        P = I.reach('clerk', CK, 0.0, P, 'r', (CK[0] + .3, 1.9, CK[2] + .5)); P = I.reach('clerk', CK, 0.0, P, 'l', (CK[0] - .3, 1.9, CK[2] + .5))
        h = guy(S, 'clerk', CK, 0.0, P=ST(P, st), expr='happy', talk=True)
        a = (np.asarray(hand(h, 'r')) + np.asarray(hand(h, 'l'))) / 2
        stbox(S, (a[0], a[1] + .12, a[2] + .06), (.42, .3, .005), '#ffffff', tex20('comic'), em=.12)
        img = tsd(S, dof=(2.9, .05))
        return holo(img, S, (CK[0], 4.2, CK[2]), pan_big('', 'NEWSPAPER COMIC', None, CYAN, WHT, '', None, 80), (480, 120), k=st / .1, col=CYAN, top=10)
    if i == 1:
        c = cam(k, ((-.2, 3.0, 2.6), (-.4, 2.2, -2.6), 44), ((-.3, 2.9, 2.0), (-.4, 2.2, -2.6), 42), pb=1.0); S = TS(c, lt)
        img = tsd(S, dof=(3.2, .05))
        return holo(img, S, (-.6, 3.9, -2.6), pan_big('', 'BARS + TOBACCO', None, ORG, WHT, '', None, 80), (480, 120), k=st / .1, col=ORG, top=10)
    c = two(k, 7.4, .2, 2.8, 46, -1.6, -.05); S = TS(c, lt)
    guy(S, 'clerk', CK, -.25, P=ST(pz(armR=(.6, .3, .9), armL=(1.4, .4, 1.6), handL='open', head=(.0, -.3, .15)), st), expr='laugh')
    guy(S, 'ruth', (-.9, 0, -.6), .3, P=ST(pz(armR=(.9, .3, 1.5), handR='open', armL=(.9, .3, 1.5), handL='open', head=(.15, .2, 0), shrug=.9), st), expr='shock', mouth=.6, eyes='wide')
    img = tsd(S)
    return holo(img, S, (-.9, 4.3, -.6), pan_big('', 'JOKE GIFT', None, RED, RED, '', None, 110), (400, 130), k=st / .1, col=RED, top=10)

# ================================================================== s08 Ruth buys three. One for Barbara.
@shot('s08')
def s08(u, lt, Tn):
    t1 = Wd('s08', 'one', 1.0) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = two(k, 5.6, .3, 3.1, 42, -1.6, .0); S = TS(c, lt, False)
        for nm, pp, yy, P in I.handshake('ruth', 'clerk', (0, 0, -1.6), st, 1.25, 0.0):
            guy(S, nm, pp, yy, P=P, expr='happy')
        for j in range(3): dollbox(S, (-.3 + j * .3, 1.47, -2.45), 1.0, lilli=True)
        img = tsd(S)
        return holo(img, S, (0, 4.3, -1.6), pan_big('', 'x3', None, YEL, YEL, '', None, 130), (260, 140), k=st / .1, col=YEL, top=10)
    c = ccu(BA, k, .3, y=2.05, ty=-.25, d0=2.3, d1=2.0); S = HOME(c, lt)
    P = I.reach('barbara', BA, 0.0, pz(handR='grab', armL=(1.2, .5, 1.5), handL='open', head=(-.1, .1, 0)), 'r', (BA[0] + .2, 1.62, BA[2] + .45))
    h = guy(S, 'barbara', BA, 0.0, P=ST(P, st), expr='laugh', eyes='happy')
    hdoll(S, h, 'r', 1.2, lilli=True)
    return hmd(S, dof=(2.1, .05))

# ================================================================== s09 Back home, Mattel remakes her and names her after her daughter: Barbie.
RD = (-.55, 0, -.6); BD = (.75, 0, -.4)
@shot('s09')
def s09(u, lt, Tn):
    t1 = Wd('s09', 'and', 1.4) - .1; t2 = Wd('s09', 'barbie', 2.9) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = cam(k, ((-.12, 2.03, -.5), (-.1, 1.5, -2.3), 42), ((-.12, 1.93, -.8), (-.1, 1.5, -2.3), 38), pb=1.0); S = OFF20(c, lt, 'sales')
        P = pz(handR='grab', handL='grab', head=(.35, 0, 0), torso=(.3, 0))
        P = I.reach('ruth', (-.1, 0, -3.25), 0.0, P, 'r', (-.03, 1.56, -2.2)); P = I.reach('ruth', (-.1, 0, -3.25), 0.0, P, 'l', (-.21, 1.56, -2.2))
        h = guy(S, 'ruth', (-.1, 0, -3.25), 0.0, P=P, expr='think')
        frac = cl(st / max(sd, .1))
        doll(S, (-.12, 1.29, -2.2), 1.3, dress=('#1a1a1e' if frac < .45 else DPINK), lilli=(frac < .45))
        img = done(S, office_ground(), dof=(1.6, .05))
        return img
    if i == 1:
        c = ccu(RD, k, .3, y=2.62, ty=0.0); S = OFF20(c, lt, 'sales')
        P = I.reach('ruth', RD, .2, pz(handR='grab', armL=(.4, .3, .6), handL='open', head=(-.1, -.2, 0)), 'r', (RD[0] + .4, 2.15, RD[2] + .45))
        h = guy(S, 'ruth', RD, .2, P=ST(P, st), expr='happy', talk=True)
        hdoll(S, h, 'r', 1.3)
        return done(S, office_ground(), dof=(2.6, .05))
    c = two(k, 7.0, 0, 3.0, 44, -.5, 0); S = OFF20(c, lt, 'sales')
    for nm, pp, yy, P in I.group_jump(['ruth', 'barbara'], (.1, 0, -.5), st, .1, gap=1.3):
        guy(S, nm, pp, yy, P=P, expr='laugh')
    I.confetti(S, (.1, 0, -.5), st, .1)
    img = done(S, office_ground())
    return holo(img, S, (.1, 4.4, -.5), pan_big('', 'BARBIE', None, PINK, PINK, '', None, 130), (380, 150), k=st / .1, col=PINK, top=10)

# ================================================================== s10 New York Toy Fair, 1959. The buyers aren't impressed. Kids want baby dolls!
BB1 = (-.8, 0, .4); BB2 = (.8, 0, .4)
@shot('s10')
def s10(u, lt, Tn):
    t1 = Wd('s10', 'the', 1.9) - .1; t2 = Wd('s10', 'kids', 3.4) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = cam(k, ((.3, 3.6, 6.2), (.1, 3.8, -2.0), 52), ((.2, 3.5, 5.4), (.1, 3.8, -2.0), 50), pb=1.0); S = STG(c, lt, 'fair', False)
        P = I.reach('ruth', (-.4, 0, -.8), .1, pz(handR='grab', armL=(2.4, .5, .5), handL='open', head=(-.1, -.2, 0)), 'r', (-.05, 2.55, -.35))
        h = guy(S, 'ruth', (-.4, 0, -.8), .1, P=ST(P, st), expr='excited', talk=True)
        hdoll(S, h, 'r', 1.3)
        return stgd(S)
    c = two(k, 7.2, 0, 2.6, 46, .4, 0); S = STG(c, lt, 'fair', False)
    guy(S, 'buyer1', BB1, .15, P=ST(pz(armR=(.9, .3, 1.7), armL=(.9, .3, 1.7), head=(0, .3 * math.sin(lt * 7), 0)), st), expr='sceptic', talk=(i == 2))
    guy(S, 'buyer2', BB2, -.15, P=ST(pz(armR=(1.2, .4, 1.8), handR='flat', armL=(1.2, .4, 1.8), handL='flat', head=(0, -.2, 0)), st), expr='angry', talk=(i == 2))
    img = stgd(S)
    if i == 1: return holo(img, S, (0, 4.6, .4), pan_big('', 'NOT IMPRESSED', None, RED, WHT, '', None, 84), (480, 120), k=st / .1, col=RED, top=10)
    return bubble(img, S, (BB2[0], 3.8, BB2[2]), 'KIDS WANT BABY DOLLS!', k=st / .08, col=RED, sz=40)

# ================================================================== s11 Wrong. Three hundred fifty thousand sold the first year.
@shot('s11')
def s11(u, lt, Tn):
    t1 = Wd('s11', 'three', .6) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = ccu(RO, k, .3, y=2.62, ty=0.0); S = STG(c, lt, 'fair', False)
        guy(S, 'ruth', RO, .1, P=ST(pz(armR=(2.6, .4, 1.2), handR='point', armL=(.4, .3, .6), head=(-.1, .3, .1)), st), expr='smug')
        img = stgd(S, dof=(2.6, .05))
        return holo(img, S, (RO[0], 3.9, RO[2]), pan_big('', 'WRONG.', None, YEL, YEL, '', None, 120), (340, 130), k=st / .08, col=YEL, top=10)
    c = cam(k, ((0, 3.4, 6.4), (0, 3.1, -2.0), 48), ((0, 3.3, 6.0), (0, 3.1, -2.0), 50), pb=1.0); S = STG(c, lt, 'fair', False)
    for nm, pp, yy, P in I.group_jump(['ruth', 'elliot'], (0, 0, -.6), st, .1, gap=1.9):
        guy(S, nm, pp, yy, P=P, expr='laugh')
    I.money_burst(S, (0, -.3, -2.4), st, .15)
    img = stgd(S)
    return holo(img, S, (0, 4.6, -.6), pan_big('', '350,000', None, GRN, GRN, '', None, 120), (420, 140), k=st / .1, col=GRN, top=10)

# ================================================================== s12 Then Lilli's makers sue Mattel. Uh-oh.
LW = (.75, 0, -.6)
@shot('s12')
def s12(u, lt, Tn):
    t1 = Wd('s12', 'uh-oh', 1.2) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = two(k, 5.6, 0, 2.7, 42, -.6, 0); S = OFF20(c, lt, 'sales')
        P = I.reach('lawyer', LW, -.3, pz(handR='grab', armL=(.4, .3, .6), head=(-.1, -.2, 0)), 'r', (LW[0] - .35, 2.0, LW[2] + .45))
        h = guy(S, 'lawyer', LW, -.3, P=ST(P, st), expr='angry', talk=True)
        held_sheet(S, h, 'letter', 'r', .9)
        guy(S, 'ruth', (-.75, 0, -.6), .3, P=ST(pz(armR=(.6, .3, .9), armL=(.6, .3, .9), head=(.1, .2, 0)), st), expr='shock', eyes='wide')
        img = done(S, office_ground())
        return holo(img, S, (0, 4.5, -.6), pan_big('', 'SUED!', None, RED, RED, '', None, 130), (320, 140), k=st / .08, col=RED, top=10)
    c = ccu((-.75, 0, -.6), k, .3, y=2.62, ty=0.0, d0=2.6, d1=2.2); S = OFF20(c, lt, 'sales')
    guy(S, 'ruth', (-.75, 0, -.6), .1, P=ST(pz(armR=(.9, .3, 1.5), handR='open', armL=(.9, .3, 1.5), handL='open', head=(.15, 0, 0), shrug=.9), st), expr='shock', mouth=.7, eyes='wide')
    return done(S, office_ground(), dof=(2.4, .05))

# ================================================================== s13 Mattel's fix? It just buys the rights to Lilli. Lilli disappears. Barbie stays.
@shot('s13')
def s13(u, lt, Tn):
    t1 = Wd('s13', 'it', .9) - .1; t2 = Wd('s13', 'lilli', 2.6, 1) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = ccu(RD, k, -.3, y=2.62, ty=0.0); S = OFF20(c, lt, 'sales')
        guy(S, 'ruth', RD, .1, P=ST(pz(armR=(.4, .3, .6), handR='open', armL=(1.4, .4, 1.3), handL='open', head=(.25, .1, 0), torso=(.1, 0)), st), expr='think')
        img = done(S, office_ground(), dof=(2.6, .05))
        return holo(img, S, (RD[0], 3.9, RD[2]), pan_big('', 'THE FIX?', None, CYAN, CYAN, '', None, 110), (340, 130), k=st / .1, col=CYAN, top=10)
    if i == 1:
        c = two(k, 5.6, .3, 2.6, 42, -.7, 0); S = OFF20(c, lt, 'sales')
        for nm, pp, yy, P in I.handshake('elliot', 'lawyer', (0, 0, -.7), st, 1.25, 0.0):
            guy(S, nm, pp, yy, P=P, expr=('happy' if nm == 'elliot' else 'smug'))
        I.money_burst(S, (0, -.3, -2.5), st, .3, n=40)
        img = done(S, office_ground())
        return holo(img, S, (0, 4.4, -.7), pan_big('', 'BOUGHT LILLI', None, GRN, GRN, '', None, 96), (440, 130), k=st / .1, col=GRN, top=10)
    c = cam(k, ((0, 2.15, -.6), (0, 1.62, -2.3), 38), ((0, 2.05, -.95), (0, 1.6, -2.3), 36), pb=1.0); NODESK[0] = True; S = OFF20(c, lt, 'sales')
    gone = cl((st - .2) / .8)
    if gone < .98: doll(S, (-.15, 1.29, -2.3), 1.3 * (1 - gone), lilli=True)
    doll(S, (.15, 1.29, -2.3), 1.3)
    img = done(S, office_ground(), dof=(1.3, .05)); NODESK[0] = False
    if st > sd * .55: return img
    return img

# ================================================================== s14 Two years later, Barbie gets a boyfriend, named after Ruth's son: Ken.
KK = (.75, 0, -.4)
@shot('s14')
def s14(u, lt, Tn):
    t1 = Wd('s14', 'named', 1.8) - .1; t2 = Wd('s14', 'ken', 3.0) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = cam(k, ((0, 2.15, -.6), (0, 1.62, -2.3), 38), ((.05, 2.05, -.95), (0, 1.6, -2.3), 36), pb=1.0); NODESK[0] = True; S = OFF20(c, lt, 'sales')
        sl = cl(st / .6)
        doll(S, (-.14, 1.29, -2.3), 1.3)
        doll(S, (.5 - .36 * sl, 1.29, -2.3), 1.35, ken=True)
        img = done(S, office_ground(), dof=(1.3, .05)); NODESK[0] = False
        return img
    c = two(k, 6.8, 0, 2.5, 44, -.5, 0); S = OFF20(c, lt, 'sales')
    P = I.reach('ruth', (-.65, 0, -.6), .2, pz(handR='grab', handL='grab', head=(.1, .2, 0)), 'r', (-.25, 2.05, -.2))
    P = I.reach('ruth', (-.65, 0, -.6), .2, P, 'l', (-1.0, 2.05, -.2))
    h = guy(S, 'ruth', (-.65, 0, -.6), .2, P=P, expr='happy', talk=True)
    hdoll(S, h, 'r', 1.2, ken=True); hdoll(S, h, 'l', 1.2)
    guy(S, 'kenkid', KK, -.25, P=ST(pz(armR=(2.6, .5, .4), handR='open', armL=(.4, .3, .6), head=(-.1, -.2, 0)), st), expr='laugh', eyes='happy')
    img = done(S, office_ground())
    if i == 2: return holo(img, S, (KK[0], 3.7, KK[2]), pan_big('', 'KEN', None, CYAN, CYAN, '', None, 130), (260, 150), k=st / .08, col=CYAN, top=10)
    return img

# ================================================================== s15 Today, her movie alone made over a billion dollars. And to think... -> LOOP to frame 0
@shot('s15')
def s15(u, lt, Tn):
    t1 = Wd('s15', 'and', 3.1) - .05
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((.3, 3.6, 6.2), (.1, 3.6, -2.0), 52), ((.2, 3.4, 5.2), (.1, 3.6, -2.0), 50), pb=1.0); S = STG(c, lt, 'movie', False)
        for nm, pp, yy, P in I.group_jump(['kidnow', 'kidnow2'], (0, 0, -.5), st, .25, gap=1.8):
            guy(S, nm, pp, yy, P=P, expr='laugh')
        I.confetti(S, (0, 0, -.5), st, .2)
        return stgd(S)
    kk = cl(st / sd)
    c = cam(kk, ((.1, 2.68, 4.2), (-.05, 2.43, -2.4), 45), ((-.05, 2.62, 3.75), (-.1, 2.45, -2.4), 44), pb=1.0)
    return hook_shot(lt - Tn, 0.0, hook=(Tn - lt < .55), c=c, tl=0.0)
