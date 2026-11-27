from rend import *
import random

def lane_fn(c1='#d9d2c0', c2='#cfc7b2'):
    a = hexc(c1); b = hexc(c2); w = hexc('#ffffff'); g = hexc('#8fd36a')
    def f(x, z):
        inr = (z > -9) & (z < 12)
        k = (np.floor(z / 3) % 2 == 0)
        base = np.where(k[:, None], a[None], b[None])
        ln = inr & (np.abs((z % 3)) < .12)
        base = np.where(ln[:, None], w[None], base)
        gk = ((np.floor(x / 4) + np.floor(z / 4)) % 2 == 0)
        gr = np.where(gk[:, None], g[None], g[None] * .93)
        return np.where(inr[:, None], base, gr).astype(f32)
    return f

def facade(S, cx, cz, w=6, h=8, color='#f7a8c4', rows=2, cols=3, glass='#8cc4f0', roof='#d95f4a', door=True):
    S.box(np.array([cx, h / 2, cz], f32), np.array([w, h / 2, 1.5], f32), None, color, r=.3)
    S.sboxes.append((np.array([cx, h / 2, cz], f32), np.array([w, h / 2, 1.5], f32)))
    S.box(np.array([cx, h + .4, cz], f32), np.array([w + .4, .5, 1.9], f32), None, roof, r=.2)
    for r_ in range(rows):
        for c_ in range(cols):
            x = cx + (c_ - (cols - 1) / 2) * (2 * w / cols)
            y = 2.5 + r_ * 3.2
            S.box(np.array([x, y, cz + 1.5], f32), np.array([.95, 1.1, .06], f32), None, '#ffffff', r=.05)
            S.box(np.array([x, y, cz + 1.56], f32), np.array([.8, .95, .05], f32), None, glass, r=.04, emissive=.2)
    if door:
        S.box(np.array([cx, 1.3, cz + 1.52], f32), np.array([.8, 1.3, .06], f32), None, '#8a5a2b', r=.05)

def trophy(S, p, s=1.0):
    x, y, z = p
    for (dy, hx, hy, c) in ((0, .5, .12, '#ffd23f'), (.35, .12, .3, '#ffd23f'), (.9, .45, .35, '#ffd23f')):
        S.box(np.array([x, y + dy * s, z], f32), np.array([hx * s, hy * s, hx * s], f32), None, c, r=.1 * s, rim=.3, emissive=.3)
    for sx in (-1, 1):
        S.box(np.array([x + sx * .55 * s, y + .95 * s, z], f32), np.array([.08 * s, .22 * s, .08 * s], f32), None, '#ffd23f', r=.05, emissive=.3)

def podium(S, p, w=3.0, h=1.6, col='#ffd23f'):
    S.box(np.array([p[0], p[1] + h / 2, p[2]], f32), np.array([w, h / 2, w * .8], f32), None, col, r=.3, rim=.2)

def board(S, name, lines, pos, size=(4, 2.2), bg='#fffdf5', fg='#1b1b3a', border='#3a7bff', fs=70, px=(640, 360), emissive=0.0):
    img = getimg(name, lambda: textimg(lines, px, bg, fg, border, fs))
    S.box(np.array(pos, f32), np.array([size[0], size[1], .25], f32), None, bg, r=.2, tex=img_tex, tp={'img': img}, emissive=emissive)

def zzz(S, p, lt, n=3):
    img = getimg('Z', lambda: textimg(['Z'], (128, 128), '#cfe6ff', '#2a4a9a', '#2a4a9a', 100))
    for i in range(n):
        k = (lt * .8 + i / n) % 1.0
        q = np.array(p, f32) + np.array([k * .8 + i * .15, k * 2.2, 0], f32)
        sz = .25 + .35 * k
        S.box(q, np.array([sz, sz, .05], f32), None, '#cfe6ff', r=.04, tex=img_tex, tp={'img': img}, emissive=.7)

def banana(S, p, rot=0, s=1.0):
    R = Rz(rot)
    S.box(np.array(p, f32), np.array([.55 * s, .13 * s, .13 * s], f32), R, '#ffe23a', r=.12 * s, emissive=.4)
    S.box(np.array(p, f32) + R @ np.array([.55 * s, .12 * s, 0], f32), np.array([.1 * s, .12 * s, .1 * s], f32), R, '#6b4a1a', r=.05)

def stars(S, n=90, seed=4):
    rng = random.Random(seed)
    for i in range(n):
        a = rng.uniform(0, 6.28); e = rng.uniform(.25, 1.2)
        d = 300
        p = S.cam.pos + np.array([math.cos(a) * math.cos(e), math.sin(e), math.sin(a) * math.cos(e)], f32) * d
        S.box(p, np.array([.9, .9, .9], f32), None, '#ffffff', r=.2, emissive=1.0)

def moon(S, p):
    S.box(np.array(p, f32), np.array([9, 9, 3], f32), None, '#fff6d0', r=4.5, emissive=1.0)

def crowd_front(S, lt, x0=-20, x1=20, z0=-8, z1=14, step=2.6, seed=5, anim='idle', yaw=0.0, **kw):
    pts = grid_pts(x0, x1, z0, z1, step, seed)
    draw_crowd(S, C, pts, lt, anim, seed, yawf=lambda i, x, z: yaw + random.Random(i).uniform(-.3, .3), **kw)

def hat_on(S, key, p, yaw=0): pass


# ===================== v3 overrides =====================
from world import house as _house, _m as _wm, V3 as _V3
def facade(S, cx, cz, w=6, h=8, color='#f7a8c4', rows=2, cols=3, glass='#8cc4f0', roof='#d95f4a', door=True):
    _house(S, cx, cz, w * .95, h, color, (0, 1), int(abs(cx) * 7 + h) % 97, depth=1.5)

def lane_fn(c1='#5b6270', c2='#565d6a'):
    a = hexc('#6a707c'); sw = hexc('#e6dccb'); w = hexc('#ffffff'); g = hexc('#8fd36a')
    def f(x, z):
        road = (z > -6) & (z < 6)
        col = np.where(road[:, None], a[None], sw[None]).astype(f32)
        h = ((np.sin(np.floor(x * 1.1) * 12.9 + np.floor(z * 1.1) * 78.2) * 43758.5) % 1)[:, None]
        col = col * (.95 + .07 * h)
        dash = road & (np.abs(z) < .15) & ((np.floor(x / 2.5) % 2) == 0)
        col[dash] = w
        curb = (np.abs(np.abs(z) - 6) < .25)
        col[curb] = hexc('#cfc6b6')
        far = (z < -9.5)
        col[far] = col[far] * .98
        return col.astype(f32)
    return f
