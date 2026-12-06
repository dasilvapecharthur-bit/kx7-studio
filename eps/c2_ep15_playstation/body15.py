
# ================================================================== ep15 PlayStation (v5 "PERCER"): cast, sets, helpers
import mine_sets as MS
from sets_v3 import _cyl
PM.CAST.update({
 'sonyx':    dict(skin='#ecc4a4', hair='#1a1612', top='#2a3048', pants='#2a3048', shoes='#101014', glasses=False, hairstyle='slick', beard=None, tie='#c82a2a', tuck=True, h=1.0, w=1.02, jaw=1.04, seed=901),
 'kuta':     dict(skin='#e8bc98', hair='#141210', top='#f0f0ea', pants='#3a3a44', shoes='#1a1a20', glasses=True, hairstyle='slick', beard=None, tie='#2a4a8a', tuck=True, h=.97, w=.96, jaw=1.0, seed=902),
 'rival':    dict(skin='#f0c8a8', hair='#5a5a62', top='#8a1e22', pants='#22242c', shoes='#101014', glasses=True, hairstyle='slick', beard=None, tie='#f0f0f0', tuck=True, h=1.02, w=1.04, jaw=1.06, seed=903),
 'boss':     dict(skin='#e4b494', hair='#d8d8dc', top='#22242c', pants='#22242c', shoes='#101014', glasses=True, hairstyle='slick', beard=None, tie='#c8963a', tuck=True, belly=1.12, h=1.0, w=1.06, jaw=1.1, seed=904),
 'exA':      dict(skin='#ecc0a0', hair='#2a2018', top='#3a3e4a', pants='#3a3e4a', shoes='#101014', glasses=True, hairstyle='wavy', beard=None, tie='#4a6a3a', tuck=True, h=1.0, w=1.0, jaw=1.02, seed=905),
 'exB':      dict(skin='#e0b090', hair='#3a3a40', top='#2e3240', pants='#2e3240', shoes='#101014', glasses=False, hairstyle='slick', beard='stubble', bcol='#3a3a40', tie='#6a2a5a', tuck=True, h=1.02, w=1.04, jaw=1.06, seed=906),
 'kidA':    dict(skin='#c89070', hair='#1a1410', top='#ff7a1a', pants='#2a3a6a', shoes='#e8e8ea', glasses=False, hairstyle='curly', beard=None, detail='hoodie', h=.82, w=.86, jaw=.88, seed=806),
 'kidB':    dict(skin='#f0c8a4', hair='#5a3a1e', top='#3aa0e8', pants='#3a3a44', shoes='#d8282a', glasses=False, hairstyle='long', beard=None, detail='hoodie', h=.8, w=.84, jaw=.86, seed=807),
 'fanA':    dict(skin='#d8a07a', hair='#2a1a14', top='#e8c040', pants='#2a3a6a', shoes='#e8e8ea', glasses=False, hairstyle='spiky', beard=None, detail='crew', h=.96, w=.98, jaw=.98, seed=908),
 'fanB':    dict(skin='#f0c8a4', hair='#c8964a', top='#3a8a6a', pants='#4a3a5a', shoes='#e8e8ea', glasses=True, hairstyle='long', beard=None, detail='zip', h=.93, w=.9, jaw=.9, seed=909),
})
PH.update(sonyx=.3, kuta=1.4, rival=2.2, boss=.8, exA=1.7, exB=.5, kidA=.5, kidB=1.9, fanA=2.6, fanB=1.1)

# ---------------- textures
def _screen_img(kind):
    W_, H_ = 1280, 720
    im = Image.new('RGB', (W_, H_), (10, 16, 40)); d = ImageDraw.Draw(im)
    for y in range(H_):
        k = y / H_; d.line((0, y, W_, y), fill=(int(14 + 30 * k), int(20 + 40 * k), int(60 + 90 * k)))
    if kind == 'ps':
        f = fnt(170, 'black'); d.text((W_ / 2, 300), 'PLAY STATION', font=f, fill=(255, 255, 255), anchor='mm')
        d.text((W_ / 2, 470), 'Sony  ·  1991', font=fnt(70, 'semi'), fill=(255, 210, 90), anchor='mm')
        d.rounded_rectangle((520, 540, 760, 640), 18, fill=(190, 190, 196)); d.ellipse((560, 560, 620, 620), fill=(120, 120, 128))
    elif kind == 'phil':
        d.rectangle((0, 0, W_, H_), fill=(120, 12, 20))
        f = fnt(140, 'black'); d.text((W_ / 2, 250), 'NEW PARTNER:', font=fnt(90, 'black'), fill=(255, 230, 230), anchor='mm')
        d.text((W_ / 2, 420), 'PHILIPS', font=fnt(220, 'black'), fill=(255, 255, 255), anchor='mm')
        d.text((W_ / 2, 590), 'not Sony', font=fnt(70, 'semi'), fill=(255, 200, 90), anchor='mm')
    elif kind == 'game':
        d.rectangle((0, 0, W_, H_), fill=(40, 120, 220))
        d.rectangle((0, 520, W_, H_), fill=(60, 170, 70))
        for k in range(7): d.rectangle((90 + k * 170, 420 - (k % 3) * 70, 190 + k * 170, 520), fill=[(240, 190, 60), (230, 80, 70), (120, 90, 220)][k % 3])
        d.ellipse((560, 330, 700, 470), fill=(255, 230, 80)); d.ellipse((600, 365, 625, 395), fill=(20, 20, 30)); d.ellipse((640, 365, 665, 395), fill=(20, 20, 30))
        d.text((W_ / 2, 120), 'PRESS START', font=fnt(90, 'black'), fill=(255, 255, 255), anchor='mm')
    return im
def scr(kind): return stimg('ps15_' + kind, lambda: _screen_img(kind))

def console(S, p, yaw=0.0, s=1.0, lid=0.0, disc=True):
    """generic grey disc console (not the real design): flat box, round lid, two buttons, a controller cable"""
    R = Ry(yaw); O = V(*p)
    sbox(S, O + R @ V(0, .1 * s, 0), V(.5, .1, .38) * s, '#c4c4cc', .5, R=R)
    sbox(S, O + R @ V(0, .205 * s, 0), V(.48, .008, .36) * s, '#b4b4bc', .4, R=R)
    S.rs.cvx(O + R @ V(-.12 * s, .21 * s, -.02 * s), _cyl(.24 * s, .02 * s, 14), M('#a8a8b2', .6), R @ Rx(-lid * 1.0))
    if disc and lid > .2: S.rs.cvx(O + R @ V(-.12 * s, .215 * s, -.02 * s), _cyl(.2 * s, .006 * s, 16), M('#e8eef8', .95, .1), R)
    for j, x in enumerate((.25, .38)): sbox(S, O + R @ V(x * s, .215 * s, .2 * s), V(.04, .01, .025) * s, ('#5a5a64', '#3a8ae0')[j], .4, R=R)
    sbox(S, O + R @ V(.38 * s, .12 * s, .382 * s), V(.015, .015, .003) * s, '#40ff70', .2, em=1.2, R=R)
def disc(S, p, R=None, s=1.0):
    S.rs.cvx(V(*p), _cyl(.2 * s, .008 * s, 18), M('#e8eef8', .95, .15), R if R is not None else Rx(PI / 2))
    S.rs.cvx(V(*p), _cyl(.05 * s, .01 * s, 10), M('#8a8a92', .5), R if R is not None else Rx(PI / 2))
def hand(h, side='r', off=(0, 0, 0)):
    return tuple(np.asarray(h['hand_' + side], np.float32) + h['R_' + side] @ V(*off))
def ST(P, st): return padd(P, I.settle(st, 0))
def flashes(S, t, n=10, z=-1.0, w=6.0, seed=3):
    rng = random.Random(seed)
    for i in range(n):
        ph = rng.uniform(0, 1); on = ((t * rng.uniform(1.4, 2.6) + ph) % 1) < .12
        if on:
            p = (rng.uniform(-w / 2, w / 2), rng.uniform(1.6, 2.4), z + rng.uniform(-.5, .5))
            S.rs.ell(V(*p), V(.12, .12, .12), M('#ffffff', .1, 3.0)); _al(S, p, '#ffffff', .8, 2.5)

# ---------------- sets
def stage91(S, t=0.0, kind='ps', crowd=True):
    """bright tech-show stage: giant screen (kind), truss with spotlights + beams, podium, banners, glossy floor;
    audience heads + phone/camera flashes in the dark FOREGROUND edges"""
    def back():
        sbox(S, (0, 4.5, -4.6), (9, 4.5, .2), '#14182a', .1)
        stbox(S, (0, 4.4, -4.35), (3.6, 2.05, .05), '#ffffff', scr(kind), em=1.15)
        sbox(S, (0, 4.4, -4.42), (3.75, 2.2, .04), '#2a2e3a', .5)
        for sx in (-1, 1):
            sbox(S, (sx * 5.6, 4.0, -4.3), (.9, 3.2, .05), ('#2a5ad8', '#d83a3a')[sx > 0], .3, em=.35)
            for k in range(6): sbox(S, (sx * 5.6, 1.5 + k * .9, -4.25), (.7, .04, .02), '#ffffff', .2, em=.6)
        sbox(S, (0, 8.4, -2.5), (8.5, .12, .12), '#3a3a44', .6)
        for k in range(7):
            x = -6 + k * 2
            S.rs.cvx(V(x, 8.2, -2.5), _cyl(.18, .35, 8, .12), M('#22222a', .6), Rx(.5))
            S.rs.ell(V(x, 8.05, -2.3), V(.12, .06, .12), M(('#fff2d0', '#a8d8ff', '#ffb0e0')[k % 3], .2, 2.0))
        sbox(S, (0, .25, -1.0), (8, .25, 3.6), '#1a1c26', .7)
    snc(S, back)
    for k, x in enumerate((-4, -1.3, 1.3, 4)):
        add_beam(S, (x, 8.0, -2.3), (x * .3, 0.5, .2), .15, 1.6, ('#fff2d0', '#a8d8ff', '#ffb0e0', '#fff2d0')[k], .35)
    _al(S, (0, 4.4, -3.0), '#9ac0ff', 1.6, 6.0)
    sbox(S, (2.6, 1.1, -1.4), (.38, .62, .3), '#2a2e3a', .5); sbox(S, (2.6, 1.75, -1.3), (.42, .04, .34), '#3a3e4a', .5, R=Rx(.3))
    sbox(S, (2.6, 1.2, -1.09), (.3, .2, .01), '#ffffff', .2, em=.5)
    if crowd:
        rng = random.Random(4)
        for k in range(14):
            x = -4.2 + (k % 7) * 1.4 + rng.uniform(-.2, .2); z = 3.4 + (k // 7) * .8
            S.rs.ell(V(x, 2.3 + rng.uniform(-.1, .15), z), V(.38, .45, .38), M('#0c0c14', .1))
        flashes(S, t, 8, 3.2, 8.0)
def stage_ground():
    a = r3.hexc('#22263a'); b = r3.hexc('#1c2032')
    def f(x, z):
        k = ((np.floor(x / 1.2) + np.floor(z / 1.2)) % 2) == 0
        col = np.where(k[:, None], a[None], b[None])
        g = np.exp(-(x ** 2) / 6 - ((z + .5) ** 2) / 4)[:, None]
        col = col * (1 + 1.4 * g * r3.hexc('#a8c0ff')[None] * .6)
        return col.astype(np.float32)
    return f
def crowd91(S, t=0.0, cheer=1.0):
    """reverse angle: the audience seen from the stage (rows of people facing +z), camera flashes"""
    def f():
        sbox(S, (0, 4.5, -6.5), (10, 4.5, .2), '#10121e', .1)
        for k in range(5): sbox(S, (-6 + k * 3, 6.5, -6.2), (1.0, .3, .05), '#ffd23a', .2, em=.5)
    snc(S, f)
    rng = random.Random(7)
    def rows():
        for r in range(3):
            for k in range(9):
                x = -4.8 + k * 1.2 + (r % 2) * .6; z = -1.8 - r * 1.3; y = .3 * r
                sbox(S, (x, .5 + y, z - .35), (.45, .5 + y, .05), '#2a2e44', .3)
                hb = .1 * cheer * abs(math.sin(t * 6 + k + r))
                S.rs.ell(V(x, 2.05 + y + hb, z), V(.33, .4, .3), M(rng.choice(('#3a2a20', '#1a1412', '#8a5a32', '#c8a060')), .1))
                S.rs.ell(V(x, 1.35 + y + hb, z), V(.42, .5, .3), M(rng.choice(('#3a5a8a', '#8a3a3a', '#3a7a5a', '#6a5a8a', '#c89a3a')), .1))
    snc(S, rows)
    flashes(S, t, 14, -2.5, 9.0, 5)
    for k, x in enumerate((-3, 0, 3)): add_beam(S, (x, 8, 1.5), (x, 0, -2.5), .2, 1.8, '#fff2d0', .25)
    _al(S, (0, 4, 1), '#ffe0c0', 1.2, 6)
def lab91(S, t=0.0):
    """Sony R&D lab 1991: window wall onto a Tokyo street, benches with a generic console + CD prototype, oscilloscopes"""
    V4.window_wall(S, -4.4, [(-3.6, 4.4, 1.7, 1.8), (3.6, 4.4, 1.7, 1.8)], col='#5a6070', motes_t=t)
    V4.side_walls(S, '#565c6a'); V4.ceiling(S, 8.6, '#d0ccc4')
    V4.outside_suburb(S, -6.0, t)
    def deco():
        V4.dress_shelf(S, (-6.2, 1.5, -4.0), 1.4, 21); V4.dress_shelf(S, (6.2, 1.5, -4.0), 1.4, 22)
        V4.cork_board(S, (0, 5.4, -4.15), 1.0, .6, 7)
    snc(S, deco)
    sbox(S, (0, 1.2, -2.3), (3.0, .06, .55), '#9a9aa2', .4)
    for sx in (-1, 1): sbox(S, (sx * 2.8, .6, -2.3), (.08, .6, .5), '#5a5a64', .3)
    console(S, (-.5, 1.26, -2.3), .2, 1.0, .9)
    sbox(S, (.6, 1.4, -2.4), (.32, .14, .25), '#2a2a30', .5); sbox(S, (.6, 1.42, -2.14), (.22, .09, .01), '#40ff90', .2, em=1.0)
    for j in range(4): disc(S, (1.5 + j * .12, 1.27 + j * .012, -2.2), Rx(0), .9)
    V4.cable_run(S, (-.5, 1.27, -2.0), (.6, 1.27, -2.3), 2)
    V4.desk_clutter(S, (-2.0, 1.26, -2.3), 5, .6)
    V4.string_lights(S, (-7.6, 7.8, -4.1), (7.6, 7.8, -4.1), 18, .5, t, ('#ffcf6a',))
    pendant(S, (0, 8.6, -1.4), 1.0, 1.0, '#ffe0b0', 3.6, '#2a3a4a')
from sets_v3 import pendant
def lab_ground(): return V4.rug_ground(('#8a8a90', '#82828a'), ('#2a4a8a', '#c8a040'), tile=True)
def board91(S, t=0.0):
    V4.window_wall(S, -4.4, [(0, 4.6, 4.0, 2.4)], col='#4a3a30', frame='#1a1a20', sill=False, motes_t=t)
    V4.side_walls(S, '#4a3a30'); V4.ceiling(S, 8.8, '#2a2420')
    V4.outside_suburb(S, -6.0, t)
    sbox(S, (0, 1.15, -1.6), (3.4, .07, 1.0), '#3a2418', .5)
    for sx in (-1, 1):
        for sz in (-1, 1): sbox(S, (sx * 3.0, .55, -1.6 + sz * .8), (.1, .55, .1), '#24160e', .3)
    for j, x in enumerate((-2.2, -.8, .8, 2.2)):
        V4.desk_clutter(S, (x, 1.22, -1.9), 30 + j, .4)
    console(S, (0, 1.22, -1.5), 0.0, .9, 0.0, False)
    pendant(S, (-1.6, 8.8, -1.6), 1.0, 1.0, '#ffe0b0', 4.6, '#2a2a30'); pendant(S, (1.6, 8.8, -1.6), 1.0, 1.0, '#ffe0b0', 4.6, '#2a2a30')
def board_ground(): return V4.rug_ground(('#3a2e28', '#342a24'), ('#5a1e22', '#c8963a'), rx=(-3.6, 3.6), rz=(-2.8, 2.4))
def STG(c, lt, kind='ps', crowd=True, shake=0.0):
    S = V3.scene_v3(c, NIGHT, shake=shake, lt=lt); night_light(S); S.look = dict(base='night', bg=.25, expo=1.0)
    stage91(S, lt, kind, crowd); return S
def stgd(S, dof=None): return done(S, stage_ground(), dof)
def CRW(c, lt, cheer=1.0):
    S = V3.scene_v3(c, NIGHT, lt=lt); night_light(S); S.look = dict(base='night', bg=.25, expo=1.0); crowd91(S, lt, cheer); return S
def crwd(S, dof=None): return done(S, stage_ground(), dof)
def LAB(c, lt): S = V4.scene_int(c, lt); lab91(S, lt); return S
def labd(S, dof=None): return done(S, lab_ground(), dof)
def BRD(c, lt): S = V4.scene_int(c, lt); board91(S, lt); return S
def brdd(S, dof=None): return done(S, board_ground(), dof)
def KR(c, lt): S = V4.scene_int(c, lt); MS.kids_now(S, lt); return S
def krd(S, dof=None): return done(S, MS.kids_ground(), dof)
def pad(S, h):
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

SX0 = (-.35, 0, -.6)      # Sony presenter on stage
RV0 = (.35, 0, -.6)       # rival presenter on stage
def hook_shot(lt, k, hook=True, c=None, tl=None):
    """FRAME 0 / LOOP: bright stage, the giant screen says PHILIPS (not Sony); the Sony presenter, big in frame, in total shock,
    camera flashes, holding the grey console he came to show"""
    c = c or cam(k, ((.75, 3.0, 2.5), (-.05, 2.75, -.6), 42), ((.55, 2.95, 2.15), (-.05, 2.8, -.6), 40), pb=1.0)
    S = STG(c, lt, 'phil', True)
    P = pz(armR=(.75, .1, 1.0), handR='grab', armL=(.75, .1, 1.0), handL='grab', head=(-.15, -.3, .05), shrug=.9, lean=(-.06, 0.))
    h = guy(S, 'sonyx', SX0, .45, P=P, expr='shock', mouth=.7, eyes='wide')
    a = np.asarray(hand(h, 'r', (0, 0, .08))); b = np.asarray(hand(h, 'l', (0, 0, .08)))
    console(S, tuple((a + b) / 2 - V(0, .16, 0)), .45, .7)
    flashes(S, lt, 10, .8, 5.0, 11)
    img = stgd(S, dof=(2.4, .05))
    if hook: img = hooktext(img, [('NINTENDO', WHT), ('BETRAYED SONY?!', YEL)], lt if tl is None else tl, y=.11, settle=False)
    return img

# ================================================================== s01 Nintendo humiliated Sony on stage... and it cost them billions.
@shot('s01')
def s01(u, lt, Tn):
    t1 = Wd('s01', 'cost', 2.4) - .2
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0: return hook_shot(lt, k)
    c = two(k, 6.8, .2, 2.9, 42, -.6, 0); S = STG(c, lt, 'phil', False)
    for nm, pp, yy in (('rival', (1.0, 0, -.8), -.35),):
        guy(S, nm, pp, yy, P=ST(pz(armR=(2.4, .4, .4), handR='open', armL=(.4, .3, .6), head=(-.15, 0, 0)), st), expr='smug')
    guy(S, 'sonyx', (-1.0, 0, -.6), .35, P=ST(I.kneel_sad(lt), st), expr='sad')
    I.money_burst(S, (-1.0, 0, -1.4), lt, t1 + .05, n=50, power=.7)
    img = stgd(S)
    return holo(img, S, (0, 5.4, -.6), pan_big('', '- BILLIONS', None, RED, RED, '', None, 90), (440, 120), k=st / .12, col=RED, top=10)

# ================================================================== s02 1991. Sony is secretly building a CD player for the Super Nintendo.
KU = (0, 0, -3.2)       # behind the lab bench (bench top 1.26 at z -2.3), facing the camera
@shot('s02')
def s02(u, lt, Tn):
    t1 = Wd('s02', 'for', 2.4) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((-1.6, 4.0, 6.8), (0, 2.8, -2.2), 48), ((-.8, 3.6, 5.6), (0, 2.6, -2.2), 44), pb=1.0); S = LAB(c, lt)
        P = pz(handR='grab', handL='flat', head=(.3, 0, 0), torso=(.12, 0))
        P = I.reach('kuta', KU, 0.0, P, 'r', (-.5, 1.5 + .03 * math.sin(lt * 8), -2.5))
        P = I.reach('kuta', KU, 0.0, P, 'l', (.5, 1.45, -2.55))
        h = guy(S, 'kuta', KU, 0.0, P=P, expr='determined', look=(0, -.4))
        img = labd(S)
        return datehit(img, '1991', st - .02, .2, YEL, 1.5)
    c = cam(k, ((.9, 2.7, -.3), (-.4, 1.7, -2.6), 42), ((.6, 2.6, -.6), (-.4, 1.7, -2.6), 38), pb=1.0); S = LAB(c, lt)
    P = pz(handR='grab', handL='flat', head=(.35, 0, 0), torso=(.15, 0))
    P = I.reach('kuta', KU, 0.0, P, 'r', (-.25, 1.62, -2.5))
    h = guy(S, 'kuta', KU, 0.0, P=P, expr='happy', look=(0, -.5))
    disc(S, hand(h, 'r', (0, 0, .1)), Rx(.2), 1.0)
    img = labd(S, dof=(2.6, .05))
    return holo(img, S, (-.4, 3.2, -2.3), pan_big('', 'SECRET', None, CYAN, WHT, '', None, 90), (380, 110), k=st / .12, top=10)

# ================================================================== s03 Their engineer, Ken Kutaragi, has a dream: video games on discs.
@shot('s03')
def s03(u, lt, Tn):
    t1 = Wd('s03', 'has', 1.6) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = ccu(KU, k, .3, y=2.75, ty=.05); S = LAB(c, lt)
        guy(S, 'kuta', KU, 0.0, P=ST(pz(armR=(1.0, .3, 1.2), handR='open', armL=(.3, .2, .5)), st), expr='smug', talk=True)
        img = labd(S, dof=(2.8, .06))
        return holo(img, S, (0, 4.1, -3.2), pan_big('', 'KUTARAGI', None, YEL, YEL, '', None, 90), (420, 120), k=st / .12, col=YEL, top=10)
    c = cam(k, ((0, 2.2, .9), (0, 2.8, -3.2), 44), ((0, 2.3, .3), (0, 3.0, -3.2), 42), pb=1.0); S = LAB(c, lt)
    P = A(st, [(0, REST), (.1, pz(armR=(2.6, .3, .2), handR='grab', armL=(.6, .4, .6), head=(-.3, 0, 0), squash=-.04))])
    h = guy(S, 'kuta', KU, 0.0, P=P, expr='excited', look=(.2, .6))
    disc(S, hand(h, 'r', (0, .05, .1)), Rx(PI / 2 - .3), 1.2)
    img = labd(S)
    return holo(img, S, (0, 4.6, -3.2), pan_big('', 'GAMES ON DISCS', None, CYAN, WHT, '', None, 70), (500, 120), k=(st - .2) / .12, top=10)

# ================================================================== s04 At the biggest tech show in the world, Sony walks on stage, proud, and reveals the Play Station.
@shot('s04')
def s04(u, lt, Tn):
    t1 = Wd('s04', 'sony', 2.6) - .15; t2 = Wd('s04', 'reveals', 4.6) - .15
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = cam(k, ((0, 4.6, 9.5), (0, 4.0, -3.0), 52), ((0, 3.8, 7.8), (0, 3.6, -3.0), 48), pb=1.0); S = STG(c, lt, 'ps', True)
        img = stgd(S)
        return datehit(img, 'BIGGEST TECH SHOW', st - .02, .2, WHT, 1.6)
    if i == 1:
        p, yw, P = I.walk(st, 0, sd * .85, (-2.6, 0, -.4), SX0, .2)
        c = two(k, 7.2, -.4, 2.9, 42, -.5, -.4); S = STG(c, lt, 'ps', False)
        guy(S, 'sonyx', p, yw, P=padd(P, pz(armR=(.3, .3, .5))), expr='happy')
        return stgd(S)
    c = ccu(SX0, k, .35, y=2.75, ty=.15); S = STG(c, lt, 'ps', False)
    P = ST(pz(armR=(.95, .15, 1.0), handR='grab', armL=(.95, .15, 1.0), handL='grab', head=(-.2, 0, 0)), st)
    h = guy(S, 'sonyx', SX0, .2, P=P, expr='excited')
    a = np.asarray(hand(h, 'r', (0, 0, .08))); b = np.asarray(hand(h, 'l', (0, 0, .08)))
    console(S, tuple((a + b) / 2 - V(0, .12, 0)), .2, .85, .6)
    img = stgd(S, dof=(2.8, .05))
    return holo(img, S, (SX0[0], 4.3, SX0[2]), pan_big('', 'PLAY STATION', None, CYAN, WHT, '', None, 80), (460, 120), k=st / .12, top=10)

# ================================================================== s05 The crowd cheers. Cameras flash.
@shot('s05')
def s05(u, lt, Tn):
    i, st, sd = sub(lt, [0]); k = st / sd
    c = cam(k, ((-1.4, 3.4, 5.2), (0, 2.0, -2.8), 46), ((1.4, 3.2, 4.6), (0, 2.0, -2.8), 44), pb=1.0)
    S = CRW(c, lt, 1.4)
    for nm, pp, yy, P in I.group_jump(['fanA', 'fanB'], (0, 0, .2), st, .1, gap=1.2):
        guy(S, nm, pp, yy, P=P, expr='laugh')
    I.confetti(S, (0, 0, -1.0), st, .1)
    img = crwd(S)
    return flash(img, .35 * max(0, math.sin(lt * 9)) ** 8)

# ================================================================== s06 The very next morning, Nintendo walks on stage too...
@shot('s06')
def s06(u, lt, Tn):
    t1 = Wd('s06', 'nintendo', 1.3) - .15
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((0, 4.2, 8.8), (0, 3.8, -3.0), 50), ((0, 3.9, 8.0), (0, 3.7, -3.0), 48), pb=1.0); S = STG(c, lt, 'ps', True)
        img = stgd(S)
        return datehit(img, 'NEXT MORNING', st - .02, .2, YEL, 1.4)
    p, yw, P = I.walk(st, 0, sd * .9, (2.6, 0, -.4), RV0, -.2)
    c = two(k, 6.8, .4, 2.9, 42, -.5, .4); S = STG(c, lt, 'ps', False)
    guy(S, 'rival', p, yw, P=P, expr='smug')
    return stgd(S)

# ================================================================== s07 ...and announces a new partner. Not Sony. Philips.
@shot('s07')
def s07(u, lt, Tn):
    t1 = Wd('s07', 'not', 1.5) - .1; t2 = Wd('s07', 'philips', 2.4) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = ccu(RV0, k, -.35, y=2.8, ty=.1); S = STG(c, lt, 'ps', False)
        guy(S, 'rival', RV0, -.2, P=ST(pz(armR=(1.6, .1, .2), handR='point', armL=(.4, .3, .6), twist=-.2, head=(-.1, -.3, 0)), st), expr='smug', talk=True)
        return stgd(S, dof=(2.8, .06))
    if i == 1:
        c = ccu(RV0, k, .3, y=2.8, ty=.1); S = STG(c, lt, 'ps', False)
        guy(S, 'rival', RV0, -.2, P=ST(pz(armR=(1.4, -.3, 1.6), handR='point', armL=(.4, .3, .6), head=(-.05, .2, .1)), st), expr='smug')
        img = stgd(S, dof=(2.8, .06))
        return holo(img, S, (RV0[0], 4.1, RV0[2]), pan_big('', 'NOT SONY.', None, RED, RED, '', None, 90), (420, 120), k=st / .1, col=RED, top=10)
    c = cam(k, ((0, 3.6, 6.5), (0, 4.2, -4.3), 46), ((0, 3.9, 5.4), (0, 4.4, -4.3), 42), pb=1.0, )
    S = STG(c, lt, 'phil', False, shake=.03 * math.exp(-st * 5))
    guy(S, 'rival', (1.6, 0, -.8), -.5, P=ST(pz(armR=(2.4, .9, .3), handR='open', armL=(.6, .4, .5), head=(-.25, 0, 0)), st), expr='laugh')
    img = stgd(S)
    return flash(img, .5 * math.exp(-st * 8))

# ================================================================== s08 Sony finds out like everyone else. Live. In public.
@shot('s08')
def s08(u, lt, Tn):
    t1 = Wd('s08', 'live', 1.9) - .15
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((.2, 2.6, 3.0), (0, 2.1, -1.8), 44), ((-.2, 2.5, 2.4), (0, 2.2, -1.8), 42), pb=1.0)
        S = CRW(c, lt, .3)
        guy(S, 'sonyx', (-.55, 0, -.6), .1, P=padd(SHOCK, I.fall_back(st, .25)), expr='shock', eyes='wide')
        guy(S, 'kuta', (.6, 0, -.6), -.1, P=ST(FACEPALM, st), expr='sad')
        return crwd(S)
    c = ccu((-.55, 0, -.6), k, .25, y=2.6, ty=.0); S = CRW(c, lt, .3)
    guy(S, 'sonyx', (-.55, 0, -.6), .1, P=padd(SHOCK, pz(bob=-.75, legL=(-1.3, .2), legR=(-1.4, .1), torso=(-.25, 0))), expr='shock', mouth=.6)
    img = crwd(S, dof=(2.7, .06))
    flashes(S, lt, 4, -.2, 3, 2)
    return holo(img, S, (-.55, 3.4, -.6), pan_big('', 'LIVE.', None, RED, WHT, '', None, 96), (360, 110), k=st / .1, col=RED, top=10)

# ================================================================== s09 Ouch.
@shot('s09')
def s09(u, lt, Tn):
    i, st, sd = sub(lt, [0]); k = st / sd
    K9 = (0, 0, -.6)
    c = ccu(K9, k, -.2, y=2.0, ty=-.2, d0=2.6, d1=2.4); S = CRW(c, lt, 0.0)
    guy(S, 'kuta', K9, 0.0, P=I.kneel_sad(lt), expr='sad')
    img = crwd(S, dof=(2.5, .06))
    return bubble(img, S, (K9[0], 2.6, K9[2]), 'OUCH.', k=st / .08, col=RED, sz=44)

# ================================================================== s10 Back in Japan, some Sony bosses want to quit video games forever.
@shot('s10')
def s10(u, lt, Tn):
    t1 = Wd('s10', 'some', 1.0) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((0, 5.0, 8.0), (0, 2.6, -2.0), 48), ((0, 4.4, 7.0), (0, 2.6, -2.0), 46), pb=1.0); S = BRD(c, lt)
        for nm, x, yw in (('exA', -1.6, .3), ('exB', 1.6, -.3)):
            guy(S, nm, (x, 0, -.4), yw, P=ARMS_CROSSED, expr='sceptic')
        img = brdd(S)
        return datehit(img, 'TOKYO', st - .02, .2, WHT, 1.0)
    c = two(k, 6.4, -.2, 2.9, 42, -.4, 0); S = BRD(c, lt)
    guy(S, 'exA', (-1.0, 0, -.4), .3, P=ST(pz(armR=(1.4, -.5, 1.2), handR='flat', armL=(1.4, .5, 1.2), handL='flat', head=(0, .4 * math.sin(lt * 6), 0)), st), expr='angry', talk=True)
    guy(S, 'exB', (1.0, 0, -.4), -.3, P=ST(pz(armR=(.9, -.35, 1.9), armL=(.95, -.35, 1.85), head=(0, -.3 * math.sin(lt * 5), 0)), st), expr='sceptic')
    img = brdd(S)
    return holo(img, S, (0, 4.3, -.4), pan_big('', 'QUIT GAMES?', None, RED, WHT, '', None, 84), (440, 120), k=st / .12, col=RED, top=10)

# ================================================================== s11 But the big boss is furious. He tells Kutaragi: build our own console. And beat them.
BS = (-.8, 0, -.4)
@shot('s11')
def s11(u, lt, Tn):
    t1 = Wd('s11', 'he', 1.4) - .1; t2 = Wd('s11', 'and', 3.6) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = cam(k, ((-.4, 1.9, 2.2), (BS[0], 2.4, BS[2]), 44), ((-.6, 1.8, 1.8), (BS[0], 2.5, BS[2]), 42), pb=1.0)
        S = BRD(c, lt, ) if False else BRD(c, lt)
        slam = cl((st - .35) / .08)
        P = pz(handR='fist', handL='fist', torso=(.25 * slam, 0), head=(-.1, 0, 0))
        P = I.reach('boss', BS, .2, P, 'r', (BS[0] + .2, 1.95 - .7 * slam, BS[2] - .55))
        h = guy(S, 'boss', BS, .2, P=P, expr='angry', mouth=.5)
        img = brdd(S)
        img = shakexy(img, 14 * math.exp(-max(0, st - .43) * 7) if st > .43 else 0, lt)
        return holo(img, S, (BS[0], 4.7, BS[2]), pan_big('', 'FURIOUS', None, RED, RED, '', None, 90), (400, 110), k=(st - .4) / .1, col=RED, top=10)
    if i == 1:
        c = two(k, 6.2, 0, 2.9, 42, -.4, 0); S = BRD(c, lt)
        guy(S, 'boss', (-.9, 0, -.4), .5, P=ST(pz(armR=(1.55, .08, .05), handR='point', armL=(.15, .2, .5), twist=-.28, lean=(.06, 0.)), st), expr='determined', talk=True)
        guy(S, 'kuta', (.9, 0, -.4), -.5, P=ST(pz(head=(-.1, 0, 0)), st), expr='shock', eyes='wide')
        img = brdd(S)
        return holo(img, S, (0, 4.3, -.4), pan_big('', 'OUR OWN CONSOLE', None, CYAN, WHT, '', None, 70), (480, 120), k=st / .12, top=10)
    c = two(k, 5.8, .2, 2.9, 40, -.4, 0); S = BRD(c, lt)
    for nm, pp, yy, P in I.handshake('boss', 'kuta', (0, 0, -.4), st):
        guy(S, nm, pp, yy, P=P, expr='determined')
    return brdd(S)

# ================================================================== s12 1994. The PlayStation launches. A grey box, cheap discs, and amazing games.
@shot('s12')
def s12(u, lt, Tn):
    t1 = Wd('s12', 'the', .9) - .1; t2 = Wd('s12', 'a', 2.6, 1) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = cam(k, ((0, 4.2, 8.6), (0, 3.6, -3.0), 50), ((0, 3.9, 7.6), (0, 3.6, -3.0), 48), pb=1.0); S = STG(c, lt, 'game', True)
        img = stgd(S)
        return datehit(img, '1994', st - .02, .2, YEL, 1.0)
    if i == 1:
        # WAOUH: orbit around the console on a pedestal under a spotlight
        c = cam(k, ((2.4, 2.8, 3.0), (0, 1.8, -1.0), 42), ((-2.4, 2.4, 2.6), (0, 1.8, -1.0), 40), pb=1.0)
        S = STG(c, lt, 'game', False)
        sbox(S, (0, .7, -1.0), (.7, .7, .7), '#2a2e3a', .5)
        console(S, (0, 1.4, -1.0), lt * .6, 1.3, .8)
        add_beam(S, (0, 8, -1.0), (0, 1.4, -1.0), .1, 1.2, '#ffffff', .5)
        img = stgd(S, dof=(2.6, .05))
        return holo(img, S, (0, 3.2, -1.0), pan_big('', 'PLAYSTATION', None, CYAN, WHT, '', None, 84), (440, 120), k=st / .12, top=10)
    c = ccu(KU, k, .3, y=2.6, ty=.05); S = LAB(c, lt)
    h = guy(S, 'kuta', KU, 0.0, P=ST(pz(armR=(2.0, .3, .9), handR='grab', armL=(1.6, .3, 1.2), handL='grab', head=(-.15, 0, 0)), st), expr='laugh')
    disc(S, hand(h, 'r', (0, .02, .1)), Rx(PI / 2 - .3), 1.1)
    MS.controller(S, hand(h, 'l', (0, 0, .06)))
    img = labd(S, dof=(2.7, .06))
    return holo(img, S, (0, 4.0, -3.2), pan_big('', 'CHEAP DISCS', None, GRN, WHT, '', None, 84), (420, 120), k=st / .12, col=GRN, top=10)

# ================================================================== s13 Gamers go crazy. Over one hundred million consoles sold.
@shot('s13')
def s13(u, lt, Tn):
    t1 = Wd('s13', 'over', 1.1) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((0, 3.2, 5.6), (0, 2.6, -3.0), 44), ((0, 3.0, 4.4), (0, 2.7, -3.0), 40), pb=1.0); S = KR(c, lt)
        for nm, x, yw in (('kidA', -.8, .25), ('kidB', .8, -.25)):
            h = guy(S, nm, (x, 0, -1.2), yw, P=padd(PADP(nm, (x, 0, -1.2), yw, .03 * math.sin(lt * 9 + x)), I.bounce if False else {}), expr='laugh')
            pad(S, h)
        return krd(S)
    c = two(k, 8.6, .2, 2.7, 44, -.4, 0); S = KR(c, lt)
    for nm, pp, yy, P in I.group_jump(['kidA', 'fanA', 'kidB'], (0, 0, -.4), st, .05, gap=1.0):
        guy(S, nm, pp, yy, P=P, expr='laugh')
    I.money_burst(S, (0, 0, -1.6), st, .05, n=50, power=.8)
    img = krd(S)
    def pan(Pn): Pn.big(Pn.w / 2, 75, counter(1000000, 100000000, st, max(sd * .75, .3)) + '+', 66, GRN)
    return holo(img, S, (0, 5.3, -.4), pan, (480, 140), k=st / .12, col=GRN, top=10)

# ================================================================== s14 And Nintendo's disc player with Philips? It never even came out.
@shot('s14')
def s14(u, lt, Tn):
    t1 = Wd('s14', 'it', 1.7) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = ccu(RV0, k, -.3, y=2.8, ty=.1); S = STG(c, lt, 'phil', False)
        guy(S, 'rival', RV0, -.2, P=ST(SHRUG, st), expr='nervous')
        return stgd(S, dof=(2.8, .06))
    c = two(k, 6.4, 0, 2.9, 42, -.6, 0); S = STG(c, lt, 'phil', False)
    guy(S, 'rival', (0, 0, -.6), 0.0, P=I.kneel_sad(lt), expr='sad')
    img = stgd(S)
    def pan(Pn):
        Pn.big(Pn.w / 2, 70, 'CANCELLED', 74, RED)
        xmark(Pn, Pn.w - 60, 70, 20, RED, st / .3)
    return holo(img, S, (0, 3.6, -.6), pan, (460, 130), k=st / .1, col=RED, top=10)

# ================================================================== s15 Today, PlayStation is one of the biggest names in gaming.
@shot('s15')
def s15(u, lt, Tn):
    i, st, sd = sub(lt, [0]); k = st / sd
    c = two(k, 8.0, 0, 2.8, 44, -.4, 0); S = KR(c, lt)
    for nm, pp, yy, P in I.shoulders(['kidA', 'kuta', 'kidB'], (0, 0, -.4), st):
        guy(S, nm, pp, yy, P=P, expr='laugh')
    I.confetti(S, (0, 0, -1.4), st, .05)
    img = krd(S)
    return holo(img, S, (0, 5.0, -.4), pan_big('', 'TODAY: LEGEND', None, YEL, YEL, '', None, 80), (460, 120), k=st / .12, col=YEL, top=10)

# ================================================================== s16 And it all happened because Nintendo... -> LOOP to frame 0
@shot('s16')
def s16(u, lt, Tn):
    t1 = Wd('s16', 'because', 1.2) - .05
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = ccu(KU, k, -.3, y=2.75, ty=.1); S = LAB(c, lt)
        guy(S, 'kuta', KU, 0.0, P=ST(pz(armR=(1.1, -1.2, .3), handR='open', armL=(.4, .3, .6), head=(0, -.4, 0)), st), expr='smug', look=(-.6, 0))
        return labd(S, dof=(2.8, .06))
    kk = cl(st / sd)
    c = cam(kk, ((.65, 3.05, 2.4), (-.3, 2.7, -.6), 42), ((.45, 2.95, 1.9), (-.3, 2.75, -.6), 40), pb=1.0)
    return hook_shot(lt - Tn, 0.0, hook=(Tn - lt < .55), c=c, tl=0.0)
