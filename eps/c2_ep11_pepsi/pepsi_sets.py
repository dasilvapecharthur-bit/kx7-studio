"""pepsi_sets.py — Origin Story ep11 (Pepsi). v4 sets, same conventions as sets_v4 / choc_sets
(y up, floor y=0, people ~3.2 tall facing +z, camera on +z). Free zone x[-3,3] z[-1.2,2.5].
  drug(S,t,mode)    1890s New Bern drugstore + soda fountain: window wall onto a small brick town, apothecary shelves
                    with jars, marble fountain counter right (top y 1.3, z -2.3, x .4..3.4) with taps + glasses, mixing
                    bench left (top y 1.25 at (-2.0,-2.3)) with jars/kola nuts. mode 'brad'|'pepsi'|'sugar'|'broke'.
  office(S,t)       1930s candy-company office (Loft): window onto a city, big desk (top y 1.25 at z -2.2), phone,
                    candy boxes, safe, filing cabinet, ledger.
  market(S,t,era)   supermarket: walls of cans/bottles, tasting table (top y 1.25 at z -1.0... see TABLE_Z) with two
                    cups; era '75' (Pepsi Challenge banner) or 'now'.
  harbor(S,t)       1989 harbour by day: sea, dock, grey old warships + submarine, crates of soda, cranes.
"""
import sys, math, random
sys.path.insert(0, '/home/claude/c2e11')
from c2lib import *
import c2lib as CL
import r3, cvx
import sets_c2 as SX
import sets_v3 as V3
import sets_v4 as V4
from sets_c2 import box, tbox, timg, nc, mat, _hash, _sign_img, fnt, F_BLACK
from sets_v3 import _cyl, pendant, crate
import choc_sets as CH
import numpy as np
from PIL import Image, ImageDraw

PI = math.pi
PBLUE = '#1a4ab8'; PRED = '#d8202a'; COLA = '#3a160c'; COKE = '#c8102e'
TABLE_Z = -1.9

# ====================================================================== props
def _label_img(kind):
    def mk():
        im = Image.new('RGB', (360, 240), (240, 236, 226)); d = ImageDraw.Draw(im)
        if kind == 'brad':
            d.rectangle((0, 0, 360, 240), fill=(222, 200, 150)); d.text((180, 120), "BRAD'S", fill=(110, 40, 20), font=fnt(F_BLACK, 84), anchor='mm')
        elif kind == 'coke':
            d.rectangle((0, 0, 360, 240), fill=(200, 16, 46)); d.text((180, 120), 'COLA', fill=(255, 255, 255), font=fnt(F_BLACK, 90), anchor='mm')
        else:
            d.rectangle((0, 0, 360, 80), fill=(216, 32, 42)); d.rectangle((0, 160, 360, 240), fill=(26, 74, 184))
            d.text((180, 120), 'PEPSI', fill=(26, 74, 184), font=fnt(F_BLACK, 92), anchor='mm')
        return im
    return timg('lab_' + kind, mk)
def _lbox(S, c, h, img, R):
    S.rs.box(c, h, SX.mat('#ffffff', .2, 0.0, SX.tx_img, dict(img=img, faces=('+z',)), R), R)
def bottle(S, p, s=1.0, kind='pepsi', R=None, big=False):
    """glass soda bottle standing at base p; big=True -> 12 oz (taller)"""
    R = R if R is not None else np.eye(3, dtype=np.float32)
    hs = 1.45 if big else 1.0
    O = V(*p)
    def at(x, y, z): return O + R @ V(x * s, y * s, z * s)
    S.rs.cvx(at(0, .17 * hs, 0), _cyl(.075 * s, .34 * hs * s, 10, .07 * s), M('#4a2a1a' if kind != 'clear' else '#a8c8c0', .7), R)
    S.rs.cvx(at(0, .38 * hs, 0), _cyl(.06 * s, .1 * s, 10, .03 * s), M('#4a2a1a', .7), R)
    S.rs.cap(at(0, .38 * hs, 0), at(0, .38 * hs + .12, 0), .028 * s, M('#4a2a1a', .7))
    S.rs.cvx(at(0, .38 * hs + .13, 0), _cyl(.034 * s, .03 * s, 10), M('#c8ccd4' if kind != 'brad' else '#d8b050', .8), R)
    _lbox(S, at(0, .17 * hs, .074), V(.06, .07 * hs, .004) * s, _label_img(kind), R)
def glass(S, p, s=1.0, fill=1.0, t=0.0):
    S.rs.cvx(V(p[0], p[1] + .13 * s, p[2]), _cyl(.08 * s, .26 * s, 10, .06 * s), M('#d8e8ec', .9))
    if fill > 0: S.rs.cvx(V(p[0], p[1] + .02 + .11 * s * fill, p[2]), _cyl(.07 * s, .22 * s * fill, 10, .055 * s), M(COLA, .6))
    if fill > .5: S.rs.ell(V(p[0], p[1] + .25 * s, p[2]), V(.07, .02, .07) * s, M('#c89a6a', .3))
def can(S, p, s=1.0, kind='pepsi', R=None):
    R = R if R is not None else np.eye(3, dtype=np.float32)
    col = PBLUE if kind == 'pepsi' else COKE
    S.rs.cvx(V(p[0], p[1] + .14 * s, p[2]), _cyl(.075 * s, .28 * s, 12), M(col, .6), R)
    S.rs.cvx(V(p[0], p[1] + .285 * s, p[2]), _cyl(.065 * s, .015 * s, 12), M('#c8ccd4', .8), R)
    _lbox(S, V(p[0], p[1] + .14 * s, p[2] + .074 * s), V(.05, .1, .003) * s, _label_img('pepsi' if kind == 'pepsi' else 'coke'), R)
def sugar_sack(S, p, s=1.0, yaw=0.0):
    S.rs.ell(V(p[0], p[1] + .42 * s, p[2]), V(.42, .45, .32) * s, M('#e8e0cc', .05), Ry(yaw))
    tbox(S, (p[0] + math.sin(yaw) * .335 * s, p[1] + .45 * s, p[2] + math.cos(yaw) * .335 * s), (.24 * s, .12 * s, .01), '#ffffff',
         timg('sugarlab', lambda: _sign_img('SUGAR', (360, 180), (236, 230, 214), (40, 60, 140), fs=90)), R=Ry(yaw), em=.05)
def kola(S, p, n=10, seed=3):
    rng = random.Random(seed)
    for k in range(n):
        a = rng.uniform(0, 2 * PI); d = .14 * math.sqrt(rng.random())
        S.rs.ell(V(p[0] + math.cos(a) * d, p[1] + .03, p[2] + math.sin(a) * d), V(.05, .035, .04), M(('#8a4a3a', '#a85a44', '#6a3a2a')[k % 3], .3), Ry(k))
def jar(S, p, col, s=1.0):
    S.rs.cvx(V(p[0], p[1] + .16 * s, p[2]), _cyl(.11 * s, .32 * s, 10), M('#e0ecec', .9))
    S.rs.cvx(V(p[0], p[1] + .13 * s, p[2]), _cyl(.095 * s, .24 * s, 10), M(col, .3))
    S.rs.cvx(V(p[0], p[1] + .35 * s, p[2]), _cyl(.08 * s, .06 * s, 10), M('#2a2a30', .5))
def nickel(S, p, s=1.0, R=None):
    S.rs.cvx(V(*p), _cyl(.07 * s, .012 * s, 14), M('#6f757e', .5), R if R is not None else Rx(PI / 2))
def blindfold(S, head, yaw=0.0):
    """black band around the eyes: head = h['head'] (centre)"""
    c = np.asarray(head, np.float32)
    S.rs.ell(V(c[0], c[1] + .02, c[2]), V(.37, .075, .37), M('#18181e', .2), Ry(yaw))
def stool(S, p):
    S.rs.cap(V(p[0], 0, p[2]), V(p[0], .95, p[2]), .05, M('#c8ccd4', .8))
    S.rs.cvx(V(p[0], 1.0, p[2]), _cyl(.24, .08, 12), M(PRED, .3))

# ====================================================================== 1890s drugstore + soda fountain
def _town(S, z0, t=0.0):
    CH._town_view(S, z0, t)
    def f():
        box(S, (0, .02, z0 - 1.6), (24, .02, 1.4), '#8a7a62', .05)
        for x in (-6, 1, 7):
            S.rs.cap(V(x, 0, z0 - .6), V(x, 3.4, z0 - .6), .06, M('#2a2a2a', .5)); S.rs.ell(V(x, 3.5, z0 - .6), V(.16, .22, .16), M('#fff0c0', .3, .6))
    nc(S, f)
def drug(S, t=0.0, mode='brad'):
    dark = mode == 'broke'
    V4.window_wall(S, -4.4, [(-4.6, 4.3, 1.4, 2.0), (4.6, 4.3, 1.4, 2.0)], col='#3e4a44', frame='#e8e0cc', curtains='#7a2a2a', motes_t=t)
    V4.side_walls(S, '#3a443e'); V4.ceiling(S, 8.8, '#3a3430')
    _town(S, -6.0, t)
    def deco():
        # apothecary shelves on the back wall centre: 4 shelves of jars
        box(S, (0, 3.6, -4.1), (2.3, 3.0, .25), '#4a2e1e', .2)
        rng = random.Random(5)
        for r in range(4):
            y = 1.4 + r * 1.25
            box(S, (0, y, -3.9), (2.2, .04, .25), '#6a4228', .2)
            for j in range(9):
                jar(S, (-1.95 + j * .49, y + .04, -3.95), ('#c83a2a', '#e8b030', '#3a8a5a', '#2a5aa8', '#8a3a8a', '#e8e0c8')[rng.randint(0, 5)], 1.1)
        sign = dict(brad="BRAD'S DRINK", pepsi='PEPSI-COLA', sugar='PEPSI-COLA', broke='BANKRUPT', pharm='PHARMACY')[mode]
        fg = (232, 190, 90) if mode == 'brad' else ((255, 255, 255) if mode != 'broke' else (200, 60, 50))
        bg = (40, 22, 14) if mode == 'brad' else ((26, 74, 184) if mode != 'broke' else (30, 26, 24))
        tbox(S, (0, 7.5, -4.12), (2.3, .42, .03), '#ffffff', timg('dsg_' + mode, lambda: _sign_img(sign, (1100, 200), bg, fg, fs=84, border=(232, 190, 90))), em=.4)
        tbox(S, (-7.82, 4.4, -1.6), (.03, .9, 1.2), '#ffffff', timg('drugstore', lambda: _sign_img('DRUGS', (500, 380), (30, 40, 34), (232, 200, 120), fs=120, border=(232, 200, 120))), R=Ry(PI / 2), faces=('+z',), em=.1)
        SX.wall_clock2(S, (5.8, 6.8, -4.18), 0, 4, 20)
        for x in (-7.82, 7.82):
            for k in range(5): box(S, (x, 1.6 + k * .6, 1.0), (.02, .05, 1.0), '#4a2e1e', .2)
    nc(S, deco)
    # soda fountain counter (right): marble top y 1.3, z -2.3
    box(S, (1.9, .64, -2.3), (1.5, .64, .45), '#5a2e22', .25)
    box(S, (1.9, 1.3, -2.3), (1.6, .04, .52), '#e8e4dc', .5)
    for j in range(3):
        x = 1.0 + j * .8
        S.rs.cap(V(x, 1.32, -2.6), V(x, 1.85, -2.6), .045, M('#c8ccd4', .9))
        S.rs.cap(V(x, 1.85, -2.6), V(x, 1.85, -2.42), .035, M('#c8ccd4', .9))
        S.rs.ell(V(x, 2.0, -2.6), V(.07, .1, .07), M('#2a2a30', .5))
    for j in range(3): stool(S, (.9 + j * 1.0, 0, -1.55))
    if mode in ('brad', 'pepsi'):
        for j in range(3): glass(S, (2.9 + (j % 2) * .2, 1.32, -2.15 - j * .12), 1.0, 1.0 - .3 * j)
        for j in range(4): bottle(S, (.6 + j * .22, 1.32, -2.55), 1.0, 'brad' if mode == 'brad' else 'pepsi')
    # mixing bench (left): top y 1.25 at (-2.0, -2.3)
    box(S, (-2.0, 1.22, -2.3), (1.0, .04, .5), '#8a5a34', .2)
    for sx in (-1, 1): box(S, (-2.0 + sx * .9, .6, -2.3), (.06, .6, .45), '#5a3a22', .2)
    jar(S, (-2.6, 1.26, -2.45), '#e8e0c8', 1.1); jar(S, (-2.3, 1.26, -2.5), '#c83a2a', 1.0)
    S.rs.cvx(V(-1.7, 1.34, -2.2), _cyl(.22, .16, 12, .2), M('#c8c8cc', .6)); S.rs.ell(V(-1.7, 1.42, -2.2), V(.18, .05, .18), M(COLA, .6))
    kola(S, (-1.2, 1.26, -2.35), 10, 4)
    if mode == 'sugar' or mode == 'broke':
        for j, (x, z, y) in enumerate(((-5.4, -2.6, 0), (-6.2, -1.6, 0), (-5.8, -2.2, .8), (5.4, -2.8, 0), (6.2, -1.8, 0), (5.8, -2.4, .8), (-4.6, -3.2, 0), (4.6, -3.4, 0))):
            sugar_sack(S, (x, y, z), 1.25, j * .7)
    else:
        crate(S, (-6.4, 0, -2.6), 6, .1); crate(S, (6.4, 0, -2.8), 6, -.1)
        V4.floor_clutter(S, -7.2, -5.0, -.6, 1.6, 4, 21); V4.floor_clutter(S, 5.2, 7.2, -.6, 1.6, 4, 22)
    lk = .25 if dark else 1.0
    pendant(S, (-1.8, 8.8, -1.2), 1.0, .45 * lk, '#ffd890', 3.6, '#2a3a2a'); pendant(S, (2.0, 8.8, -1.4), 1.0, lk, '#ffd890', 3.6, '#2a3a2a')
    add_beam(S, (-4.6, 5.0, -4.3), (-1.6, 0, .6), 1.2, 2.2, '#fff0d0', .07 * lk)
    add_beam(S, (4.6, 5.0, -4.3), (1.6, 0, .6), 1.2, 2.2, '#fff0d0', .07 * lk)
    if not dark: V4.string_lights(S, (-7.6, 7.9, -4.1), (7.6, 7.9, -4.1), 18, .45, t, cols=('#ffcf6a', '#ffe0a0'))
def drug_ground(): return V4.rug_ground(('#6a5a4a', '#625244'), ('#2a4a3a', '#c8a060'), rx=(-3.0, 3.0), rz=(-1.2, 2.4), tile=True)

# ====================================================================== 1930s candy-company office
def _city_day(S, z0):
    def f():
        rng = random.Random(8)
        for k in range(14):
            x = -20 + k * 3.1; h = rng.uniform(6, 16); z = z0 - 6 - rng.uniform(0, 5)
            col = ('#9a8a7a', '#b8a890', '#7a7a84', '#a89070')[k % 4]
            box(S, (x, h / 2, z), (1.3, h / 2, 1.2), col, .05)
            for j in range(int(h / 1.2)):
                for i in (-1, 1): box(S, (x + i * .55, .8 + j * 1.2, z + 1.21), (.22, .3, .02), '#6a8ab0', .4)
        S.rs.cap(V(6, 0, z0 - 14), V(6, 26, z0 - 14), .9, M('#c8c0b0', .2))   # tall tower (Chrysler-ish spire, generic)
        S.rs.cvx(V(6, 27, z0 - 14), _cyl(.9, 3.0, 8, .05), M('#d8d8dc', .8))
    nc(S, f)
def office(S, t=0.0):
    V4.window_wall(S, -4.4, [(-4.4, 4.6, 1.6, 2.2), (4.4, 4.6, 1.6, 2.2)], col='#4a3a3a', frame='#d8d0c0', curtains='#5a1a22', motes_t=t)
    V4.side_walls(S, '#3e3236'); V4.ceiling(S, 8.8, '#2e2628')
    _city_day(S, -6.0)
    def deco():
        tbox(S, (0, 6.6, -4.12), (1.9, .38, .03), '#ffffff', timg('loft', lambda: _sign_img('LOFT CANDY CO.', (1000, 200), (40, 16, 22), (240, 200, 120), fs=96, border=(240, 200, 120))), em=.3)
        for k, col in enumerate(('#8a2a3a', '#c8a040', '#2a5a8a')):
            box(S, (-1.4 + k * 1.4, 4.3, -4.15), (.5, .65, .03), col, .1)
            box(S, (-1.4 + k * 1.4, 4.3, -4.12), (.42, .57, .01), '#e8dcc0', .1)
        SX.wall_clock2(S, (0, 5.4, -4.18), 0, 3, 40)
        # filing cabinet + safe
        box(S, (-6.4, 1.4, -3.4), (.55, 1.4, .5), '#5a6a5a', .4)
        for k in range(4): box(S, (-6.4, .4 + k * .7, -2.88), (.4, .25, .02), '#4a5a4a', .4)
        box(S, (6.4, .9, -3.2), (.8, .9, .7), '#2a2a30', .6)
        S.rs.cvx(V(6.4, 1.0, -2.48), _cyl(.22, .05, 14), M('#c8a040', .9), Rx(PI / 2))
    nc(S, deco)
    # desk: top y 1.25 at z -2.2, x -1.6..1.6
    box(S, (0, .62, -2.2), (1.6, .62, .55), '#5a2e1e', .3)
    box(S, (0, 1.25, -2.2), (1.7, .04, .62), '#6a3a24', .4)
    V3.rotary_phone(S, (-1.1, 1.29, -2.2), .3, '#18181e')
    for j in range(3):   # candy boxes stacked
        box(S, (1.1, 1.36 + j * .14, -2.3), (.32, .06, .22), ('#c82a4a', '#e8c050', '#2a5aa8')[j], .3)
        box(S, (1.1, 1.36 + j * .14, -2.07), (.2, .03, .01), '#f4ecd8', .2)
    box(S, (0, 1.31, -2.05), (.35, .02, .25), '#e8e0c8', .1)     # ledger
    for j in range(4): S.rs.cap(V(-.25, 1.33, -2.25 + j * .1), V(.25, 1.33, -2.25 + j * .1), .004, M('#8a2a2a', .1))
    bottle(S, (.5, 1.29, -2.4), 1.0, 'pepsi')
    pendant(S, (0, 8.8, -1.4), 1.0, 1.0, '#ffe0b0', 3.4, '#2a2a30')
    SX.plant(S, (-4.8, 0, -3.2), 1.5, seed=7); SX.plant(S, (4.6, 0, -3.4), 1.4, seed=3)
    V4.floor_clutter(S, 5.0, 7.2, -.6, 1.4, 4, 41)
    add_beam(S, (-4.4, 5.0, -4.3), (-1.4, 0, .6), 1.3, 2.4, '#fff0d0', .22)
def office_ground(): return V4.rug_ground(('#5a4436', '#523e32'), ('#6a1a2a', '#c8a040'), rx=(-3.0, 3.0), rz=(-1.2, 2.4))

# ====================================================================== supermarket (1975 Pepsi Challenge / today)
def _cans_img(seed=1, w=1400, h=700, rows=5, era='75'):
    rng = random.Random(seed)
    im = Image.new('RGB', (w, h), (40, 34, 38)); d = ImageDraw.Draw(im)
    pal = [(26, 74, 184), (216, 32, 42), (26, 74, 184), (240, 190, 40), (30, 140, 90), (240, 240, 240)]
    rh = h / rows
    for r in range(rows):
        y0 = int(r * rh + 10); y1 = int((r + 1) * rh - 22)
        x = 8
        while x < w - 40:
            bw = 34; c = rng.choice(pal)
            d.rounded_rectangle((x, y0 + 10, x + bw, y1), 6, fill=c)
            d.rectangle((x + 4, (y0 + y1) // 2 - 6, x + bw - 4, (y0 + y1) // 2 + 6), fill=(250, 250, 250))
            x += bw + 5
        d.rectangle((0, y1 + 4, w, y1 + 20), fill=(190, 190, 196))
    return im
def market(S, t=0.0, era='75'):
    V4.window_wall(S, -4.4, [(5.0, 4.0, 1.7, 2.3)], col='#34404e', frame='#e8e2d4', curtains=None, motes_t=t)
    V4.side_walls(S, '#2e3644'); V4.ceiling(S, 8.6, '#262a34')
    V4.outside_suburb(S, -6.0, t)
    def deco():
        tbox(S, (-2.2, 3.8, -4.15), (3.6, 2.4, .03), '#ffffff', timg('canwall' + era, lambda: _cans_img(3, era=era)), em=.12)
        txt = 'THE PEPSI CHALLENGE' if era == '75' else 'SOFT DRINKS'
        tbox(S, (-2.2, 7.2, -4.15), (2.6, .42, .03), '#ffffff', timg('mk_' + era, lambda: _sign_img(txt, (1300, 210), (20, 30, 80), (255, 255, 255), fs=100, border=(216, 32, 42))), em=1.0)
        tbox(S, (-7.82, 4.0, -1.0), (.03, 2.4, 2.2), '#ffffff', timg('canwall2', lambda: _cans_img(7)), R=Ry(PI / 2), faces=('+z',), em=.1)
    nc(S, deco)
    add_light(S, (-2.2, 7.0, -3.2), '#6a9aff', 1.0, 4.0)
    # tasting table: top y 1.25 at z TABLE_Z, x -1.2..1.2, blue cloth
    box(S, (0, .62, TABLE_Z), (1.25, .62, .45), '#1a3a8a', .2)
    box(S, (0, 1.25, TABLE_Z), (1.32, .04, .5), '#f4f4f0', .2)
    for j, (x, lab) in enumerate(((-.5, 'Q'), (.5, 'M'))):
        S.rs.cvx(V(x, 1.42, TABLE_Z + .1), _cyl(.1, .3, 10, .08), M('#f4f4f0', .3))
        tbox(S, (x, 1.42, TABLE_Z + .2), (.07, .07, .01), '#ffffff', timg('cup_' + lab, lambda lab=lab: _sign_img(lab, (160, 160), (250, 250, 250), (20, 20, 20), fs=120)), em=.05)
    bottle(S, (-1.0, 1.29, TABLE_Z - .2), 1.0, 'clear'); bottle(S, (1.0, 1.29, TABLE_Z - .2), 1.0, 'clear')
    # shelves of cans right
    for r in range(3):
        box(S, (5.4, .5 + r * 1.0, -2.6), (1.4, .04, .4), '#c8ccd4', .6)
        for j in range(9): can(S, (4.2 + j * .3, .54 + r * 1.0, -2.6), 1.0, 'pepsi' if (j + r) % 3 else 'coke')
    V4.string_lights(S, (-7.6, 7.8, -4.1), (7.6, 7.8, -4.1), 22, .4, t, cols=('#7ad8ff', '#ff6a6a', '#ffffff'))
    pendant(S, (0, 8.6, -1.6), 1.0, 1.0, '#e8f0ff', 3.4, '#1a3a8a')
    add_beam(S, (5.0, 4.0, -4.3), (2.4, 0, .6), 1.3, 2.4, '#fff0d0', .2)
    SX.plant(S, (-6.6, 0, -.4), 1.6, seed=9)
    for j in range(3): crate(S, (-6.6 + (j % 2) * .3, j * .5, -3.0), 6, .1 * j)
def market_ground(): return V4.rug_ground(('#e8e4dc', '#dedad2'), ('#1a3a8a', '#d8202a'), rx=(-3.0, 3.0), rz=(-1.2, 2.6), tile=True)

# ====================================================================== 1989 harbour
def warship(S, x, z, s=1.0, sub=False, seed=1):
    g = '#6a7078'
    if sub:
        S.rs.cap(V(x - 4 * s, .2, z), V(x + 4 * s, .2, z), .7 * s, M('#2a2e34', .4))
        box(S, (x + .6 * s, 1.1 * s, z), (.6 * s, .7 * s, .25 * s), '#2a2e34', .4)
        return
    S.rs.cvx(V(x, .5 * s, z), cvx.hull(np.array([(-5, -.5, -.9), (-5, -.5, .9), (5, -.5, -.6), (5, -.5, .6), (6.4, .7, 0), (-5.2, .8, -1.1), (-5.2, .8, 1.1), (5.2, .8, -.9), (5.2, .8, .9)], np.float32) * s), M(g, .3))
    box(S, (x - .8 * s, 1.6 * s, z), (1.4 * s, .8 * s, .7 * s), '#7a8088', .3)
    box(S, (x - 1.0 * s, 2.8 * s, z), (.7 * s, .5 * s, .5 * s), '#7a8088', .3)
    S.rs.cap(V(x - 1.0 * s, 3.3 * s, z), V(x - 1.0 * s, 5.0 * s, z), .06 * s, M('#4a4e54', .4))
    S.rs.cap(V(x + 1.4 * s, 1.6 * s, z), V(x + 1.4 * s, 2.4 * s, z), .35 * s, M('#4a4e54', .3))
    for sx in (3.0, -3.6):
        box(S, (x + sx * s, 1.45 * s, z), (.35 * s, .25 * s, .35 * s), '#5a6068', .3)
        S.rs.cap(V(x + sx * s, 1.5 * s, z), V(x + (sx + 1.1 * (1 if sx > 0 else -1)) * s, 1.6 * s, z), .06 * s, M('#4a4e54', .4))
    S.rs.box(V(x, .4 * s, z + .95 * s), V(4.8 * s, .06 * s, .01), M('#c8302a', .2))  # waterline stripe
def harbor(S, t=0.0):
    def sea():
        box(S, (0, -.05, -30), (80, .05, 26), '#2a5a8a', .7)
        for k in range(24):
            rng = random.Random(k); x = rng.uniform(-30, 30); z = rng.uniform(-50, -6)
            box(S, (x + .4 * math.sin(t + k), .01, z), (rng.uniform(.4, 1.2), .01, .04), '#8ab8e0', .3)
        warship(S, -6, -12, 1.1, False, 1); warship(S, 9, -16, 1.0, False, 2); warship(S, 1, -22, .9, False, 3)
        warship(S, -2, -8.5, 1.0, True); warship(S, 14, -9, .9, True)
        for k, x in enumerate((-16, 18)):
            S.rs.cap(V(x, 0, -6), V(x, 12, -6), .3, M('#c8a030', .4))
            S.rs.cap(V(x, 12, -6), V(x + (6 if k else -6) * -1, 12, -6), .2, M('#c8a030', .4))
        for k in range(5): V3.peak(S, -40 + k * 20, -90, 14 + (k % 2) * 6, 22, k + 2)
    nc(S, sea)
    # dock edge + bollards
    box(S, (0, .15, -4.3), (12, .15, .3), '#5a5a60', .2)
    for x in (-4, 4): S.rs.cvx(V(x, .45, -4.0), _cyl(.18, .4, 10), M('#2a2a30', .5))
    # stacked crates of soda (left/right)
    for j in range(5):
        x = -4.6 + (j % 3) * 1.1; y = (j // 3) * .9
        box(S, (x, y + .45, -2.8), (.5, .45, .5), PBLUE, .2)
        tbox(S, (x, y + .45, -2.29), (.4, .2, .01), '#ffffff', _label_img('pepsi'), em=.05)
    for j in range(3): crate(S, (4.6 + j * .9, 0, -3.0), 6, .2 * j)
    S.rs.cap(V(6.8, 0, -1.6), V(6.8, 3.8, -1.6), .07, M('#2a2a2a', .5)); S.rs.ell(V(6.8, 3.9, -1.6), V(.16, .22, .16), M('#fff0c0', .3, .3))
    # flags (generic red flag, no emblem)
    S.rs.cap(V(-6.6, 0, -3.6), V(-6.6, 5.0, -3.6), .05, M('#c8ccd4', .7))
    box(S, (-6.0, 4.6, -3.6), (.6, .35 + .03 * math.sin(t * 4), .01), '#c8202a', .2)
def harbor_ground():
    a = r3.hexc('#8a8a8e'); b = r3.hexc('#808084')
    def f(x, z):
        n = _hash(np.floor(x / 1.6), np.floor(z / 1.6), 3.0)
        col = np.where((n < .5)[:, None], a[None], b[None]) * (.94 + .06 * n)[:, None]
        return col.astype(np.float32)
    return f
