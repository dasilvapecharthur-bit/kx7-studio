# ================================================================== ep17 Disney / Oswald (v5 "PERCER"): cast, props, sets, shots
from sets_v3 import _cyl
import mine_sets as MS
from sets_v3 import pendant
PM.CAST.update({
 'walt':  dict(skin='#ecc4a4', hair='#3a2418', top='#7a5a3e', pants='#3a3028', shoes='#2a1e16', glasses=False, hairstyle='slick', beard=None, tie='#8a2a2a', tuck=True, h=.98, w=.98, jaw=1.0, seed=1701),
 'ub':    dict(skin='#f0c8a8', hair='#5a3018', top='#e8e2d4', pants='#4a4038', shoes='#2a1e16', glasses='round', hairstyle='wavy', beard=None, tie='#2a4a6a', tuck=True, h=.96, w=.96, jaw=.98, seed=1702),
 'mintz': dict(skin='#e4b494', hair='#2a2220', top='#22242c', pants='#22242c', shoes='#101014', glasses=True, hairstyle='slick', beard=None, tie='#c8963a', tuck=True, belly=1.12, h=1.0, w=1.08, jaw=1.1, seed=1703),
 'anim1': dict(skin='#dca888', hair='#2a1a14', top='#e8e2d4', pants='#4a4a52', shoes='#1a1a20', glasses=False, hairstyle='wavy', beard=None, tie='#3a5a3a', tuck=True, h=.97, w=1.0, jaw=1.0, seed=1704),
 'anim2': dict(skin='#f0c8a4', hair='#8a5a2a', top='#dcd6c8', pants='#3a3a44', shoes='#1a1a20', glasses=True, hairstyle='slick', beard=None, tie='#5a2a4a', tuck=True, h=.95, w=.98, jaw=.98, seed=1705),
 'al':    dict(skin='#ecc0a0', hair='#5a4a3a', top='#1e2a4a', pants='#1e2a4a', shoes='#101014', glasses=False, hairstyle='slick', beard=None, tie='#d8b040', tuck=True, h=1.0, w=1.02, jaw=1.06, seed=1706),
 'boss':  dict(skin='#e4b898', hair='#d8d8dc', top='#22242c', pants='#22242c', shoes='#101014', glasses=False, hairstyle='slick', beard=None, tie='#2a6ad8', tuck=True, h=1.04, w=1.02, jaw=1.06, seed=1707),
 'tvx':   dict(skin='#d8a888', hair='#3a3a40', top='#3a2e40', pants='#2e3240', shoes='#101014', glasses=True, hairstyle='slick', beard='stubble', bcol='#3a3a40', tie='#c82a2a', tuck=True, h=1.02, w=1.06, jaw=1.06, seed=1708),
 'kidA':  dict(skin='#c89070', hair='#1a1410', top='#ff7a1a', pants='#2a3a6a', shoes='#e8e8ea', glasses=False, hairstyle='curly', beard=None, detail='hoodie', h=.82, w=.86, jaw=.88, seed=806),
 'kidB':  dict(skin='#f0c8a4', hair='#5a3a1e', top='#3aa0e8', pants='#3a3a44', shoes='#d8282a', glasses=False, hairstyle='long', beard=None, detail='hoodie', h=.8, w=.84, jaw=.86, seed=807),
})
PH.update(walt=.3, ub=1.4, mintz=2.2, anim1=.8, anim2=1.7, al=.5, boss=1.9, tvx=2.6, kidA=.5, kidB=1.9)

# ---------------- textures (generic designs: a white pencil rabbit and a grey side-view mouse, NOT the real characters)
def _rabbit_draw(d, cx, cy, s, line=(40, 34, 30), fill=(250, 248, 244), w=6):
    e = lambda x0, y0, x1, y1, f=fill, o=line: d.ellipse((cx + x0 * s, cy + y0 * s, cx + x1 * s, cy + y1 * s), fill=f, outline=o, width=w)
    e(-60, -250, -20, -90); e(20, -250, 60, -90)                     # tall upright ears
    e(-48, -230, -32, -110, (255, 180, 190), None); e(32, -230, 48, -110, (255, 180, 190), None)
    e(-90, 60, 90, 260)                                              # body
    e(-80, -110, 80, 50)                                             # head
    e(-40, -50, -14, -16, (30, 30, 34), None); e(14, -50, 40, -16, (30, 30, 34), None)
    e(-10, -6, 10, 8, (255, 140, 160), None)
    d.arc((cx - 26 * s, cy - 6 * s, cx + 26 * s, cy + 26 * s), 20, 160, fill=line, width=w)
    e(-60, -2, -40, 14, (255, 190, 190), None); e(40, -2, 60, 14, (255, 190, 190), None)
def _mouse_draw(d, cx, cy, s, w=9):
    g = (150, 150, 158); o = (40, 38, 44)
    d.line([(cx - 120 * s, cy + 60 * s), (cx - 220 * s, cy + 20 * s), (cx - 260 * s, cy - 60 * s)], fill=o, width=w)   # long tail
    d.ellipse((cx - 140 * s, cy - 40 * s, cx + 60 * s, cy + 90 * s), fill=g, outline=o, width=w)                      # body
    d.polygon([(cx + 20 * s, cy - 50 * s), (cx + 190 * s, cy + 10 * s), (cx + 30 * s, cy + 50 * s)], fill=g, outline=o)  # pointy snout
    d.ellipse((cx + 180 * s, cy - 2 * s, cx + 204 * s, cy + 22 * s), fill=(255, 140, 160))
    d.ellipse((cx + 10 * s, cy - 100 * s, cx + 70 * s, cy - 30 * s), fill=(255, 190, 200), outline=o, width=w)        # small pink ear
    d.ellipse((cx + 80 * s, cy - 30 * s, cx + 100 * s, cy - 10 * s), fill=o)
    for k in (-1, 0, 1): d.line([(cx + 150 * s, cy + 10 * s), (cx + 240 * s, cy + (10 + k * 30) * s)], fill=o, width=3)
def _tex(kind):
    if kind in ('rabbit', 'mouse', 'blank'):
        W_, H_ = 600, 800; im = Image.new('RGB', (W_, H_), (246, 240, 224)); d = ImageDraw.Draw(im)
        for y in range(80, H_, 60): d.line((30, y, W_ - 30, y), fill=(226, 220, 204), width=2)
        if kind == 'rabbit': _rabbit_draw(d, 300, 430, 1.25)
        if kind == 'mouse': _mouse_draw(d, 330, 420, 1.1)
        return im
    W_, H_ = 1280, 720
    im = Image.new('RGB', (W_, H_)); d = ImageDraw.Draw(im)
    for y in range(H_):
        k = y / H_; d.line((0, y, W_, y), fill=(int(20 + 40 * k), int(60 + 70 * k), int(170 + 70 * k)))
    if kind == 'trade':
        d.text((W_ / 2, 90), 'THE TRADE', font=fnt(96, 'black'), fill=(255, 220, 80), anchor='mm')
        d.ellipse((190, 230, 350, 390), fill=(240, 200, 170)); d.rounded_rectangle((150, 400, 390, 640), 60, fill=(30, 40, 80))
        d.text((270, 680), 'SPORTSCASTER', font=fnt(44, 'black'), fill=(255, 255, 255), anchor='mm')
        for dy, a in ((-40, 1), (40, -1)):
            y = 420 + dy; d.line((500, y, 780, y), fill=(255, 255, 255), width=18)
            tip = 800 if a > 0 else 480; d.polygon([(tip, y), (tip - a * 50, y - 34), (tip - a * 50, y + 34)], fill=(255, 255, 255))
        _rabbit_draw(d, 1010, 430, 1.0)
        d.text((1010, 680), 'CARTOON RABBIT', font=fnt(44, 'black'), fill=(255, 255, 255), anchor='mm')
    elif kind == 'want':
        _rabbit_draw(d, 640, 400, 1.05)
        d.text((W_ / 2, 80), 'WANTED BACK', font=fnt(100, 'black'), fill=(255, 220, 80), anchor='mm')
    elif kind == 'sports':
        d.rectangle((0, 380, W_, H_), fill=(50, 150, 70))
        for x in range(0, W_, 160): d.line((x, 380, x, H_), fill=(230, 240, 230), width=6)
        d.text((W_ / 2, 300), 'LIVE SPORTS', font=fnt(130, 'black'), fill=(255, 255, 255), anchor='mm')
    return im
def tex(kind): return stimg('ep17_' + kind, lambda: _tex(kind))
def scr(kind): return tex(kind)

# ---------------- props
def rabbit(S, p, yaw=0.0, s=1.0, sad=False):
    """generic big white plush rabbit (upright pink-lined ears), base point p"""
    R = Ry(yaw); O = V(*p); W_ = M('#f6f4f0', .15); PK = M('#ffb4c4', .2)
    def at(x, y, z): return O + R @ (V(x, y, z) * s)
    S.rs.ell(at(0, .42, 0), V(.32, .42, .28) * s, W_, R)
    S.rs.ell(at(0, 1.02, .02), V(.27, .25, .25) * s, W_, R)
    for sx in (-1, 1):
        ER = R @ Rz(sx * (.12 + (.5 if sad else 0)))
        S.rs.ell(at(sx * (.11 + (.08 if sad else 0)), 1.48 - (.12 if sad else 0), 0), V(.075, .3, .05) * s, W_, ER)
        S.rs.ell(at(sx * (.11 + (.08 if sad else 0)), 1.48 - (.12 if sad else 0), .035), V(.04, .22, .02) * s, PK, ER)
        S.rs.ell(at(sx * .09, 1.06, .23), V(.035, .045, .02) * s, M('#16161a', .6), R)
        S.rs.ell(at(sx * .17, .62, .18), V(.08, .12, .08) * s, W_, R)      # paws
        S.rs.ell(at(sx * .16, .05, .12), V(.11, .06, .16) * s, W_, R)      # feet
    S.rs.ell(at(0, .98, .26), V(.035, .025, .02) * s, PK, R)
    S.rs.ell(at(0, .55, .27), V(.17, .24, .03) * s, M('#ffe8ee', .1), R)
def paper(S, c, kind='rabbit', R=None, s=1.0, em=.25):
    stbox(S, c, (.3 * s, .4 * s, .006), '#ffffff', tex(kind), R=R, em=em)
def held_paper(S, h, kind, s=1.0):
    a = np.asarray(hand(h, 'r', (0, 0, .06))); b = np.asarray(hand(h, 'l', (0, 0, .06)))
    m = (a + b) / 2; paper(S, (m[0], m[1] + .22 * s, m[2] + .03), kind, None, s)
def PAPERP(nm, pos, yaw=0.0, y=1.85, s=1.0):
    P = pz(handR='grab', handL='grab', head=(-.05, 0, 0))
    P = I.reach(nm, pos, yaw, P, 'r', (pos[0] + .27 * s, y, pos[2] + .42))
    return I.reach(nm, pos, yaw, P, 'l', (pos[0] - .27 * s, y, pos[2] + .42))
def HUGP(nm, pos, yaw=0.0):
    P = pz(handR='grab', handL='grab', head=(-.1, 0, 0))
    P = I.reach(nm, pos, yaw, P, 'r', (pos[0] + .3, 1.3, pos[2] + .48))
    return I.reach(nm, pos, yaw, P, 'l', (pos[0] - .3, 1.3, pos[2] + .48))
def HUGP2(nm, pos, yaw=0.0):
    P = pz(handR='grab', handL='grab', head=(-.1, 0, 0))
    P = I.reach(nm, pos, yaw, P, 'r', (pos[0] + .25, 1.5, pos[2] + .5))
    return I.reach(nm, pos, yaw, P, 'l', (pos[0] - .25, 1.5, pos[2] + .5))
def mic(S, h, side='r'):
    a = np.asarray(hand(h, side, (0, 0, .04)))
    S.rs.cap(V(*(a + V(0, -.12, 0))), V(*(a + V(0, .1, 0))), .03, M('#1a1a20', .6))
    S.rs.ell(V(*(a + V(0, .17, 0))), V(.065, .08, .065), M('#3a3a42', .8))
    sbox(S, tuple(a + V(0, .02, .035)), (.05, .04, .005), '#2a6ad8', .3)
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
def STG(c, lt, kind='ps', crowd=True, shake=0.0):
    S = V3.scene_v3(c, NIGHT, shake=shake, lt=lt); night_light(S); S.look = dict(base='night', bg=.25, expo=1.0)
    stage91(S, lt, kind, crowd); return S
def stgd(S, dof=None): return done(S, stage_ground(), dof)
def CRW(c, lt, cheer=1.0):
    S = V3.scene_v3(c, NIGHT, lt=lt); night_light(S); S.look = dict(base='night', bg=.25, expo=1.0); crowd91(S, lt, cheer); return S
def crwd(S, dof=None): return done(S, stage_ground(), dof)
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


# ---------------- new sets
def studio27(S, t=0.0, night=False):
    """Walt's small 1927 animation studio: window wall onto a sunny street, slanted drawing desks with pinned rabbit drawings, shelves, pendant lamps"""
    V4.window_wall(S, -4.4, [(-3.4, 4.4, 1.6, 1.8), (3.4, 4.4, 1.6, 1.8)], col='#6a5440', frame='#efe6d4', curtains='#8a5a3a', glare=False, motes_t=t)
    V4.side_walls(S, '#5e4a3a'); V4.ceiling(S, 8.6, '#d8ccb4')
    V4.outside_suburb(S, -6.0, t, night=night)
    def deco():
        V4.dress_shelf(S, (-6.2, 1.5, -4.0), 1.4, 31); V4.dress_shelf(S, (6.2, 1.5, -4.0), 1.4, 32)
        for j, (x, y) in enumerate(((-1.0, 5.0), (0, 5.3), (1.0, 5.0), (-.5, 6.2), (.6, 6.2))):
            stbox(S, (x, y, -4.15), (.3, .4, .01), '#ffffff', tex('rabbit' if j % 2 == 0 else 'blank'), em=.05)
    snc(S, deco)
    sbox(S, (0, 1.2, -2.3), (2.6, .06, .55), '#8a6a4a', .4)
    for sx in (-1, 1): sbox(S, (sx * 2.4, .6, -2.3), (.08, .6, .5), '#4a3628', .3)
    stbox(S, (-.9, 1.55, -2.45), (.32, .42, .01), '#ffffff', tex('blank'), R=Rx(-.55), em=.1)
    stbox(S, (.9, 1.55, -2.45), (.32, .42, .01), '#ffffff', tex('rabbit'), R=Rx(-.55), em=.1)
    V4.desk_clutter(S, (0, 1.26, -2.2), 5, .5)
    for x in (-2.4, 2.4): pendant(S, (x, 8.6, -1.6), 1.0, 1.0, '#ffe0b0', 3.8, '#2a3a2a')
    if night: _al(S, (0, 2.4, -1.6), '#ffd8a0', 1.6, 4.0)
def studio_ground(): return V4.rug_ground(('#7a6048', '#725842'), ('#8a2a2a', '#c8a040'), rx=(-2.8, 2.8), rz=(-1.4, 2.4))
def STU(c, lt, night=False):
    S = V4.scene_int(c, lt); S.look = dict(V4.LOOK_INT, expo=.85 if not night else .7); studio27(S, lt, night); return S
def stud(S, dof=None): return done(S, studio_ground(), dof)

def nyoff(S, t=0.0):
    """producer's New York office 1928: big window on a rainy skyline, dark wood desk, framed posters, two pendants"""
    V4.window_wall(S, -4.4, [(0, 4.6, 4.0, 2.4)], col='#3a3a48', frame='#1a1a20', sill=False, glare=False, motes_t=t)
    V4.side_walls(S, '#3a3a48'); V4.ceiling(S, 8.8, '#2a2a30')
    MS._skyline(S, -6.0, t)
    def deco():
        for x in (-6.2, 6.2):
            sbox(S, (x, 4.6, -4.15), (.8, 1.0, .03), '#c8a040', .4); stbox(S, (x, 4.6, -4.11), (.66, .86, .01), '#ffffff', tex('rabbit'), em=.1)
    snc(S, deco)
    sbox(S, (0, 1.15, -2.2), (2.2, .07, .8), '#3a2418', .5)
    for sx in (-1, 1): sbox(S, (sx * 1.95, .55, -2.2), (.15, .55, .65), '#24160e', .3)
    V4.desk_clutter(S, (-1.2, 1.22, -2.3), 41, .5)
    sbox(S, (1.0, 1.24, -2.1), (.35, .02, .25), '#f4f0e6', .1)
    for x in (-2.6, 2.6): pendant(S, (x, 8.8, -1.4), 1.0, 1.0, '#ffe0b0', 4.6, '#2a2a30')
def ny_ground(): return V4.rug_ground(('#3a2e28', '#342a24'), ('#5a1e22', '#c8963a'), rx=(-3.6, 3.6), rz=(-2.8, 2.4))
def NY(c, lt, shake=0.0):
    S = V4.scene_int(c, lt, shake=shake); S.look = dict(V4.LOOK_INT, expo=.8); nyoff(S, lt); return S
def nyd(S, dof=None): return done(S, ny_ground(), dof)

def train28(S, t=0.0):
    """1928 train carriage at sunset: wood panels, 3 windows with the countryside scrolling past, red velvet benches, brass lamps"""
    V4.window_wall(S, -2.6, [(-3.0, 3.9, 1.1, 1.2), (0, 3.9, 1.1, 1.2), (3.0, 3.9, 1.1, 1.2)], col='#6a3a24', frame='#c8a050', sill=True, glare=False, motes_t=t, x0=-6, x1=6, h=6.5)
    V4.side_walls(S, '#5a301e', h=6.5); V4.ceiling(S, 6.5, '#e8d8b8')
    def outside():
        sbox(S, (0, 6, -30), (60, 12, .2), '#ffb070', .05, em=.9)
        S.rs.ell(V(2.0, 4.6, -29.0), V(1.6, 1.6, .2), M('#fff0b0', .1, 2.4))
        off = (t * 9.0) % 12.0
        for k in range(-3, 6):
            x = k * 4.0 - off * .5
            S.rs.ell(V(x * 1.4, .6, -14), V(5.0, 2.6, 1.0), M('#7a8a4a', .05))
        for k in range(-4, 8):
            x = (k * 3.0 - off) % 36 - 18
            S.rs.cvx(V(x, 0, -7.0), _cyl(.12, 1.6, 6), M('#4a3020', .1)); S.rs.ell(V(x, 2.2, -7.0), V(.9, 1.1, .9), M('#4a7a3a', .05))
            sbox(S, ((x + 1.5) % 36 - 18, 1.6, -5.0), (.05, 1.6, .05), '#3a2a20', .1)
    snc(S, outside)
    for x in (-3.0, 3.0):
        sbox(S, (x, .55, -2.0), (1.0, .2, .45), '#8a1e22', .2); sbox(S, (x, 1.3, -2.35), (1.0, .75, .12), '#8a1e22', .2)
    sbox(S, (0, .9, -2.15), (.5, .04, .3), '#5a3a22', .5)
    for x in (-1.5, 1.5):
        S.rs.ell(V(x, 5.9, -2.3), V(.16, .1, .16), M('#fff0c0', .2, 2.0)); _al(S, (x, 5.6, -2.0), '#ffd8a0', 1.0, 3.0)
    add_beam(S, (0, 4.2, -3.0), (0, 0, 0.5), .6, 1.6, '#ffc890', .28)
def train_ground(): return V4.rug_ground(('#4a3020', '#442c1e'), ('#8a1e22', '#c8963a'), rx=(-4.0, 4.0), rz=(-1.6, 2.4))
def TRN(c, lt, shake=.01):
    S = V4.scene_int(c, lt, shake=shake); S.look = dict(V4.LOOK_INT, expo=.85); S.L.sun_col = r3.hexc('#ffc890') * 1.2
    train28(S, lt); return S
def trd(S, dof=None): return done(S, train_ground(), dof)

def board06(S, t=0.0, kind='want'):
    """2006 corporate boardroom: glass wall on a sunny city, big wall screen, long table, modern pendants"""
    V4.window_wall(S, -4.4, [(-4.6, 4.4, 2.2, 2.6), (4.6, 4.4, 2.2, 2.6)], col='#d8dce4', frame='#3a3e48', sill=False, glare=False, motes_t=t)
    V4.side_walls(S, '#c8ccd4'); V4.ceiling(S, 8.8, '#eceef2')
    V4.outside_campus(S, -6.0, t)
    def scr_():
        sbox(S, (0, 4.4, -4.3), (2.1, 1.25, .06), '#1a1a20', .5)
        stbox(S, (0, 4.4, -4.22), (1.95, 1.1, .01), '#ffffff', tex(kind), em=.4)
    snc(S, scr_)
    sbox(S, (0, 1.15, -1.9), (3.2, .06, .8), '#f4f4f6', .6)
    for sx in (-1, 1): sbox(S, (sx * 2.6, .55, -1.9), (.08, .55, .6), '#8a8e98', .6)
    for j, x in enumerate((-2.0, -.6, .9, 2.2)): V4.desk_clutter(S, (x, 1.21, -2.2), 60 + j, .35)
    for x in (-2.0, 2.0): pendant(S, (x, 8.8, -1.6), 1.0, 1.0, '#fff4e0', 4.6, '#d0d0d4')
def board_ground06(): return V4.rug_ground(('#b8b4ac', '#b0aca4'), ('#2a4a8a', '#c8a040'), rx=(-3.6, 3.6), rz=(-2.8, 2.4), tile=True)
def BR6(c, lt, kind='want'):
    S = V4.scene_int(c, lt); S.look = dict(V4.LOOK_INT, expo=.9); board06(S, lt, kind); return S
def br6d(S, dof=None): return done(S, board_ground06(), dof)

AL0 = (-.25, 0, -.5)       # Al on the stage (hook)
BS0 = (.95, 0, -1.6)       # Disney boss behind, hugging the rabbit
def boss_rabbit(S, pos=BS0, yaw=-.35, expr='laugh', tight=False):
    P = HUGP2('boss', pos, yaw) if tight else HUGP('boss', pos, yaw)
    guy(S, 'boss', pos, yaw, P=P, expr=expr)
    R = Ry(yaw); b = np.asarray(pos, np.float32) + R @ V(0, 0, .5)
    rabbit(S, (b[0], .95, b[2]), yaw, .85) if tight else rabbit(S, (b[0], .72, b[2]), yaw, 1.0)
def hook_shot(lt, k, hook=True, c=None, tl=None):
    """FRAME 0 / LOOP: bright stage, giant screen 'THE TRADE: sportscaster <-> cartoon rabbit'; Al big in frame, shocked,
    microphone in hand, pointing at himself; the Disney boss behind him hugs a giant white rabbit and laughs; camera flashes"""
    c = c or cam(k, ((.55, 3.0, 2.95), (.25, 2.65, -.9), 47), ((.45, 2.95, 2.55), (.25, 2.7, -.9), 45), pb=1.0)
    S = STG(c, lt, 'trade', False)
    P = pz(armR=(.9, .2, 1.3), handR='grab', armL=(1.0, .5, 1.9), handL='point', head=(-.12, -.25, .05), shrug=.9, lean=(-.06, 0.))
    h = guy(S, 'al', AL0, .35, P=P, expr='shock', mouth=.7, eyes='wide')
    mic(S, h, 'r')
    boss_rabbit(S)
    flashes(S, lt, 10, -2.2, 7.0, 11)
    img = stgd(S, dof=(2.5, .05))
    if hook: img = hooktext(img, [('A MAN', WHT), ('FOR A RABBIT?!', YEL)], lt if tl is None else tl, y=.11, settle=False)
    return img

# ================================================================== s01 Disney once traded a real man... for a cartoon rabbit.
@shot('s01')
def s01(u, lt, Tn):
    t1 = Wd('s01', 'for', 1.9) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0: return hook_shot(lt, k)
    c = ccu((BS0[0], 0, BS0[2]), k, .3, y=2.6, ty=-.2, d0=3.3, d1=2.9); S = STG(c, lt, 'trade', False)
    boss_rabbit(S, expr='happy', tight=True)
    img = stgd(S, dof=(3.0, .05))
    return holo(img, S, (BS0[0], 4.3, BS0[2]), pan_big('', 'RABBIT', None, YEL, YEL, '', None, 96), (420, 120), k=st / .12, col=YEL, top=10)

# ================================================================== s02 It starts in 1927. Young Walt Disney creates a lucky rabbit.
WL = (0, 0, -1.0)
@shot('s02')
def s02(u, lt, Tn):
    t1 = Wd('s02', 'young', 1.5) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((-.6, 3.6, 6.4), (0, 2.4, -1.8), 46), ((-.2, 3.3, 5.4), (0, 2.4, -1.8), 44), pb=1.0); S = STU(c, lt)
        P = pz(handR='grab', handL='flat', torso=(.3, 0), head=(.35, 0, 0))
        P = I.reach('walt', (-.9, 0, -1.4), PI, P, 'r', (-.75, 1.55 + .03 * math.sin(lt * 9), -2.3))
        P = I.reach('walt', (-.9, 0, -1.4), PI, P, 'l', (-1.1, 1.32, -2.0))
        h = guy(S, 'walt', (-.9, 0, -1.4), PI, P=P, expr='determined', look=(0, -.5))
        S.rs.cap(V(*hand(h, 'r', (0, 0, -.02))), V(*hand(h, 'r', (0, .02, .22))), .02, M('#e8c040', .5))
        img = stud(S)
        return datehit(img, '1927', st - .02, .3, YEL, 1.3)
    c = ccu(WL, k, -.3, y=2.75, ty=.1); S = STU(c, lt)
    h = guy(S, 'walt', WL, 0.0, P=ST(PAPERP('walt', WL, 0.0, 1.72), st), expr='happy', talk=True)
    held_paper(S, h, 'rabbit')
    img = stud(S, dof=(2.6, .05))
    return holo(img, S, (WL[0], 4.1, WL[2]), pan_big('', 'WALT DISNEY', None, YEL, WHT, '', None, 80), (440, 120), k=st / .12, col=YEL, top=10)

# ================================================================== s03 Kids love him. Theaters love him. Walt finally has a hit.
@shot('s03')
def s03(u, lt, Tn):
    t1 = Wd('s03', 'walt', 2.2) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((0, 3.0, 5.2), (0, 2.2, -2.5), 46), ((0, 2.9, 4.4), (0, 2.2, -2.5), 44), pb=1.0); S = CRW(c, lt, 1.0)
        for nm, pp, yy, P in I.group_jump(['kidA', 'kidB'], (0, 0, .4), st, .15, gap=1.5, h=.6):
            guy(S, nm, pp, yy, P=P, expr='laugh')
        I.confetti(S, (0, 0, -.4), st, .1)
        img = crwd(S)
        return holo(img, S, (0, 5.0, -2.0), pan_big('', 'SOLD OUT', None, YEL, YEL, '', None, 96), (440, 120), k=st / .12, col=YEL, top=10)
    c = two(k, 7.0, 0, 2.9, 42, -.6, 0); S = STU(c, lt)
    for nm, pp, yy, P in I.high_five('walt', 'ub', (0, 0, -.8), st, .35):
        guy(S, nm, pp, yy, P=P, expr='laugh')
    img = stud(S)
    img = I.high_five_flash(img, st, .35)
    return holo(img, S, (0, 4.4, -.8), pan_big('', 'A HIT!', None, GRN, GRN, '', None, 96), (380, 120), k=(st - .4) / .12, col=GRN, top=10)

# ================================================================== s04 So he goes to New York to ask his producer for more money.
MZ = (.9, 0, -1.0)
@shot('s04')
def s04(u, lt, Tn):
    t1 = Wd('s04', 'to', 1.2, 1) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((-.8, 3.4, 6.4), (0, 2.6, -2.0), 46), ((-.5, 3.2, 5.6), (0, 2.6, -2.0), 44), pb=1.0); S = NY(c, lt)
        guy(S, 'mintz', MZ, -.4, P=pz(armL=(.4, .3, .6), armR=(.4, .3, .6), head=(0, .1, 0)), expr='smug')
        a = I.walk(st, 0, 1.2, (-3.2, 0, .2), (-.9, 0, -.8), .5)
        guy(S, 'walt', a[0], a[1], P=a[2], expr='happy')
        img = nyd(S)
        return datehit(img, 'NEW YORK', st - .02, .3, YEL, 1.3)
    c = ccu((-.9, 0, -.8), k, .3, y=2.75, ty=.1); S = NY(c, lt)
    guy(S, 'walt', (-.9, 0, -.8), .5, P=ST(pz(armR=(1.0, .3, 1.3), handR='open', armL=(1.0, .3, 1.3), handL='open', head=(-.1, -.2, 0)), st), expr='excited', talk=True)
    img = nyd(S, dof=(2.7, .05))
    return holo(img, S, (-.9, 4.1, -.8), pan_big('', 'MORE $$$', None, GRN, GRN, '', None, 96), (400, 120), k=(st - .5) / .12, col=GRN, top=10)

# ================================================================== s05 The producer says no. Actually... you'll take less.
@shot('s05')
def s05(u, lt, Tn):
    t1 = Wd('s05', 'actually', 1.3) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = ccu(MZ, k, -.3, y=2.8, ty=.1); S = NY(c, lt)
        guy(S, 'mintz', MZ, -.3, P=ST(pz(armR=(1.3, .1, .4), handR='open', armL=(.4, .3, .6), head=(-.1, .2, 0)), st), expr='smug', talk=True)
        img = nyd(S, dof=(2.7, .05))
        return holo(img, S, (MZ[0], 4.1, MZ[2]), pan_big('', 'NO.', None, RED, RED, '', None, 110), (300, 130), k=st / .1, col=RED, top=10)
    c = two(k, 6.6, 0, 2.9, 42, -.9, 0); S = NY(c, lt)
    guy(S, 'mintz', MZ, -.5, P=ST(pz(armR=(1.6, -.1, .2), handR='point', armL=(.4, .3, .6), head=(-.1, .2, 0)), st), expr='smug', talk=True)
    guy(S, 'walt', (-.9, 0, -.8), .5, P=ST(SHOCK, st), expr='shock', eyes='wide')
    img = nyd(S)
    return holo(img, S, (0, 4.3, -.9), pan_big('', 'LESS $', None, RED, RED, '', None, 100), (360, 120), k=st / .1, col=RED, top=10)

# ================================================================== s06 Then the bomb: most of your animators already work for me.
@shot('s06')
def s06(u, lt, Tn):
    t1 = Wd('s06', 'most', 1.0) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = ccu((-.9, 0, -.8), k, .3, y=2.75, ty=.1); S = NY(c, lt, shake=.02 * max(0, 1 - st * 3))
        guy(S, 'walt', (-.9, 0, -.8), .4, P=ST(pz(armL=(.3, .3, .5), armR=(.3, .3, .5), head=(.05, 0, 0)), st), expr='nervous')
        return nyd(S, dof=(2.7, .05))
    c = cam(k, ((.2, 3.0, 5.0), (.5, 2.4, -1.4), 44), ((.3, 2.9, 4.4), (.5, 2.45, -1.4), 42), pb=1.0); S = NY(c, lt)
    for nm, pp, yy, P in I.shoulders(['anim1', 'mintz', 'anim2'], (.9, 0, -.85), st, -.2):
        guy(S, nm, pp, yy, P=P, expr='smug' if nm == 'mintz' else 'nervous')
    img = nyd(S)
    return holo(img, S, (.9, 4.4, -.85), pan_big('', 'HIS TEAM', None, RED, WHT, '', None, 90), (420, 120), k=(st - .3) / .12, col=RED, top=10)

# ================================================================== s07 And the rabbit? It's not even yours. It belongs to Universal.
@shot('s07')
def s07(u, lt, Tn):
    t1 = Wd('s07', 'belongs', 2.0) - .3
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = ccu(MZ, k, -.3, y=2.7, ty=-.05, d0=3.2, d1=2.8); S = NY(c, lt)
        h = guy(S, 'mintz', MZ, -.3, P=ST(PAPERP('mintz', MZ, -.3, 1.72), st), expr='smug')
        held_paper(S, h, 'rabbit')
        return nyd(S, dof=(2.9, .05))
    c = ccu((-.9, 0, -.8), k, .3, y=2.75, ty=.1); S = NY(c, lt)
    guy(S, 'walt', (-.9, 0, -.8), .4, P=ST(SHOCK, st), expr='shock', eyes='wide', mouth=.6)
    img = nyd(S, dof=(2.7, .05))
    return holo(img, S, (-.9, 4.1, -.8), pan_big('', 'NOT YOURS', None, RED, RED, '', None, 90), (420, 120), k=(st - .6) / .12, col=RED, top=10)

# ================================================================== s08 Walt loses his star and his team in one meeting. Ouch.
@shot('s08')
def s08(u, lt, Tn):
    t1 = Wd('s08', 'ouch', 2.6) - .05
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = two(k, 7.0, 0, 2.8, 44, -.6, 0); S = NY(c, lt)
        a = I.walk(st, .2, 2.2, (.9, 0, -.95), (3.6, 0, .4))
        h = guy(S, 'mintz', a[0], a[1], P=a[2], expr='smug')
        guy(S, 'anim1', (2.65, 0, -1.35), -.6, P=pz(armL=(.3, .3, .5), armR=(.3, .3, .5)), expr='nervous')
        P0 = I.kneel_sad(lt); P0['head'] = (-.1, 0, .05); guy(S, 'walt', (-.6, 0, -.6), .2, P=P0, expr='sad')
        return nyd(S)
    c = ccu((-.6, 0, -.6), k, .3, y=1.9, ty=.05, d0=2.9, d1=2.6); S = NY(c, lt)
    P = I.kneel_sad(lt); P['head'] = (-.15, 0, 0)
    guy(S, 'walt', (-.6, 0, -.6), .2, P=P, expr='sad')
    img = nyd(S, dof=(2.6, .05))
    return bubble(img, S, (-.6, 2.6, -.6), 'OUCH.', k=st / .08, col=RED, sz=46)

# ================================================================== s09 On the train home, he swears: my next character will be mine.
TW = (0, 0, -1.2)
@shot('s09')
def s09(u, lt, Tn):
    t1 = Wd('s09', 'my', 1.8) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((-1.6, 3.0, 4.4), (0, 2.4, -2.4), 44), ((-1.0, 2.9, 3.8), (0, 2.4, -2.4), 42), pb=1.0); S = TRN(c, lt)
        guy(S, 'walt', (-.6, 0, -1.5), .5, P=pz(armL=(.3, .3, .5), armR=(.3, .3, .5), head=(.1, -.5, 0), torso=(.05, 0)), expr='sad', look=(-.6, .1))
        img = trd(S)
        return holo(img, S, (0, 4.6, -1.6), pan_big('', 'TRAIN HOME', None, CYAN, WHT, '', None, 84), (440, 120), k=st / .12, top=10)
    c = ccu(TW, k, -.3, y=2.75, ty=.1); S = TRN(c, lt)
    guy(S, 'walt', TW, 0.0, P=ST(pz(armR=(2.3, .3, 1.3), handR='fist', armL=(.3, .3, .6), handL='fist', head=(-.1, 0, 0), torso=(.05, 0)), st), expr='determined', talk=True)
    img = trd(S, dof=(2.7, .05))
    return holo(img, S, (TW[0], 4.1, TW[2]), pan_big('', 'MINE.', None, YEL, YEL, '', None, 110), (320, 130), k=(st - 1.0) / .1, col=YEL, top=10)

# ================================================================== s10 With his friend Ub Iwerks, he secretly creates... a mouse.
@shot('s10')
def s10(u, lt, Tn):
    t1 = Wd('s10', 'he', 1.4) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = two(k, 6.6, 0, 2.9, 42, -.7, 0); S = STU(c, lt, True)
        for nm, pp, yy, P in I.handshake('walt', 'ub', (0, 0, -.7), st):
            guy(S, nm, pp, yy, P=P, expr='happy')
        img = stud(S)
        return holo(img, S, (.6, 4.3, -.7), pan_big('', 'UB IWERKS', None, CYAN, WHT, '', None, 84), (420, 120), k=st / .12, top=10)
    c = cam(k, ((.3, 3.2, 1.6), (0, 2.0, -2.6), 42), ((.2, 3.0, 1.1), (0, 2.0, -2.6), 40), pb=1.0); S = STU(c, lt, True)
    U = (.55, 0, -3.25); W = (-.55, 0, -3.25)
    PW = I.reach('walt', W, .3, pz(handR='point', armL=(.3, .3, .5), head=(.35, -.2, 0), torso=(.15, 0)), 'r', (-.12, 1.62, -2.0)); guy(S, 'walt', W, .3, P=ST(PW, st), expr='excited', look=(.3, -.5))
    P = pz(handR='grab', handL='flat', torso=(.3, 0), head=(.35, 0, 0))
    P = I.reach('ub', U, -.3, P, 'r', (.06, 1.50 + .02 * math.sin(lt * 11), -1.98))
    h = guy(S, 'ub', U, -.3, P=P, expr='determined', look=(-.3, -.6))
    a = np.asarray(hand(h, 'r', (0, 0, 0))); S.rs.cap(V(*a), V(*(a + V(-.02, -.18, .03))), .02, M('#e8c040', .5))
    paper(S, (0, 1.31, -2.0), 'mouse', Rx(-1.35), 1.0, em=.35)
    return stud(S, dof=(2.6, .05))

# ================================================================== s11 Yes. That mouse. Mickey.   (waouh: the camera dives onto the drawing)
@shot('s11')
def s11(u, lt, Tn):
    i, st, sd = sub(lt, [0]); k = ease(st / sd)
    c = cam(k, ((0, 3.6, 1.8), (0, 1.8, -2.4), 42), ((0, 2.75, -.95), (0, 1.3, -2.05), 44), pb=1.0); S = STU(c, lt, True)
    paper(S, (0, 1.31, -2.0), 'mouse', Rx(-1.35), 1.0, em=.45)
    guy(S, 'walt', (-.75, 0, -3.3), .2, P=CHEER, expr='laugh')
    guy(S, 'ub', (.75, 0, -3.3), -.2, P=CHEER, expr='laugh')
    I.confetti(S, (0, 0, -2.6), st, .9)
    img = stud(S, dof=(2.2, .04))
    return holo(img, S, (0, 3.6, -2.4), pan_big('', 'MICKEY', None, YEL, YEL, '', None, 110), (420, 130), k=(st - .9) / .1, col=YEL, top=10)

# ================================================================== s12 Mickey becomes a giant. The rabbit gets forgotten.
@shot('s12')
def s12(u, lt, Tn):
    t1 = Wd('s12', 'the', 1.4) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((0, 3.0, 5.2), (0, 2.2, -2.5), 46), ((0, 2.9, 4.2), (0, 2.3, -2.5), 44), pb=1.0); S = CRW(c, lt, 1.4)
        for nm, pp, yy, P in I.group_jump(['walt', 'ub'], (0, 0, .4), st, .1, gap=1.7, h=.6):
            guy(S, nm, pp, yy, P=P, expr='laugh')
        I.confetti(S, (0, 0, -.6), st, .1)
        img = crwd(S)
        return holo(img, S, (0, 5.0, -2.0), pan_big('', 'GIANT', None, GRN, GRN, '', None, 110), (400, 130), k=st / .12, col=GRN, top=10)
    c = cam(k, ((.9, 1.9, 2.0), (0, 1.0, -1.6), 40), ((.6, 1.75, 1.5), (0, 1.0, -1.6), 38), pb=1.0)
    S = V4.scene_int(c, lt); S.look = dict(V4.LOOK_INT, expo=.85); nyoff(S, lt)
    rabbit(S, (0, 0, -1.6), .1, 1.0, sad=True); _al(S, (.3, 2.0, .2), '#fff4e8', 1.2, 3.5)
    add_beam(S, (0, 6.0, -1.0), (0, 0, -1.6), .1, .8, '#fff0d0', .35)
    img = nyd(S, dof=(2.4, .05))
    return holo(img, S, (0, 3.0, -1.6), pan_big('', 'FORGOTTEN', None, CYAN, WHT, '', None, 84), (420, 120), k=(st - .6) / .12, top=10)

# ================================================================== s13 Seventy-eight years later, Disney's boss wants the rabbit back.
BB = (-.6, 0, -.9)
@shot('s13')
def s13(u, lt, Tn):
    t1 = Wd('s13', "disney's", 1.5) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = cam(k, ((.5, 3.4, 6.2), (0, 3.0, -2.6), 46), ((.3, 3.3, 5.4), (0, 3.1, -2.6), 44), pb=1.0); S = BR6(c, lt)
        guy(S, 'boss', BB, .3, P=pz(armR=(1.6, .1, .2), handR='point', armL=(.4, .3, .6), twist=-.3, head=(-.2, .5, 0)), expr='determined')
        img = br6d(S)
        return datehit(img, '2006', st - .02, .3, YEL, 1.3)
    c = ccu(BB, k, .3, y=2.75, ty=.1); S = BR6(c, lt)
    guy(S, 'boss', BB, .2, P=ST(pz(armR=(1.1, .2, 1.4), handR='fist', armL=(1.1, .2, 1.4), handL='fist', head=(-.1, 0, 0), shrug=.3), st), expr='determined', talk=True)
    img = br6d(S, dof=(2.7, .05))
    return holo(img, S, (BB[0], 4.1, BB[2]), pan_big('', 'WANT IT BACK', None, YEL, WHT, '', None, 80), (460, 120), k=(st - .6) / .12, col=YEL, top=10)

# ================================================================== s14 But the other side wants something too: Al Michaels, a famous sports commentator working for Disney.
TX = (.8, 0, -.9)
@shot('s14')
def s14(u, lt, Tn):
    t1 = Wd('s14', 'al', 2.0) - .1; t2 = Wd('s14', 'working', 3.6) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = two(k, 6.6, 0, 2.9, 42, -.9, 0); S = BR6(c, lt)
        guy(S, 'boss', (-1.2, 0, -.9), .4, P=ST(pz(armL=(.3, .3, .5), armR=(.3, .3, .5), head=(0, .2, 0)), st), expr='nervous')
        guy(S, 'tvx', (1.2, 0, -.9), -.4, P=ST(pz(armR=(1.2, .2, .9), handR='open', armL=(.4, .3, .6), head=(-.1, -.2, 0)), st), expr='smug', talk=True)
        return br6d(S)
    if i == 1:
        c = ccu(AL0, k, .3, y=2.8, ty=.1); S = STG(c, lt, 'sports', False)
        h = guy(S, 'al', AL0, .1, P=ST(pz(armR=(1.15, .15, 1.6), handR='grab', armL=(1.1, .4, .9), handL='open', head=(-.1, 0, 0)), st), expr='excited', talk=True)
        mic(S, h, 'r')
        img = stgd(S, dof=(2.7, .05))
        return holo(img, S, (AL0[0], 4.1, AL0[2]), pan_big('', 'AL MICHAELS', None, YEL, WHT, '', None, 80), (440, 120), k=st / .12, col=YEL, top=10)
    c = cam(k, ((-.8, 3.2, 5.4), (-.2, 2.6, -1.8), 44), ((-.5, 3.1, 4.6), (-.2, 2.6, -1.8), 42), pb=1.0); S = STG(c, lt, 'sports', True)
    h = guy(S, 'al', AL0, .1, P=ST(pz(armR=(1.15, .15, 1.6), handR='grab', armL=(2.4, .4, .3), handL='fist', head=(-.2, 0, 0)), st), expr='laugh', talk=True)
    mic(S, h, 'r')
    flashes(S, lt, 8, -3.3, 5.0, 12)
    img = stgd(S)
    return holo(img, S, (AL0[0] + 1.4, 4.3, AL0[2]), pan_big('', 'SPORTS STAR', None, CYAN, WHT, '', None, 80), (440, 120), k=st / .12, top=10)

# ================================================================== s15 So they shake hands. Al goes to NBC. The rabbit comes home.
@shot('s15')
def s15(u, lt, Tn):
    t1 = Wd('s15', 'al', 1.2) - .1; t2 = Wd('s15', 'the', 2.4) - .1
    i, st, sd = sub(lt, [0, t1, t2]); k = st / sd
    if i == 0:
        c = two(k, 6.4, 0, 2.9, 42, -.7, 0); S = STG(c, lt, 'trade', False)
        for nm, pp, yy, P in I.handshake('boss', 'tvx', (0, 0, -.7), st):
            guy(S, nm, pp, yy, P=P, expr='happy')
        flashes(S, lt, 10, -3.3, 5.0, 13)
        img = stgd(S)
        return holo(img, S, (0, 4.4, -.7), pan_big('', 'DEAL!', None, YEL, YEL, '', None, 110), (340, 130), k=st / .1, col=YEL, top=10)
    if i == 1:
        c = two(k, 7.0, 0, 2.9, 44, -.5, .6); S = STG(c, lt, 'trade', False)
        a = I.walk(st, 0, sd, (-.8, 0, -.45), (1.0, 0, -.35), 0.0)
        h = guy(S, 'al', a[0], a[1], P=a[2], expr='happy')
        guy(S, 'tvx', (1.9, 0, -.55), -.7, P=pz(armR=(1.3, .4, .8), handR='open', armL=(.4, .3, .6)), expr='happy')
        img = stgd(S)
        return holo(img, S, (2.4, 4.4, -.5), pan_big('', 'TO NBC', None, CYAN, WHT, '', None, 96), (380, 120), k=st / .12, top=10)
    c = ccu((BS0[0], 0, BS0[2]), k, .3, y=2.6, ty=-.2, d0=3.3, d1=2.9); S = STG(c, lt, 'trade', False)
    boss_rabbit(S, tight=True)
    I.confetti(S, (BS0[0], 0, BS0[2] - .6), st, .05)
    img = stgd(S, dof=(3.0, .05))
    return holo(img, S, (BS0[0], 4.3, BS0[2]), pan_big('', 'HOME', None, GRN, GRN, '', None, 110), (320, 130), k=st / .1, col=GRN, top=10)

# ================================================================== s16 Al's reaction? "I'm going to be a trivia answer someday."
@shot('s16')
def s16(u, lt, Tn):
    t1 = Wd('s16', "i'm", .9) - .1
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = ccu(AL0, k, -.3, y=2.8, ty=.1); S = STG(c, lt, 'trade', False)
        h = guy(S, 'al', AL0, .1, P=ST(pz(armR=(1.15, .15, 1.6), handR='grab', armL=(.4, .3, .6), head=(-.1, .3, 0)), st), expr='smug')
        mic(S, h, 'r')
        return stgd(S, dof=(2.7, .05))
    c = ccu(AL0, k, .3, y=2.8, ty=.1, d0=2.7, d1=2.4); S = STG(c, lt, 'trade', False)
    h = guy(S, 'al', AL0, .1, P=ST(pz(armR=(1.15, .15, 1.6), handR='grab', armL=(1.0, .7, 1.5), handL='open', head=(-.15, -.1, .1), shrug=.5), st), expr='laugh', talk=True)
    mic(S, h, 'r')
    img = stgd(S, dof=(2.5, .05))
    return holo(img, S, (AL0[0], 4.0, AL0[2]), pan_big('', 'TRIVIA ANSWER', None, YEL, WHT, '', None, 76), (480, 120), k=st / .12, col=YEL, top=10)

# ================================================================== s17 And he was right. That's the story of how... -> LOOP to frame 0
@shot('s17')
def s17(u, lt, Tn):
    t1 = Wd('s17', "that's", 1.2) - .05
    i, st, sd = sub(lt, [0, t1]); k = st / sd
    if i == 0:
        c = two(k, 7.0, 0, 2.8, 44, -.4, 0); S = STG(c, lt, 'trade', False)
        for nm, pp, yy, P in I.group_jump(['kidA', 'kidB'], (0, 0, -.6), st, .1, gap=1.6):
            guy(S, nm, pp, yy, P=P, expr='laugh')
        img = stgd(S)
        return holo(img, S, (0, 4.2, -.6), pan_big('', 'TRUE STORY', None, GRN, GRN, '', None, 96), (440, 120), k=st / .12, col=GRN, top=10)
    kk = cl(st / sd)
    c = cam(kk, ((.75, 3.05, 3.3), (.25, 2.6, -.9), 48), ((.6, 3.0, 3.05), (.25, 2.65, -.9), 47), pb=1.0)
    return hook_shot(lt - Tn, 0.0, hook=(Tn - lt < .55), c=c, tl=0.0)
