"""Episode 4 (Wanted Stars) assets: stars (2D HUD + 3D), police car, convertible, helicopter, bank, bag, medal, garden."""
import sys, math, random
sys.path.insert(0, '/home/claude/ep3'); sys.path.insert(0, '/home/claude/ep4')
from ep3lib import *
from ep3lib import _m
from PIL import Image, ImageDraw

C.CAST['cop'] = dict(top='#2a3f8a', pants='#1d2440', shoes='#141414', hair='#3a2416', cap='#1d2a5c', collar='#9fb4ff')
C.CAST['cop2'] = dict(top='#2a3f8a', pants='#1d2440', shoes='#141414', hair='#141414', cap='#1d2a5c', skin='#a8704a', collar='#9fb4ff')
C.CAST['bob'] = dict(C.CAST['c16'])

GOLD = '#ffcf2a'

# ---------------------------------------------------------------- 2D stars
def star_poly(cx, cy, R, r=None, rot=-math.pi / 2):
    r = r or R * .46
    return [(cx + (R if k % 2 == 0 else r) * math.cos(rot + k * math.pi / 5), cy + (R if k % 2 == 0 else r) * math.sin(rot + k * math.pi / 5)) for k in range(10)]

def hud(img, n, pops=(), t=0.0, y=.072, extra=0, flash=False, lose=None):
    """wanted-level HUD: 5 slots, n filled. pops: list of times (relative, s) when star i appeared -> pop anim.
    extra: additional red stars outside the 5 slots. lose: list of times stars vanish (index from the right)."""
    pim = Image.fromarray(img).convert('RGBA'); W, H = pim.size
    ov = Image.new('RGBA', (W * 2, H * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    R = 30 * 2; gap = 74 * 2
    tot = 5 + extra
    x0 = W - (tot - 1) * gap / 2
    cy = y * H * 2
    # dark pill behind
    d.rounded_rectangle((x0 - R - 26, cy - R - 20, x0 + (tot - 1) * gap + R + 26, cy + R + 20), radius=R + 20, fill=(20, 16, 30, 150))
    for i in range(tot):
        cx = x0 + i * gap
        filled = i < n or i >= 5
        sc_ = 1.0
        if filled and i < len(pops) and pops[i] is not None:
            k = t - pops[i]
            if k < 0: filled = False
            else: sc_ = ease_back(k / .25, 3.0) * (1 + .25 * max(0, 1 - k / .4))
        if lose and i < len(lose) and lose[i] is not None and t > lose[i]:
            k = t - lose[i]
            if k > .25: filled = False
            else: sc_ = 1 + k * 3
        if filled and flash and int(t * 6) % 2: col = (255, 255, 255, 255)
        elif filled: col = (255, 80, 70, 255) if i >= 5 else (255, 207, 42, 255)
        else: col = None
        RR = R * sc_
        d.polygon(star_poly(cx, cy, RR + 7), fill=(20, 16, 30, 255))
        if col: d.polygon(star_poly(cx, cy, RR), fill=col)
        else: d.polygon(star_poly(cx, cy, RR - 4), fill=(80, 74, 96, 255))
    ov = ov.resize((W, H), Image.LANCZOS)
    pim.alpha_composite(ov)
    return np.array(pim.convert('RGB'))

# ---------------------------------------------------------------- 3D stars
def star3d(S, p, s=1.0, spin=0.0, col=GOLD, k=1.0):
    if k <= .01: return
    p = np.asarray(p, f32)
    cp = S.cam.pos
    yaw = math.atan2(float(cp[0] - p[0]), float(cp[2] - p[2])) + spin
    Rb = Ry(yaw)
    m = _m(col, .6, .55)
    s = s * k
    S.rs.ell(p, V(.2, .2, .07) * s, m, Rb)
    for j in range(5):
        a = j * 2 * math.pi / 5
        R = Rb @ Rz(a)
        S.rs.box(p + R @ V(0, .27 * s, 0), V(.085 * s, .2 * s, .05 * s), m, R)
        # pointed tip
        S.rs.box(p + R @ V(0, .43 * s, 0), V(.045 * s, .07 * s, .045 * s), m, R)

def head_stars(S, pos, n, t, h=3.9, s=.75, pops=None, spin=True, red_from=99):
    """n stars in an arc above a character's head"""
    x, y, z = pos
    for i in range(n):
        k = 1.0
        if pops and i < len(pops) and pops[i] is not None:
            k = ease_back((t - pops[i]) / .3, 2.5) if t > pops[i] else 0
        off = (i - (n - 1) / 2) * .62 * s / .75
        hy = h + .12 * math.sin(t * 4 + i) - .1 * abs(i - (n - 1) / 2)
        star3d(S, (x + off, y + hy, z), s, (math.sin(t * 3 + i) * .5 if spin else 0), '#ff4a4a' if i >= red_from else GOLD, k)

# ---------------------------------------------------------------- vehicles
def police_car(S, x, z, yaw=0., t=0.0, lights=True):
    R = Ry(yaw); P = V(x, 0, z)
    S.rs.box(P + V(0, .85, 0), V(1.0, .45, 2.0), _m('#f4f4f6', .7), R)
    S.rs.box(P + R @ V(0, .9, 0), V(1.02, .16, 2.02), _m('#1d2a6a', .6), R)
    S.rs.box(P + V(0, 1.55, 0) + R @ V(0, 0, -.2), V(.9, .42, 1.15), _m('#f4f4f6', .7), R)
    S.rs.box(P + V(0, 1.6, 0) + R @ V(0, 0, -.2), V(.93, .3, 1.0), _m('#9fd4ff', .95, .1), R)
    on = int(t * 7) % 2 if lights else -1
    S.rs.box(P + V(0, 2.05, 0) + R @ V(-.4, 0, -.2), V(.36, .14, .22), _m('#ff2a2a', .5, 1.2 if on == 0 else .15), R)
    S.rs.box(P + V(0, 2.05, 0) + R @ V(.4, 0, -.2), V(.36, .14, .22), _m('#2a6aff', .5, 1.2 if on == 1 else .15), R)
    for sx in (-1, 1):
        for sz in (-1, 1):
            S.rs.ell(P + V(0, .42, 0) + R @ V(sx * .92, 0, sz * 1.25), V(.2, .42, .42), _m('#2a2a2e', .3), R)
        S.rs.ell(P + V(0, .95, 0) + R @ V(sx * .6, 0, 2.0), V(.18, .14, .06), _m('#fff6c8', .5, .8), R)

def convertible(S, x, z, yaw=0., t=0.0, col='#e0202a', driver='otto', pose=None, expr='happy', ex=None, ycar=0.0, sparkle=0.0, keys=False, aura=0.0):
    R = Ry(yaw); P = V(x, ycar, z)
    m = _m(col, .95, .02)
    S.rs.box(P + V(0, .8, 0), V(1.05, .42, 2.15), m, R)
    S.rs.ell(P + V(0, 1.05, 0) + R @ V(0, 0, 1.4), V(1.0, .25, .75), m, R)           # hood
    S.rs.ell(P + V(0, 1.05, 0) + R @ V(0, 0, -1.55), V(1.0, .28, .55), m, R)         # trunk
    S.rs.box(P + V(0, 1.32, 0) + R @ V(0, 0, .6), V(.95, .1, .03), _m('#bfe6ff', .98, .15), R @ Rx(-.35))  # low windshield
    S.rs.box(P + V(0, 1.2, 0) + R @ V(0, 0, -.55), V(.9, .1, .75), _m('#3a2a2a', .3), R)  # seats
    S.rs.box(P + V(0, 1.55, 0) + R @ V(0, 0, -.85), V(.85, .38, .14), _m('#3a2a2a', .3), R)
    for sx in (-1, 1):
        for sz in (-1, 1):
            S.rs.ell(P + V(0, .42, 0) + R @ V(sx * .95, 0, sz * 1.3), V(.22, .42, .42), _m('#202024', .3), R)
            S.rs.ell(P + V(0, .42, 0) + R @ V(sx * 1.12, 0, sz * 1.3), V(.06, .2, .2), _m('#d8d8de', .9), R)
        S.rs.ell(P + V(0, .95, 0) + R @ V(sx * .7, 0, 2.15), V(.13, .09, .05), _m('#fff6c8', .5, .9), R)
        S.rs.box(P + V(0, .7, 0) + R @ V(sx * 1.07, 0, 0), V(.03, .05, 1.9), _m('#f0f0f4', .9), R)
    if keys:
        S.rs.ell(P + V(0, 1.35, 0) + R @ V(.3, 0, -.4), V(.14, .14, .04), _m('#ffd23f', .95, .3), R @ Rx(1.2))
        S.rs.box(P + V(0, 1.35, 0) + R @ V(.3, 0, -.2), V(.04, .03, .16), _m('#ffd23f', .95, .3), R)
    if driver:
        ch(S, driver, P + R @ V(0, -.05, -.45), yaw, pose or dict(legL=1.45, legR=1.45, kneeL=1.45, kneeR=1.45, armL=(1.25, .25, .5), armR=(1.25, .25, .5), bob=-.36), expr, ex=ex)
        S.rs.ell(P + V(0, 1.3, 0) + R @ V(0, 0, .2), V(.22, .22, .035), _m('#2a2a2e', .4), R @ Rx(-1.35))
    if sparkle > 0:
        world.sparkle(S, P + V(0, 1.6, 0) + R @ V(.4, 0, 1.2), sparkle, 6, 1.0)
    if aura > 0:
        for j in range(10):
            a = j / 10 * 6.283 + t
            k = (t * .9 + j * .13) % 1
            S.rs.ell(P + V(math.cos(a) * 2.0, .5 + k * 2.5, math.sin(a) * 2.6), V(.3, .3, .3) * (1 - k) * aura, _m('#7a2ad0', .2, .6))

def helicopter(S, p, t, yaw=0., light=True):
    p = np.asarray(p, f32); R = Ry(yaw)
    body = _m('#2a3f8a', .6)
    S.rs.ell(p, V(1.3, 1.1, 2.0), body, R)
    S.rs.ell(p + R @ V(0, .15, 1.2), V(1.0, .8, .9), _m('#9fd4ff', .95, .1), R)
    S.rs.cap(p + R @ V(0, .2, -1.6), p + R @ V(0, .55, -5.0), .3, body)
    S.rs.box(p + R @ V(0, 1.0, -5.0), V(.06, .7, .4), body, R)
    S.rs.box(p + V(0, -1.35, 0), V(.1, .05, 1.8) , _m('#202024', .3), R @ Ry(0) ) if False else None
    for sx in (-1, 1):
        S.rs.box(p + R @ V(sx * .8, -1.35, 0), V(.08, .06, 1.8), _m('#202024', .3), R)
        S.rs.box(p + R @ V(sx * .6, -1.0, 0), V(.06, .35, .06), _m('#202024', .3), R)
    S.rs.cap(p + V(0, 1.0, 0), p + V(0, 1.4, 0), .12, _m('#202024', .3))
    for j in range(4):
        a = t * 31 + j * math.pi / 2
        S.rs.box(p + V(0, 1.45, 0), V(.12, .03, 3.6), _m('#2a2a30', .3), Ry(a + j * .1))
    if light:
        on = int(t * 5) % 2
        S.rs.ell(p + R @ V(0, -1.0, 1.5), V(.2, .15, .2), _m('#fffbe0', .3, 1.5))
        S.rs.ell(p + R @ V(0, 1.15, -.5), V(.12, .12, .12), _m('#ff2a2a', .3, 1.4 if on else .1))

# ---------------------------------------------------------------- props
def money_bag(S, p, s=1.0, yaw=0.):
    p = np.asarray(p, f32); R = Ry(yaw)
    S.rs.ell(p, V(.55, .6, .5) * s, _m('#c9a26a', .25), R)
    S.rs.ell(p + V(0, .62 * s, 0), V(.22, .14, .2) * s, _m('#b08a52', .25), R)
    S.rs.ell(p + V(0, .78 * s, 0), V(.28, .12, .26) * s, _m('#c9a26a', .25), R)
    img = getimg('dollar', lambda: textimg(['$'], (256, 256), '#c9a26a', '#1f7a2a', '#c9a26a', 230))
    S.box(p + R @ V(0, -.02 * s, .5 * s), V(.36, .36, .02) * s, R, '#c9a26a', tex=world.img_tex, tp={'img': img})

def medal(S, pos, yaw=0.):
    R = Ry(yaw); P = np.asarray(pos, f32)
    S.rs.box(P + R @ V(-.15, 1.62, .4), V(.06, .2, .02), _m('#2a6aff', .3), R @ Rz(.5))
    S.rs.box(P + R @ V(.15, 1.62, .4), V(.06, .2, .02), _m('#e8453a', .3), R @ Rz(-.5))
    S.rs.ell(P + R @ V(0, 1.38, .44), V(.2, .2, .05), _m('#ffcf2a', .95, .35), R)

def flower(S, p, s=1.0, squash=0.0):
    p = np.asarray(p, f32)
    hh = 1.2 * s * (1 - .85 * squash)
    S.rs.cap(p, p + V(0, hh, 0), .07 * s, _m('#3c9a3e', .2))
    for j in range(6):
        a = j / 6 * 6.283
        S.rs.ell(p + V(math.cos(a) * .35 * s, hh, math.sin(a) * .35 * s), V(.3, .1, .3) * s, _m('#ff5a9a', .3))
    S.rs.ell(p + V(0, hh + .05, 0), V(.2, .12, .2) * s, _m('#ffd23f', .3))
    for sx in (-1, 1):
        S.rs.ell(p + V(sx * .3 * s, hh * .4, 0), V(.3, .06, .14) * s, _m('#3c9a3e', .2), Rz(sx * .4))

def garden(S, cx=0., cz=8., t=0.0, broken=0.0):
    for k in range(-5, 6):
        x = cx + k * 1.1
        if broken > 0 and abs(x - cx) < 1.6: continue
        S.rs.box(V(x, .6, cz), V(.08, .6, .08), _m('#ffffff', .3))
    for zz in (.55, 1.0):
        for side in (-1, 1):
            S.rs.box(V(cx + side * 3.85, zz, cz), V(2.15, .05, .05), _m('#ffffff', .3))
    for k in range(9):
        x = cx - 5 + k * 1.25
        flower(S, (x, 0, cz - 2.2 - (k % 2) * .8), .9 + .1 * (k % 3))
    for k in range(4):
        world._bush(S, cx - 6 + k * 4, cz - 5, 1.2, k)
    # garden gnome
    g = V(cx + 3.2, 0, cz - 3.3)
    S.rs.ell(g + V(0, .45, 0), V(.32, .45, .3), _m('#2a6aff', .3))
    S.rs.ell(g + V(0, 1.0, 0), V(.24, .24, .24), _m('#ffd0ac', .2))
    S.rs.ell(g + V(0, .85, .1), V(.2, .2, .15), _m('#ffffff', .2))
    S.rs.cap(g + V(0, 1.15, 0), g + V(0, 1.75, 0), .18, _m('#e8453a', .3))

def bank(S, x=0., z=-20., t=0.0, robbed=True):
    S.rs.box(V(x, 4.5, z), V(6.5, 4.5, 3), _m('#e8e2d4', .2))
    S.rs.box(V(x, 9.4, z), V(7.0, .5, 3.4), _m('#cfc6b0', .2))
    for k in range(-2, 3):
        S.rs.cap(V(x + k * 2.6, .3, z + 3.3), V(x + k * 2.6, 8.8, z + 3.3), .38, _m('#f6f2e8', .3))
    S.rs.box(V(x, .2, z + 4.2), V(7.2, .2, 1.4), _m('#d8d0bc', .2))
    img = getimg('banksign', lambda: textimg(['BANK'], (640, 180), '#1f5a3a', '#ffd23f', '#123826', 140))
    S.box(V(x, 7.6, z + 3.95), V(3.2, .9, .1), None, '#1f5a3a', tex=world.img_tex, tp={'img': img})
    # door (blown open)
    S.rs.box(V(x, 2.4, z + 3.02), V(1.5, 2.4, .05), _m('#1a1410', .1))
    if robbed:
        S.rs.box(V(x - 2.2, .15, z + 5.6), V(1.4, .1, .7), _m('#6a4a2a', .3), Ry(.7))
        for j in range(14):
            r = random.Random(j)
            S.rs.box(V(x + r.uniform(-4, 4), .03, z + 5 + r.uniform(0, 5)), V(.28, .01, .14), _m('#7ccf55', .2), Ry(r.uniform(0, 3)))
    else:
        S.rs.box(V(x, 2.4, z + 3.05), V(1.4, 2.3, .06), _m('#7a4a24', .3))

def fruit_burst(S, c, t, n=16, seed=3):
    c = np.asarray(c, f32)
    cols = ['#ff4a3a', '#ffd23f', '#7ccf55', '#ff9a2a', '#c06bff']
    for j in range(n):
        r = random.Random(seed * 31 + j)
        v = V(r.uniform(-4, 4), r.uniform(4, 8), r.uniform(-3, 3))
        p = c + v * t + V(0, -9.8, 0) * t * t * .5
        if p[1] < .2: p[1] = .2
        S.rs.ell(p, V(.22, .22, .22), _m(cols[j % 5], .4))

def splash(S, c, t, n=26, seed=5):
    c = np.asarray(c, f32)
    for j in range(n):
        r = random.Random(seed * 17 + j)
        v = V(r.uniform(-3, 3), r.uniform(5, 9), r.uniform(-3, 3))
        p = c + v * t + V(0, -9.8, 0) * t * t * .5
        if p[1] < 0: continue
        S.rs.ell(p, V(.16, .2, .16), _m('#9fdcff', .95, .15))

def speedlines(img, k=1.0, seed=0):
    H, W = img.shape[:2]
    pim = Image.fromarray(img); d = ImageDraw.Draw(pim, 'RGBA')
    r = random.Random(seed)
    for j in range(26):
        a = r.uniform(0, 6.283); r0 = r.uniform(.45, .6) * H; r1 = r0 + r.uniform(.15, .35) * H
        cx, cy = W / 2, H / 2
        d.line((cx + math.cos(a) * r0, cy + math.sin(a) * r0, cx + math.cos(a) * r1, cy + math.sin(a) * r1), fill=(255, 255, 255, int(150 * k)), width=4)
    return np.array(pim)

# ---------------------------------------------------------------- v2 props
def umbrella(S, p, s=1.0, open_=1.0, col='#ffcf2a', tilt=0.0):
    p = np.asarray(p, f32)
    R = Rz(tilt)
    S.rs.cap(p + R @ V(0, -.9 * s, 0), p + R @ V(0, .15 * s, 0), .035 * s, _m('#7a5a2a', .4))
    S.rs.ell(p + R @ V(0, .1 * s, 0), V(.95 * open_ + .12, .32 + .1 * (1 - open_), .95 * open_ + .12) * s, _m(col, .95, .35), R)
    S.rs.ell(p + R @ V(0, .42 * s, 0), V(.06, .1, .06) * s, _m(col, .95, .35), R)
    S.rs.cap(p + R @ V(0, -.9 * s, 0), p + R @ V(.14 * s, -1.05 * s, 0), .035 * s, _m('#7a5a2a', .4))

def sliding_stars(S, p, t, n=4, s=.5, rate=1.6, seed=0):
    """stars falling onto an umbrella at p and sliding off the edge"""
    p = np.asarray(p, f32)
    for j in range(n):
        k = (t * rate / n + j / n) % 1
        side = 1 if (j + seed) % 2 else -1
        if k < .45:
            q = p + V(side * .2, 3.2 * (1 - k / .45), 0)
        else:
            u = (k - .45) / .55
            q = p + V(side * (.3 + 1.2 * u), -1.8 * u * u, .1)
        star3d(S, q, s, k * 6, GOLD, 1.0)

def bike(S, p, yaw=0., t=0.0, col='#2fae6a'):
    R = Ry(yaw); P = np.asarray(p, f32)
    for sz in (-.75, .75):
        c = P + R @ V(0, .55, sz)
        for j in range(14):
            a1 = j / 14 * 6.283; a2 = (j + 1) / 14 * 6.283
            S.rs.cap(c + R @ V(0, math.sin(a1) * .5, math.cos(a1) * .5), c + R @ V(0, math.sin(a2) * .5, math.cos(a2) * .5), .05, _m('#222226', .3))
    S.rs.cap(P + R @ V(0, .55, -.75), P + R @ V(0, 1.15, .1), .06, _m(col, .7))
    S.rs.cap(P + R @ V(0, 1.15, .1), P + R @ V(0, .55, .75), .06, _m(col, .7))
    S.rs.cap(P + R @ V(0, 1.15, .1), P + R @ V(0, 1.35, .55), .05, _m(col, .7))
    S.rs.cap(P + R @ V(-.35, 1.4, .6), P + R @ V(.35, 1.4, .6), .04, _m('#222226', .3))
    S.rs.box(P + R @ V(0, 1.2, -.2), V(.14, .05, .25), _m('#222226', .3), R)

def cake(S, p, s=1.0):
    p = np.asarray(p, f32)
    S.rs.ell(p + V(0, .02, 0), V(.7, .04, .7) * s, _m('#ffffff', .5))
    for k, (r, c) in enumerate(((.6, '#ffb6d0'), (.45, '#fff2f6'), (.3, '#ffb6d0'))):
        S.rs.cap(p + V(0, (.05 + k * .3) * s, 0), p + V(0, (.3 + k * .3) * s, 0), r * s, _m(c, .3))
    S.rs.ell(p + V(0, 1.0 * s, 0), V(.12, .12, .12) * s, _m('#e8202a', .7))

def cookie_stack(S, p, n=8, s=1.0):
    p = np.asarray(p, f32)
    for k in range(n):
        S.rs.ell(p + V(.04 * math.sin(k * 2.1), (.05 + k * .09) * s, .04 * math.cos(k * 1.7)), V(.3, .05, .3) * s, _m('#c8843a', .3))

def window_frame(S, c, w=1.6, h=1.9, col='#f4f0e6'):
    c = np.asarray(c, f32)
    for sx in (-1, 1):
        S.rs.box(c + V(sx * w, 0, 0), V(.12, h, .12), _m(col, .3))
    for sy in (-1, 1):
        S.rs.box(c + V(0, sy * h, 0), V(w + .12, .12, .12), _m(col, .3))
    S.rs.box(c + V(0, -h - .35, -.3), V(w + 4, .3, .4), _m('#7a8ad0', .3))
    for sx in (-1, 1):
        S.rs.box(c + V(sx * (w + 2.2), 0, -.2), V(2.0, h + .6, .2), _m('#5a6aa8', .3))

def fountain_dry(S, c=(0, 0, -13), t=0.0, r=4.0):
    """fountain without the water jets (so characters standing on it don't clip)"""
    cx, cy, cz = c; stone = _m('#e8dcc8', .2)
    for k in range(20):
        a1 = k / 20 * 6.283; a2 = (k + 1) / 20 * 6.283
        S.rs.cap(V(cx + math.cos(a1) * r, .7, cz + math.sin(a1) * r), V(cx + math.cos(a2) * r, .7, cz + math.sin(a2) * r), .38, stone)
    S.rs.ell(V(cx, .2, cz), V(r, .25, r), stone)
    S.rs.ell(V(cx, .62, cz), V(r - .25, .08, r - .25), r3.Mat('#5ab8ff', .95, .12, world_water_tex(), 0, {'t': t}))
    S.rs.cap(V(cx, .5, cz), V(cx, 3.2, cz), .45, stone)
    S.rs.ell(V(cx, 3.3, cz), V(1.6, .35, 1.6), stone)
    S.rs.ell(V(cx, 3.5, cz), V(1.4, .12, 1.4), _m('#6ac4ff', .9, .2))

def world_water_tex():
    import ep2lib
    return ep2lib._water_tex
