"""mine_sets.py — ep14 Minecraft (v5). Conventions as sets_v4 (y up, floor 0, people ~3.2 tall facing +z, camera on +z).
  room09(S,t,scr)    2009 Stockholm flat at night: window wall onto snowy old-town facades, desk along the back (top y 1.25,
                     z -2.3, x -2.6..2.6), BIG monitor at MON (yaw MONYAW, faces +z/+x diagonal), 2nd monitor, keyboard KB.
                     scr: 'code' | 'blocks' | 'shop' | ('sales', n) | 'hate' | ('tweet', k 0..1)
  blockworld(S,t)    outdoor world made of cubes (cube hills, cube trees, water, cube clouds). Use scene_out. ground = block_ground()
  office11(S,t)      Mojang office (2011): day window onto Stockholm, desks + LCDs, wall screen of blocks, grass-cube poufs.
  board14(S,t,scr)   big-tech boardroom: glass wall onto a rainy skyline, long table (top 1.25, z -1.9), wall screen scr: 'tweet'|'deal'|'off'
  mansion(S,t)       Beverly Hills mansion living room: glass wall onto pool + palms + hills (sunset), CANDY WALL left (jars), 3 candy
                     dispensers on the counter (top 1.25, z -2.4, x -5.2..-2.4).
  kids_now(S,t)      today: kids' living room, big TV (TVC) showing the block game, couch, game controllers.
Generic voxel art only: NO Minecraft characters, mobs, logo or UI.
"""
import sys, math, random
sys.path.insert(0, '/home/claude/c2e14')
from c2lib import *
import c2lib as CL
import r3, cvx
import sets_c2 as SX
import sets_v3 as V3
import sets_v4 as V4
from sets_c2 import box, tbox, timg, nc, mat, _hash, _sign_img, fnt, F_BLACK
from sets_v3 import _cyl, pendant
import numpy as np
from PIL import Image, ImageDraw

PI = math.pi
GRASS = '#5aa83a'; DIRT = '#8a5a34'; STONE = '#8a8a90'; LEAF = '#3a8a2e'; WOOD = '#7a5432'; WATER = '#3a7ae0'; SAND = '#e8d48a'

# ====================================================================== textures
def _blocks_img(w=960, h=540, seed=3, night=False):
    """generic isometric voxel landscape (no characters/UI)"""
    rng = random.Random(seed)
    im = Image.new('RGB', (w, h), (120, 180, 255) if not night else (20, 30, 70)); d = ImageDraw.Draw(im)
    for y in range(h // 2):
        c = (int(120 + 90 * y / (h / 2)), int(180 + 50 * y / (h / 2)), 255) if not night else (20, 30, int(70 + 40 * y / (h / 2)))
        d.line((0, y, w, y), fill=c)
    d.rectangle((w * .78, h * .08, w * .78 + 46, h * .08 + 46), fill=(255, 250, 200) if not night else (230, 230, 240))
    for k in range(5):
        cx = rng.uniform(0, w); cy = rng.uniform(20, h * .3)
        for j in range(4): d.rectangle((cx + j * 26, cy + (j % 2) * 10, cx + j * 26 + 40, cy + (j % 2) * 10 + 22), fill=(250, 250, 255))
    s = 34; ox = w / 2; oy = h * .38
    hts = {}
    for i in range(-9, 10):
        for j in range(-9, 10):
            hh = int(2 + 1.6 * math.sin(i * .5 + seed) + 1.3 * math.cos(j * .45 + seed * .3))
            hts[(i, j)] = max(0, hh)
    def cube(i, j, k, top, side1, side2):
        x = ox + (i - j) * s * .87; y = oy + (i + j) * s * .5 - k * s
        t = [(x, y - s * .5), (x + s * .87, y), (x, y + s * .5), (x - s * .87, y)]
        d.polygon(t, fill=top)
        d.polygon([(x - s * .87, y), (x, y + s * .5), (x, y + s * 1.5), (x - s * .87, y + s)], fill=side1)
        d.polygon([(x + s * .87, y), (x, y + s * .5), (x, y + s * 1.5), (x + s * .87, y + s)], fill=side2)
        d.line(t + [t[0]], fill=(0, 0, 0), width=1)
    for su in range(-18, 19):
        for i in range(-9, 10):
            j = su - i
            if not -9 <= j <= 9: continue
            hh = hts[(i, j)]
            for k in range(hh + 1):
                if hh <= 1 and k == hh: cube(i, j, k, (70, 130, 230), (50, 100, 200), (40, 90, 190))
                elif k == hh: cube(i, j, k, (100, 180, 70), (140, 95, 55), (120, 80, 45))
                else: cube(i, j, k, (150, 105, 60), (130, 90, 50), (110, 75, 42))
            if (i * 7 + j * 3) % 11 == 0 and hh > 2:
                for k in range(hh + 1, hh + 4): cube(i, j, k, (130, 95, 55), (120, 85, 50), (100, 70, 40))
                for k in range(hh + 4, hh + 6): cube(i, j, k, (60, 150, 50), (45, 120, 40), (40, 105, 35))
    return im
def _code_img():
    im = Image.new('RGB', (960, 540), (14, 18, 30)); d = ImageDraw.Draw(im); rng = random.Random(4)
    f = fnt(F_BLACK, 22)
    words = ['public', 'void', 'render()', 'world.set(x,y,z)', 'block', 'for', 'int', 'chunk', 'if', 'tick()', 'return']
    for k in range(22):
        x = 30 + 40 * (k % 4 == 1) + 80 * (k % 7 == 3)
        line = ' '.join(rng.choice(words) for _ in range(rng.randint(2, 5)))
        d.text((x, 16 + k * 23.5), line, font=f, fill=(90, 230, 140) if k % 3 else (130, 180, 255))
    return im
def _shop_img():
    im = Image.new('RGB', (960, 540), (240, 240, 236)); d = ImageDraw.Draw(im)
    im.paste(_blocks_img(560, 320, 5), (30, 110))
    d.rectangle((0, 0, 960, 80), fill=(60, 60, 70)); d.text((480, 40), 'BLOCK GAME  ·  ALPHA', font=fnt(F_BLACK, 44), fill=(255, 255, 255), anchor='mm')
    d.text((780, 200), '€9.95', font=fnt(F_BLACK, 96), fill=(20, 120, 40), anchor='mm')
    d.rounded_rectangle((640, 300, 920, 400), 18, fill=(40, 170, 60)); d.text((780, 350), 'BUY', font=fnt(F_BLACK, 70), fill=(255, 255, 255), anchor='mm')
    d.text((780, 460), 'NOT FINISHED YET', font=fnt(F_BLACK, 30), fill=(200, 40, 40), anchor='mm')
    return im
def _sales_img(n):
    im = Image.new('RGB', (960, 540), (12, 30, 20)); d = ImageDraw.Draw(im)
    d.text((480, 120), 'COPIES SOLD', font=fnt(F_BLACK, 70), fill=(150, 255, 170), anchor='mm')
    d.text((480, 300), f'{n:,}', font=fnt(F_BLACK, 150 if n < 10 ** 6 else 120), fill=(255, 255, 255), anchor='mm')
    for k in range(9):
        hh = 30 + k * k * 4.5
        d.rectangle((150 + k * 75, 520 - hh * .5, 200 + k * 75, 520), fill=(60, 220, 100))
    return im
def _hate_img():
    im = Image.new('RGB', (960, 540), (40, 10, 14)); d = ImageDraw.Draw(im); rng = random.Random(9)
    msgs = ['FIX IT!!!', 'WORST UPDATE', 'WE WANT MORE', 'ANSWER US', 'WHY???', 'BRING IT BACK', 'SO ANGRY', 'NOT FAIR!!']
    for k in range(9):
        x0 = 30 + (k % 2) * 460; y0 = 20 + (k // 2) * 104
        d.rounded_rectangle((x0, y0, x0 + 430, y0 + 90), 12, fill=(70, 20, 26))
        d.ellipse((x0 + 14, y0 + 18, x0 + 68, y0 + 72), fill=(200, 60, 60))
        d.text((x0 + 90, y0 + 45), msgs[k % len(msgs)], font=fnt(F_BLACK, 40), fill=(255, 120, 120), anchor='lm')
    return im
TWEET = 'Anyone want to buy my share of Mojang so I can move on with my life?'
def _tweet_img(k=1.0):
    im = Image.new('RGB', (960, 540), (18, 22, 34)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((50, 60, 910, 480), 28, fill=(250, 250, 252))
    d.ellipse((90, 100, 190, 200), fill=(150, 110, 80)); d.polygon([(80, 128), (200, 128), (176, 104), (104, 104)], fill=(40, 34, 30))
    d.text((215, 128), 'Notch', font=fnt(F_BLACK, 50), fill=(20, 20, 30), anchor='lm')
    d.text((215, 178), '@notch  ·  2014', font=fnt(F_BLACK, 30), fill=(120, 120, 135), anchor='lm')
    txt = TWEET[:int(len(TWEET) * cl(k)) ]
    f = fnt(F_BLACK, 50); words = txt.split(' '); lines = ['']
    for w_ in words:
        tst = (lines[-1] + ' ' + w_).strip()
        if f.getlength(tst) > 780: lines.append(w_)
        else: lines[-1] = tst
    for j, ln in enumerate(lines): d.text((90, 250 + j * 62), ln, font=f, fill=(20, 20, 30))
    if k < 1 and (int(k * 40) % 2 == 0): d.rectangle((90 + f.getlength(lines[-1]) + 6, 250 + (len(lines) - 1) * 62, 96 + f.getlength(lines[-1]) + 6, 300 + (len(lines) - 1) * 62), fill=(30, 120, 240))
    return im
def _deal_img():
    im = Image.new('RGB', (960, 540), (12, 24, 48)); d = ImageDraw.Draw(im)
    d.text((480, 150), 'ACQUISITION', font=fnt(F_BLACK, 70), fill=(150, 200, 255), anchor='mm')
    d.text((480, 300), '$2,500,000,000', font=fnt(F_BLACK, 110), fill=(120, 255, 140), anchor='mm')
    d.text((480, 430), 'SEPTEMBER 2014', font=fnt(F_BLACK, 44), fill=(255, 255, 255), anchor='mm')
    return im
def scr_tex(scr):
    if isinstance(scr, tuple):
        if scr[0] == 'sales':
            n = int(scr[1]); n = int(round(n, -max(0, len(str(n)) - 3)))
            return timg('sales%d' % n, lambda: _sales_img(n))
        if scr[0] == 'tweet':
            k = round(cl(scr[1]), 2); return timg('tweet%.2f' % k, lambda: _tweet_img(k))
    return timg('scr_' + scr, {'code': _code_img, 'blocks': _blocks_img, 'shop': _shop_img, 'hate': _hate_img, 'deal': _deal_img,
                               'tweet': lambda: _tweet_img(1.0), 'bnight': lambda: _blocks_img(night=True)}[scr])

# ====================================================================== props
def monitor(S, p, yaw=0.0, scr='code', s=1.0, em=1.1, light=True):
    """flat 2009 monitor standing on surface point p; screen faces +z rotated by yaw. returns screen centre"""
    R = Ry(yaw); O = V(*p)
    def P(x, y, z): return O + R @ (V(x, y, z) * s)
    box(S, P(0, .02, -.05), V(.22, .02, .14) * s, '#1e1e24', .4, R=R)
    box(S, P(0, .25, -.1), V(.05, .23, .03) * s, '#1e1e24', .4, R=R)
    box(S, P(0, .62, -.05), V(.62, .37, .035) * s, '#121216', .5, R=R)
    tbox(S, P(0, .63, -.012), V(.58, .33, .01) * s, '#ffffff', scr_tex(scr), R=R, em=em)
    if light: add_light(S, P(0, .6, .9), '#bcd4ff', .9, 3.2)
    return tuple(P(0, .63, 0))
def can(S, p, col='#2a8ae0'):
    S.rs.cvx(V(*p), _cyl(.05, .17, 10), M(col, .7))
    S.rs.cvx(V(p[0], p[1] + .17, p[2]), _cyl(.045, .01, 10), M('#c8ccd4', .8))
def cube(S, c, s=1.0, kind='grass', R=None):
    """voxel block, centre c, edge s"""
    h = s / 2
    if kind == 'grass':
        box(S, c, (h, h, h), DIRT, .08, R=R)
        box(S, (c[0], c[1] + h * .82, c[2]), (h * 1.005, h * .19, h * 1.005), GRASS, .08, R=R)
    else:
        col = {'dirt': DIRT, 'stone': STONE, 'wood': WOOD, 'leaf': LEAF, 'sand': SAND, 'plank': '#b88a52', 'water': WATER, 'gold': '#f0c030'}[kind]
        box(S, c, (h, h, h), col, .5 if kind == 'gold' else .08, em=.25 if kind == 'gold' else 0.0, R=R)
def shovel(S, a, b):
    """generic garden shovel from hand a toward blade end b"""
    a = V(*a); b = V(*b)
    S.rs.cap(a, b, .03, M('#8a6a44', .3))
    d = (b - a) / max(np.linalg.norm(b - a), 1e-4)
    S.rs.ell(b + d * .14, V(.11, .16, .03), M('#9aa0aa', .8))
def controller(S, p, R=None, col='#1e1e26'):
    R = R if R is not None else np.eye(3, dtype=np.float32)
    box(S, p, (.12, .03, .07), col, .4, R=R)
    for sx in (-1, 1): S.rs.ell(V(*p) + R @ V(sx * .11, -.01, .03), V(.05, .035, .05), M(col, .4), R)
def keys(S, p):
    S.rs.ell(V(*p), V(.04, .04, .01), M('#d8b040', .9))
    S.rs.cap(V(*p) + V(0, -.03, 0), V(*p) + V(0, -.16, 0), .015, M('#d8b040', .9))

# ====================================================================== outside views
def _stockholm(S, z0, t=0.0, night=True, snow=True):
    def f():
        rng = random.Random(14)
        cols = ('#c8843a', '#b84a32', '#e0b850', '#5a8a7a', '#d8a070', '#a85a3a', '#e8d0a0')
        for k in range(11):
            x = -17 + k * 3.2; hh = rng.uniform(5, 8); z = z0 - 3.5 - rng.uniform(0, 2.5)
            box(S, (x, hh / 2, z), (1.5, hh / 2, 1.2), cols[k % len(cols)], .05)
            S.rs.cvx(V(x, hh, z), cvx.hull([(sx * 1.6, 0, sz * 1.3) for sx in (-1, 1) for sz in (-1, 1)] + [(0, 1.3, sz * 1.3) for sz in (-1, 1)]), M('#eef2f8' if snow else '#3a3a44', .1))
            for r in range(3):
                for j in range(3):
                    lit = rng.random() < (.6 if night else .1)
                    box(S, (x - .9 + j * .9, 1.4 + r * 1.8, z + 1.22), (.22, .4, .02), '#ffd890' if lit else ('#2a3040' if night else '#9ab4c8'), .1, em=.9 if lit else 0.0)
        S.rs.cvx(V(4.5, 0, z0 - 12), _cyl(1.0, 10, 8, .9), M('#a85a3a', .05))
        S.rs.cvx(V(4.5, 10, z0 - 12), cvx.hull([(math.cos(a) * 1.0, 0, math.sin(a) * 1.0) for a in np.linspace(0, 2 * PI, 9)[:-1]] + [(0, 5.0, 0)]), M('#3a6a5a', .2))
        box(S, (0, .02, z0 - 1.5), (30, .02, 2), '#e8eef4' if snow else '#5a5a60', .05)
        for x in (-8, 0, 8):
            S.rs.cap(V(x, 0, z0 - 1.0), V(x, 3.8, z0 - 1.0), .06, M('#1a1a20', .5)); S.rs.ell(V(x, 3.9, z0 - 1.0), V(.18, .25, .18), M('#ffe0a0', .3, 1.2 if night else .2))
    nc(S, f)
    if snow:
        rng = random.Random(7)
        for k in range(46):
            x = rng.uniform(-12, 12); z = z0 - rng.uniform(.5, 4); sp = rng.uniform(.6, 1.1)
            y = 9.5 - ((t * sp + rng.uniform(0, 9.5)) % 9.5)
            S.rs.ell(V(x + .3 * math.sin(t + k), y, z), V(.06, .06, .06), M('#ffffff', .1, .4))
def _skyline(S, z0, t=0.0):
    def f():
        rng = random.Random(22)
        for k in range(12):
            x = -18 + k * 3.3; hh = rng.uniform(6, 16); z = z0 - 5 - rng.uniform(0, 5)
            box(S, (x, hh / 2, z), (1.3, hh / 2, 1.2), ('#5a6a7a', '#4a5868', '#6a7888', '#3e4a5a')[k % 4], .5)
            for r in range(int(hh / 1.4)):
                box(S, (x, .8 + r * 1.4, z + 1.22), (1.0, .18, .02), '#a8c8e8', .6, em=.15)
        S.rs.cvx(V(-6, 0, z0 - 30), cvx.hull([(math.cos(a) * r * 18, y * 9, math.sin(a) * r * 6) for a in np.linspace(0, 2 * PI, 9)[:-1] for (r, y) in ((1, 0), (.3, 1.0))]), M('#6a7a8e', .05))
        S.rs.ell(V(-6, 8.6, z0 - 29.5), V(4.5, 1.0, 2.0), M('#f4f6fa', .1))
    nc(S, f)
    rng = random.Random(3)
    for k in range(30):
        x = rng.uniform(-10, 10); z = z0 - rng.uniform(.4, 3); y = 9 - ((t * 9 + rng.uniform(0, 9)) % 9)
        S.rs.cap(V(x, y, z), V(x - .05, y - .45, z), .012, M('#c8d8ec', .2, .3))
def _beverly(S, z0, t=0.0):
    def f():
        box(S, (0, .02, z0 - .2), (9, .02, 1.6), '#e8e4dc', .2)
        box(S, (0, .05, z0 - 3.2), (8.0, .05, 1.6), '#3ab8e8', .9, em=.25)            # pool
        box(S, (0, .03, z0 - 3.2), (8.5, .03, 2.0), '#f0ece4', .2)
        for k, x in enumerate((-11, -7.5, -3.5, 3.5, 7.5, 11)): V4.palm(S, x, z0 - 6.0 - (k % 2) * 1.2, 7.0 + (k % 3), k)
        for k in range(7):
            S.rs.cvx(V(-18 + k * 6, 0, z0 - 34), cvx.hull([(math.cos(a) * r * 6, y * 3.2, math.sin(a) * r * 3) for a in np.linspace(0, 2 * PI, 9)[:-1] for (r, y) in ((1, 0), (.35, 1.0))]), M(('#8a6a5a', '#7a5e52')[k % 2], .05))
        for k in range(8): S.rs.ell(V(-14 + k * 4, 1.0, z0 - 9), V(1.6, 1.1, 1.0), M('#3a7a3a', .05))
    nc(S, f)

# ====================================================================== 2009 Stockholm flat, night
LAP = (0.0, 1.26, -1.3)            # laptop base centre on the desk island (desk top 1.26, z -1.75..-.65); screen faces -z (Notch at NT)
NT = (0.0, 0, -2.25)               # Notch behind the desk island, facing +z
KBD = (0.0, 1.29, -1.42)           # laptop keyboard (hands)
def laptop(S, p, scr='code', open_=1.0):
    O = V(*p)
    box(S, O + V(0, .015, 0), (.42, .015, .28), '#3a3a42', .6)
    box(S, O + V(0, .032, -.06), (.36, .002, .16), '#1a1a1e', .3)
    a = -.25 - (1 - open_) * 1.3
    R = Rx(PI) @ Rx(a)
    c = O + V(0, .03, .27) + Rx(-a) @ V(0, .28, 0)
    box(S, c, (.42, .28, .012), '#4a4a54', .6, R=Rx(-a))
    tbox(S, c + Rx(-a) @ V(0, 0, -.014), (.39, .25, .004), '#ffffff', scr_tex(scr), R=Ry(PI) @ Rx(a), em=1.2)
    add_light(S, tuple(c + V(0, .2, -.8)), '#bcd4ff', 1.0, 3.0)
def room09(S, t=0.0, scr='code', front=False):
    V4.window_wall(S, -4.4, [(-4.8, 4.6, 1.5, 1.9), (4.6, 4.6, 1.5, 1.9)], col='#2e3442', frame='#d8d4cc', curtains='#5a2a3a', motes=False, glare=False)
    V4.side_walls(S, '#2a303c'); V4.ceiling(S, 8.6, '#20242e')
    _stockholm(S, -6.0, t)
    V4.string_lights(S, (-7.6, 7.6, -4.1), (7.6, 7.6, -4.1), 22, .45, t)
    def deco():
        tbox(S, (0, 5.4, -4.18), (1.5, .85, .02), '#ffffff', timg('poster_blk', lambda: _blocks_img(640, 360, 8)), em=.25)
        V4.dress_shelf(S, (-6.2, 1.5, -4.0), 1.3, 41, 3, '#3a2a22')
        SX.wall_clock2(S, (5.0, 7.2, -4.18), 0, 2, 40)
        V4.cork_board(S, (2.4, 5.6, -4.15), .8, .55, 6)
    nc(S, deco)
    box(S, (0, 1.22, -1.2), (1.5, .04, .55), '#3a2e28', .3)
    for sx in (-1, 1): box(S, (sx * 1.38, .6, -1.2), (.06, .6, .5), '#2a221e', .3)
    laptop(S, LAP, scr)
    monitor(S, (1.05, 1.25, -1.0), PI + .35, 'code' if scr != 'code' else 'blocks', .8, .9, False)
    for j, (x, z) in enumerate(((-1.0, -1.45), (-1.18, -1.2), (.95, -1.55))): can(S, (x, 1.26, z), ('#2a8ae0', '#e83a3a', '#2a8ae0')[j])
    SX.mug(S, (-.8, 1.26, -.85), '#f2f2f2', 0, True, t)
    SX.pizza_box(S, (2.6, 0, -1.4), .3, .0, .8)
    if front: nc(S, lambda: box(S, (0, 4.5, 3.2), (8, 4.5, .15), '#2a303c', .05))
    # back wall: desk + big monitor + tower (behind Notch)
    box(S, (-3.4, 1.22, -3.7), (1.6, .04, .5), '#3a2e28', .3)
    for sx in (-1, 1): box(S, (-3.4 + sx * 1.5, .6, -3.7), (.06, .6, .45), '#2a221e', .3)
    monitor(S, (-3.4, 1.25, -3.9), 0.0, 'blocks', 1.0, .8, False)
    SX.desk_lamp(S, (-4.6, 1.26, -3.8), .4, 1.0)
    SX.pc_tower(S, (-2.0, 0, -3.6), 0.0, t, '#1e1e24', 2)
    V4.cable_run(S, (-2.0, .02, -3.4), (0.0, .02, -1.4), 3)
    V4.bean_bag(S, (5.6, 0, -1.2), '#3a6a3a', 1.6)
    SX.pizza_stack(S, (-5.4, 0, -1.6), 3, .3, 2)
    SX.plant(S, (-6.6, 0, -2.4), 1.3, seed=3)
    V4.floor_clutter(S, 4.6, 7.2, -3.4, -.6, 4, 9)
    pendant(S, (2.6, 8.6, -1.2), 1.0, .8, '#ffc890', 3.6, '#2a2a30')
    add_light(S, (-.6, 2.4, -1.0), '#a8c4ff', 1.0, 4.0)
def room_ground(): return V4.rug_ground(('#4a3e38', '#443832'), ('#2a3a5a', '#a87a3a'), rx=(-3.0, 3.0), rz=(-1.4, 2.4))

# ====================================================================== the world made of blocks
def blockworld(S, t=0.0, dig=None, extra=()):
    def f():
        rng = random.Random(2)
        for i in range(-12, 13):                                   # back hills
            hh = int(2 + 2 * math.sin(i * .45) + 1.5 * math.cos(i * .9))
            for k in range(max(1, hh)):
                for zz in (-9.5, -10.5, -11.5):
                    cube(S, (i, .5 + k + (zz < -10) * 1.0 + (zz < -11) * 1.0, zz), 1.0, 'grass' if k == hh - 1 else ('stone' if k < hh - 2 else 'dirt'))
        for i in range(-14, 15, 2):                                # far mountains
            hh = 6 + int(3 * math.sin(i * .3 + 1))
            box(S, (i, hh / 2, -20), (1.0, hh / 2, 1.0), '#7a8a9a', .05)
            box(S, (i, hh + .4, -20), (1.0, .4, 1.0), '#f0f4f8', .05)
        for k in range(6):                                          # clouds
            cx = -12 + k * 5 + (t * .3 % 5); cy = 11 + (k % 2)
            box(S, (cx, cy, -16 + k % 3), (1.6, .35, .9), '#ffffff', .05, em=.15)
        for (x, z) in ((-5.5, -4.0), (5.0, -5.5), (-8.0, -7.0), (8.5, -3.0)):   # cube trees
            for k in range(4): cube(S, (x, .5 + k, z), 1.0, 'wood')
            for dx in (-1, 0, 1):
                for dz in (-1, 0, 1):
                    for dy in (4, 5):
                        if dy == 5 and abs(dx) + abs(dz) == 2: continue
                        cube(S, (x + dx, .5 + dy, z + dz), 1.0, 'leaf')
        for k in range(5): cube(S, (3 + k % 3, .5 + k // 3, -2.5 - (k % 2)), 1.0, 'stone')
        for x in range(-4, -1): cube(S, (x, .5, -6), 1.0, 'sand')
        box(S, (1.0, 1.5, -12.6), (.5, .5, .5), '#fff4a0', .0, em=1.5)
    nc(S, f)
    for e in extra: cube(S, *e)
def block_ground():
    g = r3.hexc(GRASS); g2 = r3.hexc('#4e9a32'); w = r3.hexc(WATER); sd = r3.hexc(SAND); ln = r3.hexc('#3a7a26')
    def f(x, z):
        ix = np.floor(x + .5); iz = np.floor(z + .5)
        k = (_hash(ix, iz, 3.0) > .5)
        col = np.where(k[:, None], g[None], g2[None]) * (.92 + .12 * _hash(np.floor(x * 4), np.floor(z * 4), 2.0))[:, None]
        edge = (np.abs(x + .5 - np.floor(x + .5) - .5) > .47) | (np.abs(z + .5 - np.floor(z + .5) - .5) > .47)
        col = np.where(edge[:, None], ln[None], col)
        wat = (x > -9.5) & (x < -5.5) & (z > -3.5) & (z < .5)
        col = np.where(wat[:, None], w[None] * (.95 + .1 * np.sin(x * 3 + z * 2))[:, None], col)
        sa = (x > -10.5) & (x < -4.5) & (z > -4.5) & (z < 1.5) & ~wat
        col = np.where(sa[:, None], sd[None], col)
        return col.astype(np.float32)
    return f

# ====================================================================== Mojang office 2011
def office11(S, t=0.0):
    V4.window_wall(S, -4.4, [(-4.8, 4.6, 1.6, 2.0), (4.8, 4.6, 1.6, 2.0)], col='#d8d4cc', frame='#3a3a40', motes_t=t)
    V4.side_walls(S, '#c8c4bc'); V4.ceiling(S, 8.8, '#e8e4dc')
    _stockholm(S, -6.0, t, night=False, snow=False)
    def deco():
        tbox(S, (0, 6.9, -4.15), (1.7, .42, .03), '#ffffff', timg('mojsign', lambda: _sign_img('MOJANG', (1000, 240), (30, 30, 36), (240, 90, 60), fs=150)), em=.4)
        box(S, (0, 4.3, -4.22), (1.95, 1.15, .03), '#16161c', .6)
        tbox(S, (0, 4.3, -4.17), (1.85, 1.05, .01), '#ffffff', scr_tex('blocks'), em=1.1)
        V4.dress_shelf(S, (-6.4, 1.5, -4.0), 1.2, 51, 3)
    nc(S, deco)
    for j, x in enumerate((-2.6, 2.6)):
        box(S, (x, 1.22, -2.5), (1.1, .04, .55), '#e8e4dc', .3)
        for sx in (-1, 1): box(S, (x + sx * 1.0, .6, -2.5), (.05, .6, .5), '#3a3a40', .5)
        monitor(S, (x - .25, 1.26, -2.75), 0.0, ('blocks', 'code')[j], .9, .9, False)
        SX.keyboard(S, (x - .25, 1.27, -2.2), 0.0, '#2a2a30')
        can(S, (x + .7, 1.26, -2.3), '#2a8ae0')
    for (x, z) in ((-5.4, -1.0), (5.6, -.4), (6.4, -1.6)): cube(S, (x, .55, z), 1.1, 'grass')
    SX.plant(S, (-6.6, 0, -2.6), 1.5, seed=4); SX.plant(S, (6.8, 0, -3.0), 1.4, seed=6)
    V4.string_lights(S, (-7.6, 7.8, -4.1), (7.6, 7.8, -4.1), 22, .4, t)
    pendant(S, (0, 8.8, -1.2), 1.0, 1.0, '#fff0d0', 3.6, '#2a2a30')
def office_ground(): return V4.rug_ground(('#b89a78', '#b09270'), ('#5aa83a', '#8a5a34'), rx=(-3.0, 3.0), rz=(-1.2, 2.4))

# ====================================================================== boardroom 2014
def board14(S, t=0.0, scr='tweet'):
    V4.window_wall(S, -4.4, [(0.0, 4.6, 6.6, 3.2)], col='#2a2e36', frame='#8a8e98', motes=False, glare=False)
    V4.side_walls(S, '#2e323a'); V4.ceiling(S, 8.8, '#22262c')
    _skyline(S, -6.0, t)
    def deco():
        if scr != 'off':
            box(S, (-6.0, 4.4, -2.6), (.04, 1.15, 1.95), '#121216', .6, R=None)
            tbox(S, (-5.94, 4.4, -2.6), (1.85, 1.05, .01), '#ffffff', scr_tex(scr), R=Ry(PI / 2), faces=('+z',), em=1.2)
    nc(S, deco)
    box(S, (0, 1.22, -1.75), (3.0, .05, .45), '#1a1a1e', .8)
    for sx in (-1, 1): box(S, (sx * 2.4, .6, -1.75), (.15, .6, .4), '#2a2a30', .6)
    for j, x in enumerate((-1.3, 1.6)):
        laptop(S, (x, 1.27, -1.75), 'tweet' if j == 0 else 'code')
    SX.mug(S, (.6, 1.27, -1.6), '#f2f2f2')
    for sx in (-1, 1): SX.office_chair(S, (sx * 3.6, 0, -1.9), -sx * PI / 2, '#1a1a1e', '#2a2a30')
    SX.plant(S, (6.4, 0, -2.6), 1.6, seed=8)
    pendant(S, (-1.2, 8.8, -1.4), 1.0, 0.0, '#fff0d8', 4.2, '#1a1a1e'); pendant(S, (1.2, 8.8, -1.4), 1.0, 0.0, '#fff0d8', 4.2, '#1a1a1e')
def board_ground(): return V4.rug_ground(('#3a3a40', '#36363c'), ('#2a3a5a', '#4a5a7a'), rx=(-3.4, 3.4), rz=(-1.4, 2.4))

# ====================================================================== Beverly Hills mansion
CANDYC = ('#ff3a6a', '#ffd23a', '#3ad86a', '#3a9aff', '#ff8a2a', '#c84ae8', '#ffffff')
def _candy_img():
    im = Image.new('RGB', (900, 1000), (250, 246, 240)); d = ImageDraw.Draw(im); rng = random.Random(3)
    for r in range(5):
        y0 = 30 + r * 192
        d.rectangle((0, y0 + 160, 900, y0 + 176), fill=(200, 190, 180))
        for j in range(6):
            x0 = 20 + j * 147
            d.rounded_rectangle((x0, y0, x0 + 120, y0 + 160), 16, fill=(225, 240, 248), outline=(190, 200, 210), width=4)
            c = CANDYC[(r * 6 + j) % len(CANDYC)]; cc = tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))
            for k in range(26):
                cx = x0 + 14 + rng.random() * 92; cy = y0 + 50 + rng.random() * 100
                d.ellipse((cx - 9, cy - 9, cx + 9, cy + 9), fill=cc if k % 4 else (255, 255, 255))
            d.rectangle((x0 + 10, y0 + 6, x0 + 110, y0 + 30), fill=(60, 60, 70))
    return im
DISP = [(-4.9, 1.26, -2.45), (-3.8, 1.26, -2.45), (-2.7, 1.26, -2.45)]
def dispenser(S, p, col, t=0.0, s=1.0):
    S.rs.cvx(V(*p), _cyl(.24 * s, .3 * s, 12, .2 * s), M('#d8282a', .6))
    S.rs.cvx(V(p[0], p[1] + .3 * s, p[2]), _cyl(.27 * s, .7 * s, 14, .27 * s), M('#e8f4fa', .95))
    rng = random.Random(int(p[0] * 10))
    for k in range(26):
        a = rng.uniform(0, 2 * PI); r = rng.uniform(0, .21) * s
        S.rs.ell(V(p[0] + math.cos(a) * r, p[1] + .36 * s + rng.uniform(0, .58) * s, p[2] + math.sin(a) * r), V(.05, .05, .05) * s, M(col if k % 4 else '#ffffff', .4))
    S.rs.cvx(V(p[0], p[1] + 1.0 * s, p[2]), _cyl(.29 * s, .08 * s, 14, .2 * s), M('#d8282a', .6))
    box(S, (p[0], p[1] + .18 * s, p[2] - .27 * s), (.06 * s, .05 * s, .05 * s), '#c8ccd4', .8)
def mansion(S, t=0.0):
    V4.window_wall(S, -4.4, [(2.2, 4.6, 5.0, 3.4)], col='#f0ece6', frame='#2a2a2e', motes=False, glare=False)
    V4.side_walls(S, '#e8e2da'); V4.ceiling(S, 9.0, '#f4f0ea')
    _beverly(S, -6.0, t)
    def deco():
        tbox(S, (-5.4, 4.6, -4.17), (2.4, 2.65, .03), '#ffffff', timg('candywall', _candy_img), em=.2)
        box(S, (-5.4, 4.6, -4.22), (2.55, 2.8, .03), '#d8c8a8', .6)
        box(S, (-5.4, 7.6, -4.15), (2.4, .12, .05), '#ffd890', .2, em=1.5)
    nc(S, deco)
    box(S, (-3.8, .62, -2.45), (1.5, .62, .45), '#f4f0ea', .5)
    box(S, (-3.8, 1.25, -2.45), (1.6, .04, .5), '#2a2a2e', .9)
    for j, p in enumerate(DISP): dispenser(S, p, CANDYC[j], t)
    box(S, (4.0, .45, .4), (2.0, .45, .7), '#e8e2da', .2)
    box(S, (4.0, 1.05, -.2), (2.0, .7, .18), '#e8e2da', .2)
    SX.plant(S, (6.8, 0, -2.4), 1.8, seed=11)
    add_light(S, (-3.8, 3.0, -1.6), '#ffd8a0', 1.0, 4.0)
    pendant(S, (-3.8, 9.0, -1.6), 1.0, 0.0, '#ffe8c0', 3.6, '#c8a040')
def mansion_ground(): return V4.rug_ground(('#f0ece4', '#e8e4dc'), ('#c8b89a', '#d8c8a8'), rx=(-3.2, 3.2), rz=(-1.2, 2.4), tile=True)

# ====================================================================== today: kids' living room
TVC = (0, 3.1, -4.0)
def kids_now(S, t=0.0):
    V4.window_wall(S, -4.4, [(-5.4, 4.4, 1.6, 1.8), (5.4, 4.4, 1.6, 1.8)], col='#5a6a8a', frame='#f0ece4', curtains='#e8a040', motes_t=t)
    V4.side_walls(S, '#56658a'); V4.ceiling(S, 8.6, '#e8e4dc')
    V4.outside_suburb(S, -6.0, t)
    V4.string_lights(S, (-7.6, 7.4, -4.1), (7.6, 7.4, -4.1), 22, .45, t)
    def deco():
        V4.dress_shelf(S, (-6.2, 1.4, -4.0), 1.2, 61, 3)
    nc(S, deco)
    box(S, (0, .5, -3.7), (2.6, .5, .45), '#2a2a34', .3)
    box(S, (TVC[0], TVC[1], TVC[2] - .05), (2.1, 1.22, .06), '#0a0a0c', .7)
    tbox(S, (TVC[0], TVC[1], TVC[2] + .02), (2.0, 1.12, .004), '#ffffff', scr_tex('blocks'), em=1.3)
    add_light(S, (0, 3.0, -2.6), '#a8d0ff', 1.0, 4.5)
    for (x, z) in ((-5.6, -1.2), (6.0, -1.4)): cube(S, (x, .5, z), 1.0, 'grass')
    V4.bean_bag(S, (-3.6, 0, 1.4), '#d8282a', 1.5)
    SX.plant(S, (6.6, 0, -3.2), 1.4, seed=12)
    V4.floor_clutter(S, 5.0, 7.2, -.6, 1.6, 4, 66)
    pendant(S, (0, 8.6, -1.0), 1.0, 1.0, '#ffe8c0', 3.4, '#3a5a8a')
def kids_ground(): return V4.rug_ground(('#c8a888', '#c0a080'), ('#3a6ac8', '#ffd23a'), rx=(-3.0, 3.0), rz=(-1.4, 2.6))
