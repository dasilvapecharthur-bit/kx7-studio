# ================================================================== ep19 Instant noodles (v5 "PERCER"): cast, props, sets, shots
import chip_sets as CS
from person import shade
PM.CAST.update({
 'ando':    dict(skin='#e8c09a', hair='#18181c', top='#7f9fc4', pants='#3a3a44', shoes='#1a1a20', glasses=True, hairstyle='slick', beard=None, detail='crew', sleeves='rolled', tuck=True, h=.95, w=.96, jaw=1.0, seed=1901),
 'andoold': dict(skin='#e4b894', hair='#ececf0', top='#2a3448', pants='#2a3448', shoes='#101014', glasses=True, hairstyle='slick', beard=None, tie='#c8302a', tuck=True, h=.93, w=.96, jaw=1.0, seed=1902),
 'masako':  dict(skin='#f0c8a4', hair='#16141a', top='#c84a6a', pants='#3a2a4a', shoes='#2a1e1a', glasses=False, hairstyle='wavy', beard=None, detail='crew', trim='#f4f0e4', h=.9, w=.88, jaw=.9, seed=1903),
 'banker':  dict(skin='#e4b898', hair='#2a2a2e', top='#22242c', pants='#22242c', shoes='#101014', glasses=False, hairstyle='slick', beard=None, tie='#6a6a72', tuck=True, h=1.0, w=1.02, jaw=1.04, seed=1904),
 'grocer':  dict(skin='#e0b490', hair='#3a3a3e', top='#e8e4d8', pants='#3a3428', shoes='#2a2018', glasses=True, hairstyle='slick', beard=None, detail='crew', h=.97, w=1.08, jaw=1.06, belly=1.15, seed=1905),
 'cust1':   dict(skin='#f0c8a4', hair='#1a1410', top='#3a8ad8', pants='#2a2a3a', shoes='#1a1a20', glasses=False, hairstyle='long', beard=None, detail='crew', h=.92, w=.9, jaw=.9, seed=1906),
 'cust2':   dict(skin='#e4b494', hair='#2a1a14', top='#3aa05a', pants='#3a3428', shoes='#2a1a12', glasses=False, hairstyle='spiky', beard=None, detail='crew', h=.98, w=1.0, jaw=1.0, seed=1907),
 'buyer1':  dict(skin='#f0c8a8', hair='#c8a060', top='#5a5a62', pants='#2a2a30', shoes='#141418', glasses=False, hairstyle='wavy', beard=None, tie='#2a6ad8', tuck=True, h=1.02, w=1.0, jaw=1.04, seed=1908),
 'buyer2':  dict(skin='#c89070', hair='#1a1410', top='#8a3a2a', pants='#2a2a30', shoes='#141418', glasses=True, hairstyle='curly', beard=None, tie='#e8c040', tuck=True, h=1.0, w=1.04, jaw=1.02, seed=1909),
 'kidnow':  dict(skin='#c89070', hair='#1a1410', top='#ff7a1a', pants='#2a3a6a', shoes='#e8e8ea', glasses=False, hairstyle='curly', beard=None, detail='hoodie', h=.8, w=.86, jaw=.88, seed=710),
 'kidnow2': dict(skin='#f0c8a4', hair='#5a3a1e', top='#3aa0e8', pants='#3a3a44', shoes='#d8282a', glasses=False, hairstyle='long', beard=None, detail='hoodie', h=.78, w=.84, jaw=.86, seed=711),
})
PH.update(ando=.3, andoold=1.1, masako=2.2, banker=.8, grocer=1.7, cust1=.5, cust2=1.9, buyer1=.6, buyer2=2.4)
GOLD = '#e8b048'; GOLD2 = '#c88a2a'; SOGGY = '#e8dcb0'

# ---------------- textures
def _tex19(kind):
    if kind == 'space':
        W_, H_ = 1280, 720; im = Image.new('RGB', (W_, H_), (8, 10, 30)); d = ImageDraw.Draw(im); rng = random.Random(3)
        for _ in range(220):
            x, y = rng.uniform(0, W_), rng.uniform(0, H_); r = rng.uniform(1, 3.5); d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255))
        d.ellipse((-300, 470, 760, 1400), fill=(40, 110, 220)); d.ellipse((-200, 520, 420, 900), fill=(60, 160, 90))
        # generic shuttle
        d.polygon([(760, 380), (1120, 300), (1190, 330), (1120, 360), (800, 430)], fill=(240, 240, 244))
        d.polygon([(860, 400), (960, 470), (1000, 380)], fill=(200, 200, 210))
        d.ellipse((1140, 306, 1186, 336), fill=(30, 40, 60))
        d.text((W_ / 2, 110), 'SPACE RAMEN', font=fnt(120, 'black'), fill=(255, 210, 60), anchor='mm', stroke_width=8, stroke_fill=(20, 20, 40))
        return im
    if kind == 'bust':
        W_, H_ = 1280, 720; im = Image.new('RGB', (W_, H_), (244, 240, 228)); d = ImageDraw.Draw(im)
        d.text((W_ / 2, 90), 'SAVINGS', font=fnt(100, 'black'), fill=(40, 40, 44), anchor='mm')
        pts = [(120, 220), (360, 240), (600, 300), (840, 470), (1100, 650)]
        d.line(pts, fill=(210, 30, 40), width=26); d.polygon([(1150, 690), (1050, 660), (1120, 590)], fill=(210, 30, 40))
        return im
    if kind == 'shopsign':
        W_, H_ = 900, 170; im = Image.new('RGB', (W_, H_), (150, 30, 30)); d = ImageDraw.Draw(im)
        d.text((W_ / 2, H_ / 2), 'NOODLES · RICE · TEA', font=fnt(74, 'black'), fill=(255, 226, 140), anchor='mm')
        return im
    if kind == 'pack':
        W_, H_ = 300, 220; im = Image.new('RGB', (W_, H_), (250, 246, 236)); d = ImageDraw.Draw(im)
        d.rectangle((0, 0, W_, 60), fill=(214, 40, 40)); d.rectangle((0, H_ - 40, W_, H_), fill=(214, 40, 40))
        d.ellipse((90, 76, 210, 160), fill=(232, 176, 72)); d.text((W_ / 2, 30), 'RAMEN', font=fnt(44, 'black'), fill=(255, 255, 255), anchor='mm')
        return im
    if kind == 'cup':
        W_, H_ = 400, 300; im = Image.new('RGB', (W_, H_), (250, 248, 242)); d = ImageDraw.Draw(im)
        d.rectangle((0, 110, W_, 190), fill=(214, 40, 40)); d.text((W_ / 2, 150), 'NOODLES', font=fnt(56, 'black'), fill=(255, 255, 255), anchor='mm')
        d.rectangle((0, 250, W_, 300), fill=(232, 176, 72))
        return im
    return Image.new('RGB', (64, 64), (200, 200, 200))
def tex19(kind): return stimg('ep19_' + kind, lambda: _tex19(kind))
_scr18 = scr
def scr(kind): return tex19(kind) if kind == 'space' else _scr18(kind)

# ---------------- props
def noodle_block(S, p, s=1.0, col=GOLD, R=None, seed=1):
    """fried instant-noodle block: dense mat of wavy golden strands on a slab, centre p"""
    O = V(*p); R = R if R is not None else np.eye(3, dtype=np.float32)
    S.rs.pbox(O, V(.18, .06, .18) * s, M('#b8782a' if col == GOLD else col, .35), R)
    for a in range(6):
        for b in range(6):
            x = (-.15 + a * .06) * s; z = (-.15 + b * .06) * s; ph = (a * 1.7 + b * 2.3 + seed)
            a0 = O + R @ V(x - .03 * s, .065 * s, z + .02 * s * math.sin(ph)); a1 = O + R @ V(x + .03 * s, .075 * s, z - .02 * s * math.sin(ph))
            S.rs.cap(a0, a1, .02 * s, M(('#f4c868', '#d8963a')[(a + b) % 2] if col == GOLD else shade(col, 1.1 - .2 * ((a + b) % 2)), .3))
    for r_ in range(3):
        for j in range(6):
            x = (-.15 + j * .06) * s; y = (-.035 + r_ * .035) * s
            S.rs.cap(O + R @ V(x - .03 * s, y - .01 * s * (j % 2), .185 * s), O + R @ V(x + .03 * s, y + .01 * s * (j % 2), .19 * s), .017 * s, M(('#f0c060', '#c8842a')[(j + r_) % 2] if col == GOLD else col, .3))
def bowl(S, p, s=1.0, t=0.0, soup=True, noodles=GOLD, steam=True, col='#d83a2a'):
    O = V(*p)
    S.rs.cvx(O, _cyl(.16 * s, .16 * s, 14, .26 * s), M(col, .4))
    S.rs.cvx(O + V(0, .15 * s, 0), _cyl(.265 * s, .02 * s, 14), M('#f4f0e4', .4))
    if soup:
        S.rs.ell(O + V(0, .15 * s, 0), V(.23, .025, .23) * s, M('#e8a050', .5))
        for j in range(7):
            a = j * .9; S.rs.cap(O + V(.15 * s * math.cos(a), .17 * s, .15 * s * math.sin(a)), O + V(.12 * s * math.cos(a + 1.4), .18 * s, .12 * s * math.sin(a + 1.4)), .018 * s, M(noodles, .3))
    if steam:
        for j in range(4):
            ph = (t * .6 + j / 4) % 1
            S.rs.cap(O + V(.05 * j - .08, (.3 + ph * .5) * s, 0), O + V(.05 * j - .08 + .04 * math.sin(t * 2 + j), (.45 + ph * .5) * s, 0), .012 * s, M('#f4f0ea', .05, .08 * (1 - ph)))
def kettle19(S, h, side='r', s=1.0):
    a = np.asarray(hand(h, side, (0, -.02, .06))); O = V(a[0], a[1] - .24 * s, a[2])
    S.rs.cvx(O, _cyl(.14 * s, .2 * s, 12, .1 * s), M('#c8ccd4', .7))
    S.rs.cvx(O + V(0, .2 * s, 0), _cyl(.1 * s, .03 * s, 12, .05 * s), M('#2a2a30', .4))
    S.rs.cap(O + V(-.12 * s, .06 * s, 0), O + V(-.26 * s, .2 * s, 0), .022 * s, M('#c8ccd4', .7))
    S.rs.cap(O + V(-.1 * s, .24 * s, 0), O + V(.06 * s, .24 * s, 0), .018 * s, M('#2a2a30', .4))
    return O + V(-.26 * s, .2 * s, 0)
def chopsticks(S, h, side='r', tip=None):
    a = np.asarray(hand(h, side, (0, .02, .04)))
    b = np.asarray(tip) if tip is not None else np.asarray(hand(h, side, (0, -.45, .12)))
    for dx in (-.015, .015):
        S.rs.cap(V(*(a + V(dx, 0, 0))), V(*(b + V(dx * .4, 0, 0))), .011, M('#c8a070', .3))
def pack(S, p, s=1.0, R=None):
    stbox(S, p, (.2 * s, .15 * s, .04 * s), '#ffffff', tex19('pack'), R=R, em=.05)
def cupn(S, p, s=1.0, steam=False, t=0.0, lid=True):
    """paper noodle cup (generic), base point p"""
    O = V(*p)
    S.rs.cvx(O, _cyl(.11 * s, .26 * s, 14, .15 * s), M('#f6f4ee', .3))
    S.rs.cvx(O + V(0, .1 * s, 0), _cyl(.135 * s, .07 * s, 14, .14 * s), M('#d62828', .3))
    if lid: S.rs.cvx(O + V(0, .26 * s, 0), _cyl(.152 * s, .012 * s, 14), M('#e8e4d8', .5))
    else:
        S.rs.ell(O + V(0, .25 * s, 0), V(.13, .02, .13) * s, M(GOLD, .3))
        if steam:
            for j in range(3):
                ph = (t * .6 + j / 3) % 1
                S.rs.cap(O + V(.05 * j - .05, (.35 + ph * .5) * s, 0), O + V(.05 * j - .05 + .04 * math.sin(t * 2 + j), (.5 + ph * .5) * s, 0), .012 * s, M('#f4f0ea', .05, .08 * (1 - ph)))
def hammer(S, h, side='r'):
    a = np.asarray(hand(h, side, (0, .1, .04))); b = np.asarray(hand(h, side, (0, -.32, .06)))
    S.rs.cap(V(*a), V(*b), .032, M('#a8743a', .3))
    S.rs.pbox(V(*(a + (a - b) * .12)), V(.14, .07, .07), M('#5a5a62', .8), h['R_' + side])
def pin19(S, h, side, kind, s=1.0, **kw):
    if kind == 'block': noodle_block(S, hand(h, side, (0, -.02, .16 * s)), s, kw.get('col', GOLD), h['R_' + side])
    elif kind == 'bowl': bowl(S, hand(h, side, (0, -.12, .18)), s, CUR[0], **kw)
    elif kind == 'cup': cupn(S, hand(h, side, (0, -.16, .1)), s, **kw)
    elif kind == 'pack': pack(S, hand(h, side, (0, 0, .07)), s, h['R_' + side])

# ---------------- sets
def wok(S, p, t=0.0, s=1.0, bub=True):
    O = V(*p)
    S.rs.cvx(O, _cyl(.45 * s, .45 * s, 12, .5 * s), M('#1e1e22', .5))
    S.rs.cvx(O + V(0, .4 * s, 0), _cyl(.46 * s, .03 * s, 12), M('#d8a030', .7, .25))
    for sx in (-1, 1): sbox(S, tuple(O + V(sx * .55 * s, .38 * s, 0)), tuple(V(.08, .03, .05) * s), '#1e1e22', .4)
    if bub:
        for j in range(10):
            ph = (t * 3 + j / 10) % 1; a = j * 2.4
            S.rs.ell(O + V(math.cos(a) * .3 * s, (.44 + .04 * ph) * s, math.sin(a) * .3 * s), V(.04, .03, .04) * s * (.5 + ph), M('#ffe8a0', .6, .2))
WB = -2.55       # shed workbench centre z (top y 1.25)
def shed19(S, t=0.0, night=False, fry=True, rods=True, fails=False):
    """Ando's tiny backyard shed (10 m2): plank walls, window onto the sunny garden, workbench with gas burner + wok of oil,
    noodle strands drying on bamboo rods, flour sacks, bowls; bare bulb"""
    wall = '#8a6440' if not night else '#5a4430'
    V4.window_wall(S, -4.4, [(-3.4, 4.3, 1.4, 1.5), (3.6, 4.3, 1.1, 1.5)], col=wall, frame='#e8dcc0', curtains=None, glare=False, motes_t=t)
    V4.side_walls(S, shade(wall, .92)); V4.ceiling(S, 7.4, '#6a4c30')
    V4.outside_suburb(S, -6.0, t, night=night)
    def deco():
        for k in range(14):
            x = -7.6 + k * 1.15
            if abs(x + 3.4) < 1.6 or abs(x - 3.6) < 1.2: continue
            sbox(S, (x, 4.5, -4.16), (.02, 4.5, .01), shade(wall, .7), .2)
        sbox(S, (.1, 5.1, -4.1), (1.1, .05, .25), '#5a3a22', .3)
        for j in range(5): S.rs.cvx(V(-.7 + j * .4, 5.15, -4.05), _cyl(.13, .22, 10, .18), M(('#d83a2a', '#f4f0e4', '#2a5a8a')[j % 3], .4))
        SX.wall_clock2(S, (5.8, 5.6, -4.16), 0, 4 if night else 10, 10)
    snc(S, deco)
    # workbench
    sbox(S, (0.4, 1.21, WB), (2.6, .04, .62), '#a87a4a', .3)
    for sx in (-1, 1):
        for sz in (-1, 1): sbox(S, (.4 + sx * 2.45, .6, WB + sz * .5), (.07, .6, .07), '#6a4a2a', .3)
    # burner + wok (left)
    sbox(S, (-1.2, 1.4, WB), (.32, .15, .3), '#3a3a40', .5)
    if fry:
        for j in range(6):
            a = j * 1.05 + t * 3; S.rs.ell(V(-1.2 + .12 * math.cos(a), 1.57, WB + .12 * math.sin(a)), V(.05, .03, .05), M('#5aa8ff', .1, 1.6))
        _al(S, (-1.2, 1.8, WB + .6), '#ff9a40', .5, 2.2)
    wok(S, (-1.2, 1.56, WB), t, .8, fry)
    # flour sacks, bowls, kettle
    CS.sack(S, (2.2, 1.25, WB - .2), .8, '#e8dcc0'); CS.sack(S, (2.75, 1.25, WB + .05), .7, '#d8c8a0')
    for j in range(3): S.rs.cvx(V(.5 + j * .42, 1.25, WB + .25), _cyl(.12, .12, 12, .18), M('#f4f0e4', .4))
    if fails:
        S.rs.ell(V(.92, 1.4, WB + .25), V(.14, .06, .14), M(SOGGY, .2))
        noodle_block(S, (1.34, 1.41, WB + .25), .55, '#8a5a2a', seed=4)
    # drying rods with noodle strands
    if rods:
        for rz in (-1.45, -.95):
            S.rs.cap(V(-2.6, 3.95, rz), V(2.9, 3.95, rz), .03, M('#c8b070', .3))
            for j in range(22):
                x = -2.4 + j * .24 + (.08 if rz > -1 else 0)
                sw = .02 * math.sin(t * 1.3 + j)
                S.rs.cap(V(x, 3.94, rz), V(x + sw, 3.2 + .1 * math.sin(j * 2.1), rz + .02), .012, M('#f2e2b0', .3))
        for x in (-2.75, 3.05):
            S.rs.cap(V(x, 0, -1.2), V(x, 4.1, -1.2), .05, M('#8a6a3a', .3))
    F.SX.plant(S, (-6.2, 0, -3.2), 1.2, seed=9)
    sbox(S, (5.4, .5, -3.4), (.6, .5, .5), '#6a4a2a', .3)
    CS.sack(S, (5.4, 1.0, -3.4), .9, '#e8dcc0')
    pendant(S, (.4, 7.4, -1.6), 1.0, .6 if not night else 1.0, '#ffe0b0', 2.6, '#3a3a3e')
def shed_ground(): return V4.rug_ground(('#9a7650', '#90704a'), ('#b87a3a', '#d8b070'), rx=(-2.4, 2.4), rz=(-1.6, 2.2))
def SH19(c, lt, night=False, fry=True, rods=True, fails=False, shake=0.0):
    S = V4.scene_int(c, lt, shake=shake); S.look = dict(V4.LOOK_INT, expo=(1.0 if not night else .85)); shed19(S, lt, night, fry, rods, fails); return S
def shd(S, dof=None): return done(S, shed_ground(), dof)

def _tempura_wok(S, p, s=1.0, t=0.0):
    wok(S, p, t, .85, True)
    for j in range(4):
        a = j * 1.6 + .4; q = V(*p) + V(.2 * math.cos(a), .4, .2 * math.sin(a))
        S.rs.ell(q, V(.09, .04, .05), M('#f0c060', .4), Ry(a))
def KIT(c, lt):
    S = V4.scene_int(c, lt); S.look = dict(V4.LOOK_INT, expo=.92)
    g = F.kitchen43.__globals__; old = g['soup_pot']; g['soup_pot'] = _tempura_wok
    try: F.kitchen43(S, lt)
    finally: g['soup_pot'] = old
    return S
def kid(S, dof=None): return done(S, F.kitchen_ground(), dof)

def shop19(S, t=0.0, sold=False):
    """1958 grocery: shelves, counter, a pyramid of red ramen packs on the counter (gone when sold out)"""
    CS.store26(S, t, False, False)
    if not sold:
        for r_ in range(3):
            for j in range(4 - r_): pack(S, (-1.0 + .42 * j + .21 * r_, 1.62 + .31 * r_, -2.55), 1.0)
    else:
        stbox(S, (0, 3.75, -2.7), (.55, .2, .02), '#ffffff', stimg('ep19_soldout', lambda: _soldout()), em=.4)
def _soldout():
    im = Image.new('RGB', (440, 160), (214, 30, 30)); d = ImageDraw.Draw(im)
    d.text((220, 80), 'SOLD OUT', font=fnt(84, 'black'), fill=(255, 255, 255), anchor='mm'); return im
def SHP(c, lt, sold=False):
    S = V4.scene_int(c, lt); S.look = dict(V4.LOOK_INT, expo=1.0); shop19(S, lt, sold); return S
def shpd(S, dof=None): return done(S, CS.wood_floor(), dof)

def OFF(c, lt, kind='chart'):
    S = V4.scene_int(c, lt); S.look = dict(V4.LOOK_INT, expo=.95)
    g = office50.__globals__; old = g['tex']; g['tex'] = scr_office
    try: office50(S, lt, kind)
    finally: g['tex'] = old
    return S
_tex18 = tex
def _cu():
    im = Image.new('RGB', (1280, 240), (30, 40, 70)); d = ImageDraw.Draw(im)
    d.text((640, 120), 'CREDIT UNION · OSAKA', font=fnt(80, 'black'), fill=(240, 210, 120), anchor='mm'); return im
CUSIGN = ['cu']
def _usa():
    im = Image.new('RGB', (1280, 240), (30, 40, 70)); d = ImageDraw.Draw(im)
    d.text((640, 120), 'NEW YORK · USA', font=fnt(80, 'black'), fill=(240, 210, 120), anchor='mm'); return im
def scr_office(kind):
    if kind == 'bust': return tex19(kind)
    if kind == 'kutol': return stimg('ep19_usa', _usa) if CUSIGN[0] == 'usa' else stimg('ep19_cu', _cu)
    return _tex18(kind)

def KN19(c, lt):
    S = V4.scene_int(c, lt); S.look = dict(V4.LOOK_INT, expo=.95); MS.kids_now(S, lt)
    for j, x in enumerate((-1.7, -1.1, 1.2, 1.8)): cupn(S, (x, 0, -1.3 + .3 * (j % 2)), 1.6)
    return S

# ---------------- hook (frame 0 / loop)
A0 = (-.3, 0, .55)
def ANDOHOLD(lt):
    P = pz(handR='grab', armL=(1.2, .5, 1.5), handL='point', head=(-.12, -.15, .05), shrug=.5, lean=(-.04, 0.))
    return I.reach('ando', A0, .15, P, 'r', (A0[0] + .38, 2.3 + .03 * math.sin(lt * 3), A0[2] + .48))
def hook_shot(lt, k, hook=True, c=None, tl=None):
    """FRAME 0 / LOOP: sunny backyard shed, wok of oil bubbling + noodles drying on rods behind; Ando big in the foreground,
    shocked-excited, holding up a golden fried instant-noodle block, pointing at it"""
    c = c or cam(k, ((-.05, 2.62, 3.75), (-.1, 2.45, -2.4), 44), ((-.15, 2.58, 3.4), (-.12, 2.47, -2.4), 43), pb=1.0)
    S = SH19(c, lt, False, True, True)
    h = guy(S, 'ando', A0, .15, P=ANDOHOLD(lt), expr='excited', mouth=.6, eyes='wide', blink=0.0)
    pin19(S, h, 'r', 'block', 1.0)
    img = shd(S, dof=(2.6, .05))
    if hook: img = hooktext(img, [('BORN IN', WHT), ('A SHED?!', YEL)], lt if tl is None else tl, y=.11, settle=False)
    return img

# ================================================================== s01 Instant noodles were born in a tiny backyard shed. Seriously.
@shot('s01')
def s01(u, lt, Tn):
    t1 = Wd('s01', 'seriously', 2.6) - .1
    kk = cl(lt / max(Tn, .1))
    if lt < t1: return hook_shot(lt, kk)
    img = hook_shot(lt, kk, hook=False)
    return hooktext(img, [('SERIOUSLY.', YEL)], lt - t1, y=.11, settle=True)

# ================================================================== s02 Japan, 1957. Momofuku Ando's credit union goes bust. He loses everything, except a rented house.
AB = (-.6, 0, -1.0); BK = (.9, 0, -1.2)
@shot('s02')
def s02(u, lt, Tn):
    CUSIGN[0] = 'cu'
    t1 = Wd('s02', 'momofuku', 1.4) - .1; t2 = Wd('s02', 'he', 4.0) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = cam(k, ((-.2, 3.8, 5.4), (.2, 3.4, -2.0), 46), ((-.1, 3.6, 4.6), (.2, 3.4, -2.0), 44), pb=1.0); S = OFF(c, lt, 'chart')
        guy(S, 'ando', AB, .3, P=ST(pz(armR=(.5, .2, .8), handR='open', armL=(.4, .3, .6), head=(-.05, .2, 0)), st), expr='happy', talk=True)
        guy(S, 'banker', BK, -.4, P=ST(pz(armL=(.4, .3, .6), armR=(.4, .3, .6), head=(0, -.3, 0)), st), expr='neutral')
        img = done(S, office_ground())
        return datehit(img, 'JAPAN 1957', st - .02, .3, YEL, 1.3)
    if i == 1:
        c = cam(k, ((1.6, 4.0, .2), (2.6, 4.6, -4.1), 40), ((1.9, 4.3, -.4), (2.6, 4.6, -4.1), 38), pb=1.0)
        S = OFF(c, lt, 'bust')
        img = done(S, office_ground())
        return holo(img, S, (2.6, 6.0, -4.0), pan_big('', 'BANKRUPT', None, RED, RED, '', None, 110), (420, 130), k=st / .1, col=RED, top=10)
    c = ccu(AB, k, .3, y=2.75, ty=.1); S = OFF(c, lt, 'chart')
    guy(S, 'ando', AB, .15, P=ST(pz(armR=(.9, .3, 1.5), handR='open', armL=(.9, .3, 1.5), handL='open', head=(.15, 0, 0), shrug=.9), st), expr='shock', mouth=.6)
    img = done(S, office_ground(), dof=(2.6, .05))
    t3 = Wd('s02', 'except', 5.2) - t2 - .1
    if st > t3: return holo(img, S, (AB[0], 4.1, AB[2]), pan_big('', 'RENTED HOUSE', None, ORG, WHT, '', None, 90), (460, 120), k=(st - t3) / .1, col=ORG, top=10)
    return holo(img, S, (AB[0], 4.1, AB[2]), pan_big('', 'LOST IT ALL', None, RED, WHT, '', None, 96), (440, 120), k=(st - .3) / .1, col=RED, top=10)

# ================================================================== s03 He's forty-seven. Most people would give up.
@shot('s03')
def s03(u, lt, Tn):
    t1 = Wd('s03', 'most', 1.0) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = ccu(A0, k, -.3, y=2.75, ty=.1, d0=2.8, d1=2.4); S = SH19(c, lt, False, False, False)
        guy(S, 'ando', A0, .0, P=ST(pz(armR=(.4, .3, .6), armL=(.4, .3, .6), head=(.25, 0, 0), torso=(.15, 0)), st), expr='sad')
        img = shd(S, dof=(2.5, .05))
        return holo(img, S, (A0[0], 4.0, A0[2]), pan_big('', 'AGE 47', None, YEL, YEL, '', None, 110), (340, 130), k=st / .1, col=YEL, top=10)
    c = two(k, 6.2, 0, 2.6, 42, -.3, 0); S = SH19(c, lt, False, False, False)
    guy(S, 'ando', (0, 0, -.3), 0.0, P=ST(I.kneel_sad(st), st), expr='sad')
    return shd(S)

# ================================================================== s04 Instead, he builds a tiny shed in his backyard. Ten square meters.
@shot('s04')
def s04(u, lt, Tn):
    t1 = Wd('s04', 'ten', 2.4) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((1.0, 3.2, .7), (.25, 2.45, -2.6), 50), ((.85, 3.1, .2), (.25, 2.45, -2.6), 48), pb=1.0); S = SH19(c, lt, False, False, False)
        P = pz(handR='grab', handL='grab', head=(.3, .1, 0), torso=(.35, 0), lean=(.1, 0))
        ham = (.55, 1.45 + .18 * abs(math.sin(lt * 7)), WB - .05)
        P = I.reach('ando', (.2, 0, -3.35), .0, P, 'r', ham); P = I.reach('ando', (.2, 0, -3.35), .0, P, 'l', (-.15, 1.28, WB))
        h = guy(S, 'ando', (.2, 0, -3.35), .0, P=P, expr='determined')
        hammer(S, h, 'r')
        sbox(S, (.1, 1.29, WB + .05), (.45, .04, .1), '#c8985a', .3)
        img = shd(S, dof=(2.6, .05))
        return holo(img, S, (.2, 4.4, -3.3), pan_big('', 'BACKYARD SHED', None, ORG, WHT, '', None, 84), (480, 120), k=st / .12, col=ORG, top=10)
    c = cam(k, ((0, 3.4, 5.2), (0, 2.6, -2.4), 50), ((0, 3.6, 4.6), (0, 2.6, -2.4), 52), pb=1.0); S = SH19(c, lt, False, False, False)
    guy(S, 'ando', (0, 0, -.6), 0.0, P=ST(pz(armR=(1.8, .9, .3), handR='open', armL=(1.8, .9, .3), handL='open', head=(-.1, 0, 0)), st), expr='happy')
    img = shd(S)
    return holo(img, S, (0, 4.6, -.6), pan_big('', '10 m²', None, YEL, YEL, '', None, 120), (320, 140), k=st / .1, col=YEL, top=10)

# ================================================================== s05 His crazy goal: noodles anyone can cook with just hot water.
@shot('s05')
def s05(u, lt, Tn):
    t1 = Wd('s05', 'just', 2.2) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = ccu(A0, k, .3, y=2.75, ty=.1); S = SH19(c, lt, False, False, True)
        h = guy(S, 'ando', A0, .1, P=ST(pz(armR=(2.6, .3, .3), handR='point', armL=(.4, .3, .6), head=(-.15, 0, 0)), st), expr='excited', talk=True)
        img = shd(S, dof=(2.6, .05))
        return holo(img, S, (A0[0], 4.1, A0[2]), pan_big('', 'NOODLES', None, YEL, YEL, '', None, 110), (380, 130), k=st / .1, col=YEL, top=10)
    c = cam(k, ((.75, 3.0, 1.3), (.7, 2.35, WB - .4), 50), ((.7, 2.9, .8), (.7, 2.35, WB - .4), 48), pb=1.0); S = SH19(c, lt, False, False, True)
    AP = (.65, 0, -3.51)
    P = pz(handR='grab', handL='open', head=(.35, 0, 0), torso=(.3, 0))
    P = I.reach('ando', AP, 0.0, P, 'r', (.95, 1.92, WB + .35))
    h = guy(S, 'ando', AP, 0.0, P=P, expr='think')
    sp = kettle19(S, h, 'r')
    bowl(S, (.6, 1.25, WB + .42), 1.1, lt, soup=False, steam=False)
    noodle_block(S, (.6, 1.45, WB + .42), .8)
    S.rs.cap(sp, V(.62, 1.5, WB + .42), .02, M('#cfe8ff', .9, .6))
    img = shd(S, dof=(1.7, .05))
    return holo(img, S, (.6, 2.7, WB + .4), pan_big('', 'JUST HOT WATER', None, CYAN, CYAN, '', None, 84), (480, 120), k=st / .1, col=CYAN, top=10)

# ================================================================== s06 For a whole year, alone, not one day off. He sleeps four hours a night.
@shot('s06')
def s06(u, lt, Tn):
    t1 = Wd('s06', 'he', 3.0) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((.2, 3.0, 2.8), (-.7, 2.1, -2.6), 44), ((0, 2.9, 2.2), (-.7, 2.1, -2.6), 42), pb=1.0); S = SH19(c, lt, True, True, True)
        AW = (-.45, 0, -3.4)
        P = pz(handL='grab', handR='flat', head=(.35, 0, 0), torso=(.3, 0))
        P = I.reach('ando', AW, 0.0, P, 'l', (-1.05 + .06 * math.sin(lt * 4), 2.05, WB - .05))
        P = I.reach('ando', AW, 0.0, P, 'r', (.0, 1.29, WB))
        h = guy(S, 'ando', AW, 0.0, P=P, expr='determined')
        chopsticks(S, h, 'l', (-1.15 + .06 * math.sin(lt * 4), 1.8, WB))
        img = shd(S, dof=(2.8, .05))
        return holo(img, S, (-.9, 4.4, -3.3), pan_big('', '365 DAYS', None, YEL, YEL, '', None, 110), (380, 130), k=st / .1, col=YEL, top=10)
    c = ccu(A0, k, -.3, y=2.75, ty=.1); S = SH19(c, lt, True, True, True)
    yawn = cl((st - .2) / .4) * (1 - cl((st - 1.6) / .4))
    guy(S, 'ando', A0, .1, P=ST(pz(armR=(2.7, .4, .5), handR='fist', armL=(.4, .3, .6), head=(-.2, 0, .1)), st), expr='tired', mouth=.9 * yawn, mshape='O')
    img = shd(S, dof=(2.6, .05))
    return holo(img, S, (A0[0], 4.1, A0[2]), pan_big('', '4H SLEEP', None, CYAN, WHT, '', None, 100), (360, 120), k=st / .1, col=CYAN, top=10)

# ================================================================== s07 Too soggy. Too hard. Fail. Fail. Fail.
@shot('s07')
def s07(u, lt, Tn):
    t1 = Wd('s07', 'hard', .9) - .2; t2 = Wd('s07', 'fail', 1.6) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i < 2:
        c = cam(k, ((.9, 2.5, 1.1), (.9, 1.5, WB + .25), 40), ((.9, 2.4, .8), (.9, 1.5, WB + .25), 38), pb=1.0); S = SH19(c, lt, True, False, True, True)
        img = shd(S, dof=(1.5, .05))
        return holo(img, S, ((.92, 2.3, WB + .25) if i == 0 else (1.34, 2.3, WB + .25)), pan_big('', ('TOO SOGGY' if i == 0 else 'TOO HARD'), None, RED, WHT, '', None, 96), (420, 120), k=st / .08, col=RED, top=10)
    c = two(k, 6.0, 0, 2.6, 42, -.3, 0); S = SH19(c, lt, True, True, True, True)
    P = pz(armR=(2.6, .5, 1.4), handR='fist', armL=(2.6, .5, 1.4), handL='fist', head=(-.1, .3 * math.sin(lt * 8), 0), shrug=.6)
    guy(S, 'ando', (0, 0, -.3), 0.0, P=ST(P, st), expr='angry', mouth=.6)
    img = shd(S)
    n = 1 + int(cl(st / max(sd, .1)) * 2.99)
    return holo(img, S, (0, 4.3, -.3), pan_big('', ' '.join(['FAIL'] * n), None, RED, RED, '', None, 90), (520, 120), k=st / .08, col=RED, top=10)

# ================================================================== s08 Then one night, his wife Masako is frying tempura.
MK = (-2.0, 0, -3.35); MKT = (-1.72, 1.82, -2.9); MKC = (-2.0, 1.78, -2.45); AK = (.1, 0, -.55)
@shot('s08')
def s08(u, lt, Tn):
    t1 = Wd('s08', 'masako', 1.6) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((-.6, 3.0, 3.9), (-1.0, 2.2, -2.4), 46), ((-.8, 2.9, 3.3), (-1.0, 2.2, -2.4), 44), pb=1.0); S = KIT(c, lt)
        P = pz(handR='grab', armL=(.5, .3, .7), head=(.25, .2, 0), torso=(.15, 0))
        P = I.reach('masako', MK, 0.0, P, 'r', MKT)
        h = guy(S, 'masako', MK, 0.0, P=P, expr='happy')
        chopsticks(S, h, 'r', MKC)
        img = kid(S)
        return holo(img, S, (-2.0, 4.5, -3.35), pan_big('', 'MASAKO', None, PINK, WHT, '', None, 90), (360, 120), k=st / .12, col=PINK, top=10)
    c = ccu(MK, k, .35, y=2.65, ty=-.25, d0=2.6, d1=2.3); S = KIT(c, lt)
    P = pz(handR='grab', armL=(.5, .3, .7), head=(.15, .1, 0), torso=(.15, 0))
    P = I.reach('masako', MK, 0.0, P, 'r', MKT)
    h = guy(S, 'masako', MK, 0.0, P=P, expr='happy', talk=True)
    chopsticks(S, h, 'r', MKC)
    img = kid(S, dof=(2.4, .05))
    return holo(img, S, (-2.0, 2.6, -2.45), pan_big('', 'TEMPURA', None, YEL, YEL, '', None, 100), (360, 120), k=st / .1, col=YEL, top=10)

# ================================================================== s09 The batter bubbles, the water escapes... and he gets it. Fry the noodles!
@shot('s09')
def s09(u, lt, Tn):
    t1 = Wd('s09', 'and', 2.0) - .1; t2 = Wd('s09', 'fry', 3.0) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:   # waouh: camera dives into the bubbling pot
        c = cam(k, ((-1.45, 2.85, -1.0), (-2.0, 1.76, -2.45), 42), ((-1.65, 2.55, -1.45), (-2.0, 1.76, -2.45), 40), pb=1.0); S = KIT(c, lt)
        for j in range(5):
            a = j * 1.3 + lt; S.rs.ell(V(-2.0 + .18 * math.cos(a), 1.79, -2.45 + .18 * math.sin(a)), V(.05, .035, .05), M('#fff0b0', .4, .3))
        img = kid(S, dof=(1.0, .08))
        return holo(img, S, (-2.0, 2.4, -2.45), pan_big('', 'WATER OUT!', None, CYAN, CYAN, '', None, 96), (400, 120), k=st / .1, col=CYAN, top=10)
    if i == 1:
        c = ccu(AK, k, .3, y=2.75, ty=.1); S = KIT(c, lt)
        guy(S, 'ando', AK, -.3, P=ST(pz(armR=(2.6, .3, .3), handR='point', armL=(.4, .3, .6), head=(-.15, 0, 0)), st), expr='shock', eyes='wide')
        return kid(S, dof=(2.6, .05))
    c = two(k, 7.2, 0, 2.8, 44, -1.2, -.95); S = KIT(c, lt)
    for nm, pp, yy, P in I.group_jump(['ando'], (-.05, 0, -.45), st, .05, h=.8):
        guy(S, nm, pp, yy - .3, P=P, expr='excited')
    P = pz(handR='grab', armL=(.5, .3, .7), head=(.0, .5, 0))
    P = I.reach('masako', MK, 0.0, P, 'r', MKT)
    h = guy(S, 'masako', MK, 0.0, P=P, expr='laugh')
    chopsticks(S, h, 'r', MKC)
    img = kid(S)
    return holo(img, S, (-1.25, 4.6, -2.4), pan_big('', 'FRY THEM!', None, YEL, YEL, '', None, 110), (400, 130), k=st / .1, col=YEL, top=10)

# ================================================================== s10 Frying dries them full of tiny holes. Add hot water, and they come back to life.
@shot('s10')
def s10(u, lt, Tn):
    t1 = Wd('s10', 'add', 2.0) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((-.3, 2.8, .7), (-.8, 2.3, WB), 42), ((-.45, 2.7, .3), (-.8, 2.3, WB), 40), pb=1.0); S = SH19(c, lt, False, True, True)
        P = pz(handR='grab', handL='open', head=(.3, -.2, 0), torso=(.25, 0))
        AW = (-.45, 0, -3.4)
        tip = (-1.2, 2.2 + .15 * cl(st / 1.0), WB + .1)
        P = I.reach('ando', AW, -.1, P, 'r', (tip[0] + .05, tip[1] + .25, tip[2] - .25))
        h = guy(S, 'ando', AW, -.1, P=P, expr='happy')
        chopsticks(S, h, 'r', tip)
        noodle_block(S, (tip[0], tip[1] - .08, tip[2]), .7)
        img = shd(S, dof=(1.6, .05))
        return holo(img, S, (-1.2, 3.3, WB), pan_big('', 'TINY HOLES', None, YEL, YEL, '', None, 100), (400, 120), k=st / .1, col=YEL, top=10)
    c = cam(k, ((.6, 2.35, .3), (.6, 1.45, WB + .4), 38), ((.6, 2.2, -.1), (.6, 1.45, WB + .4), 34), pb=1.0); S = SH19(c, lt, False, False, True)
    kk = cl(st / sd)
    bowl(S, (.6, 1.25, WB + .42), 1.1, lt, soup=kk > .25, steam=False)
    if kk < .5: noodle_block(S, (.6, 1.45 - .05 * kk, WB + .42), .8 * (1 - .5 * kk))
    h = guy(S, 'ando', (.75, 0, -3.51), 0.0, P=I.reach('ando', (.75, 0, -3.51), 0.0, pz(handR='grab', head=(.35, 0, 0), torso=(.3, 0)), 'r', (1.0, 1.92, WB + .35)), expr='happy')
    sp = kettle19(S, h, 'r')
    if kk < .4: S.rs.cap(sp, V(.62, 1.5, WB + .42), .025, M('#cfe8ff', .9, .6))
    img = shd(S, dof=(1.3, .05))
    return holo(img, S, (.6, 2.3, WB + .4), pan_big('', 'ALIVE!', None, GRN, GRN, '', None, 110), (320, 130), k=(st - .5) / .1, col=GRN, top=10)

# ================================================================== s11 Chicken Ramen hits shops: six times the price of fresh noodles. Shops say: nobody will buy that.
GR = (.45, 0, -3.35)
@shot('s11')
def s11(u, lt, Tn):
    t1 = Wd('s11', 'six', 1.4) - .1; t2 = Wd('s11', 'shops', 3.3, 1) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = cam(k, ((-.25, 3.0, 3.0), (-.25, 2.0, -2.6), 44), ((-.25, 2.8, 2.2), (-.25, 2.0, -2.6), 42), pb=1.0); S = SHP(c, lt)
        guy(S, 'grocer', GR, 0.0, P=pz(armL=(.4, .3, .6), armR=(.4, .3, .6), head=(.1, -.3, 0)), expr='sceptic')
        img = shpd(S, dof=(3.2, .05))
        return holo(img, S, (-.4, 3.8, -2.55), pan_big('', 'CHICKEN RAMEN', None, YEL, YEL, '', None, 84), (480, 120), k=st / .12, col=YEL, top=10)
    if i == 1:
        c = ccu((-.6, 0, -1.4), k, .3, y=2.75, ty=.1); S = SHP(c, lt)
        h = guy(S, 'cust1', (-.6, 0, -1.4), .1, P=ST(I.reach('cust1', (-.6, 0, -1.4), .1, pz(handR='grab', armL=(.4, .3, .6), head=(-.1, 0, 0)), 'r', (.0, 2.05, -.95)), st), expr='shock', eyes='wide')
        pack(S, hand(h, 'r', (0, 0, .07)), 1.25, R=None)
        img = shpd(S, dof=(2.6, .05))
        return holo(img, S, (-.6, 4.1, -1.4), pan_big('', '6x PRICE', None, RED, RED, '', None, 110), (380, 130), k=st / .1, col=RED, top=10)
    c = ccu(GR, k, -.3, y=2.75, ty=.1, d0=3.0, d1=2.6); S = SHP(c, lt); S.look['expo'] = .78
    guy(S, 'grocer', GR, 0.0, P=ST(pz(armR=(1.2, .4, 1.8), handR='flat', armL=(1.2, .4, 1.8), handL='flat', head=(0, .35 * math.sin(lt * 8), 0)), st), expr='sceptic', talk=True)
    img = shpd(S, dof=(2.9, .05))
    return bubble(img, S, (GR[0], 3.7, GR[2]), 'NOBODY WILL BUY!', k=st / .08, col=RED, sz=44)

# ================================================================== s12 Sold out. Everywhere.
@shot('s12')
def s12(u, lt, Tn):
    c = cam(cl(lt / Tn), ((0, 3.4, 6.4), (0, 2.6, -2.0), 48), ((0, 3.3, 6.0), (0, 2.6, -2.0), 50), pb=1.0); S = SHP(c, lt, sold=True)
    for nm, pp, yy, P in I.group_jump(['cust1', 'grocer', 'cust2'], (0, 0, -.6), lt, .1, gap=1.4):
        guy(S, nm, pp, yy, P=P, expr='laugh')
    I.money_burst(S, (0, -.3, -2.3), lt, .15)
    img = shpd(S)
    return holo(img, S, (0, 4.6, -.6), pan_big('', 'SOLD OUT!', None, GRN, GRN, '', None, 110), (420, 130), k=lt / .1, col=GRN, top=10)

# ================================================================== s13 Years later in America, he sees buyers break his noodles into paper cups. So he invents Cup Noodles.
B1 = (-.7, 0, -3.14); B2 = (.55, 0, -3.14)
@shot('s13')
def s13(u, lt, Tn):
    CUSIGN[0] = 'usa'
    t1 = Wd('s13', 'he', 1.2) - .1; t2 = Wd('s13', 'so', 3.9) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = cam(k, ((-.2, 3.8, 5.2), (.2, 3.0, -2.0), 46), ((-.1, 3.6, 4.4), (.2, 3.0, -2.0), 44), pb=1.0); S = OFF(c, lt, 'up')
        guy(S, 'ando', (0, 0, -.6), 0.0, P=ST(pz(armL=(.4, .3, .6), armR=(1.0, .4, 1.4), handR='open', head=(-.05, 0, 0)), st), expr='happy', talk=True)
        img = done(S, office_ground())
        return datehit(img, 'USA', st - .02, .3, YEL, 1.2)
    if i == 1:
        c = cam(k, ((-.1, 3.5, 1.7), (-.1, 2.4, -2.6), 46), ((-.1, 3.4, 1.2), (-.1, 2.35, -2.6), 44), pb=1.0); S = OFF(c, lt, 'up')
        brk = cl((st - .4) / .6)
        for nm, pp, cx in (('buyer1', B1, -.4), ('buyer2', B2, .2)):
            P = pz(handR='grab', handL='grab', head=(.35, 0, 0), torso=(.3, 0))
            P = I.reach(nm, pp, 0.0, P, 'r', (cx + .12 + .08 * brk, 1.62, -2.35)); P = I.reach(nm, pp, 0.0, P, 'l', (cx - .12 - .08 * brk, 1.62, -2.35))
            guy(S, nm, pp, 0.0, P=P, expr='happy')
            cupn(S, (cx, 1.29, -2.3), .9, lid=False)
            noodle_block(S, (cx - .07 - .06 * brk, 1.66, -2.35), .45, R=Rz(.3 * brk), seed=2)
            noodle_block(S, (cx + .07 + .06 * brk, 1.66, -2.35), .45, R=Rz(-.3 * brk), seed=3)
        img = done(S, office_ground(), dof=(2.6, .05))
        return holo(img, S, (-.1, 3.9, -2.0), pan_big('', 'PAPER CUPS', None, CYAN, CYAN, '', None, 96), (400, 120), k=st / .1, col=CYAN, top=10)
    c = ccu((0, 0, -.6), k, .3, y=2.75, ty=.1); S = OFF(c, lt, 'up')
    P = I.reach('ando', (0, 0, -.6), 0.0, pz(handR='grab', armL=(1.2, .5, 1.5), handL='point', head=(-.1, -.1, 0)), 'r', (.55, 2.15, -.2))
    h = guy(S, 'ando', (0, 0, -.6), 0.0, P=ST(P, st), expr='excited', talk=True)
    cupn(S, tuple(np.asarray(hand(h, 'r', (0, -.02, .1))) - V(0, .12, 0)), 1.1)
    img = done(S, office_ground(), dof=(2.6, .05))
    return holo(img, S, (0, 4.1, -.6), pan_big('', 'CUP NOODLES', None, YEL, YEL, '', None, 100), (440, 130), k=(st - .3) / .1, col=YEL, top=10)

# ================================================================== s14 At ninety-five, his noodles fly to space. He eats ramen almost every day until ninety-six.
AO = (-.3, 0, -.6)
@shot('s14')
def s14(u, lt, Tn):
    CUSIGN[0] = 'usa'
    t1 = Wd('s14', 'he', 2.4) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((.3, 3.4, 5.8), (.1, 3.6, -2.0), 52), ((.2, 3.4, 5.0), (.1, 3.6, -2.0), 50), pb=1.0); S = STG(c, lt, 'space', False)
        P = pz(armR=(2.6, .5, .4), handR='point', handL='grab', head=(-.2, -.3, 0))
        P = I.reach('andoold', AO, .15, P, 'l', (AO[0] - .4, 2.25, AO[2] + .35))
        h = guy(S, 'andoold', AO, .15, P=ST(P, st), expr='laugh')
        cupn(S, tuple(np.asarray(hand(h, 'l', (0, -.02, .1))) - V(0, .12, 0)), 1.0)
        img = stgd(S)
        return datehit(img, 'AGE 95', st - .02, .5, CYAN, 1.6)
    c = ccu(AO, k, .3, y=2.7, ty=.05, d0=2.7, d1=2.3); S = OFF(c, lt, 'up')
    P = pz(handR='grab', handL='grab', head=(.2, 0, 0))
    P = I.reach('andoold', AO, 0.0, P, 'l', (AO[0] - .1, 1.84, AO[2] + .62))
    P = I.reach('andoold', AO, 0.0, P, 'r', (AO[0] + .2, 2.12 + .04 * math.sin(lt * 5), AO[2] + .5))
    h = guy(S, 'andoold', AO, 0.0, P=P, expr='happy', eyes='happy')
    bowl(S, (AO[0] - .1, 1.82, AO[2] + .5), 1.0, lt, steam=False)
    chopsticks(S, h, 'r', (AO[0] - .08, 1.99, AO[2] + .5))
    img = done(S, office_ground(), dof=(2.4, .05))
    return holo(img, S, (AO[0], 3.9, AO[2]), pan_big('', 'EVERY DAY', None, YEL, YEL, '', None, 100), (380, 120), k=(st - .2) / .1, col=YEL, top=10)

# ================================================================== s15 Today? One hundred twenty-four billion servings a year. And to think... -> LOOP to frame 0
KA = (-.8, 0, -.4); KB = (.9, 0, -.6)
@shot('s15')
def s15(u, lt, Tn):
    t1 = Wd('s15', 'and', 3.1) - .05
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((-.3, 3.2, 5.6), (0, 2.3, -1.2), 46), ((-.2, 3.0, 4.6), (0, 2.3, -1.2), 44), pb=1.0); S = KN19(c, lt)
        for nm, pp, yy, P in I.group_jump(['kidnow', 'kidnow2'], (0, 0, -.5), st, .25, gap=1.6):
            h = guy(S, nm, pp, yy, P=P, expr='laugh')
        I.confetti(S, (0, 0, -.5), st, .2)
        img = done(S, MS.kids_ground())
        return holo(img, S, (0, 4.4, -.5), pan_big('', '124 BILLION', None, YEL, YEL, '', None, 100), (440, 130), k=st / .12, col=YEL, top=10)
    kk = cl(st / sd)
    c = cam(kk, ((.1, 2.68, 4.2), (-.05, 2.43, -2.4), 45), ((-.05, 2.62, 3.75), (-.1, 2.45, -2.4), 44), pb=1.0)
    return hook_shot(lt - Tn, 0.0, hook=(Tn - lt < .55), c=c, tl=0.0)
