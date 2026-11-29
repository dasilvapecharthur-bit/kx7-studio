"""Low-poly faceted people (reference: @buildwithmathias style). Built from convex faceted solids."""
import math, random
import numpy as np
import r3
from cvx import hull, box_shape, Shape
from gtalib import _m
f32 = np.float32
V = lambda *a: np.array(a, f32)
Rx, Ry, Rz = r3.Rx, r3.Ry, r3.Rz
def M(c, gl=.12, em=0.): return _m(c, gl, em)
def cl(x, a=0., b=1.): return min(max(x, a), b)

def shade(h, k):
    c = np.clip(r3.hexc(h) * k, 0, 1)
    return '#%02x%02x%02x' % tuple(int(x * 255) for x in c)

# ------------------------------------------------------------------ head geometry
# head local units: metres. half-width HX, half-height HY, half-depth HZ
HX, HY, HZ = .228, .255, .24
def _rings():
    # (y, rx, rz, z_offset) ; y in [-1, 1] of HY
    return [(-1.00, .38, .34, .30),    # chin
            (-.80, .64, .58, .17),     # jaw
            (-.48, .85, .80, .06),     # mouth / jaw corner
            (-.12, .93, .90, .02),     # cheekbones / nose
            (.24, .97, .94, 0.0),      # eyes / temples
            (.58, .91, .93, -.02),     # forehead
            (.86, .64, .72, -.04),     # crown
            ]
def head_points(seed=0, jaw=1.0, chin=1.0, jit=.025, seg=8):
    rng = random.Random(seed)
    P = []
    for i, (y, rx, rz, zo) in enumerate(_rings()):
        if y < -.3: rx *= jaw
        if y <= -1: rx *= chin
        off = (.5 if i % 2 else 0.0) * 2 * math.pi / seg
        for k in range(seg):
            a = off + k * 2 * math.pi / seg
            sx, cz = math.sin(a), math.cos(a)
            z = cz * rz
            if cz > 0: z *= .9          # flatter face
            x = sx * rx
            P.append((x * HX * (1 + rng.uniform(-jit, jit)), y * HY * (1 + rng.uniform(-jit, jit) * .5), (z + zo) * HZ * (1 + rng.uniform(-jit, jit))))
    P.append((0, HY * 1.0, -.03 * HZ))
    return np.array(P, f32)

_HC = {}
def head_shape(key, **kw):
    if key not in _HC:
        pts = head_points(**kw)
        _HC[key] = (hull(pts), pts)
    return _HC[key]

def front_z(shp, x, y):
    """z of the front surface of a convex shape at local (x, y) + facet normal"""
    best = 1e9; bn = None
    for n, d in zip(shp.N, shp.d):
        if n[2] > 1e-4:
            z = (d - n[0] * x - n[1] * y) / n[2]
            if z < best: best = z; bn = n
    return best, bn

def blob(rng, r, n=10, sq=(1, 1, 1)):
    """irregular low-poly lump (curl / leaf)"""
    pts = []
    a0 = rng.uniform(0, 6.3)
    for i in range(n):
        u = 1 - 2 * (i + .5) / n; a = a0 + i * 2.399963; s = math.sqrt(1 - u * u)
        rr = r * rng.uniform(.82, 1.06)
        pts.append((s * math.cos(a) * rr * sq[0], u * rr * sq[1], s * math.sin(a) * rr * sq[2]))
    return hull(pts)

def basis_from_normal(n):
    z = n / (np.linalg.norm(n) + 1e-9)
    x = np.cross(V(0, 1, 0), z); x /= np.linalg.norm(x) + 1e-9
    y = np.cross(z, x)
    return np.stack([x, y, z], 1).astype(f32)

def prism(w0, w1, h, d0, d1, ch=.0):
    """tapered box: bottom half-width w0 / depth d0, top w1 / d1, height h (centered), with chamfer ch"""
    P = []
    for y, w, d in ((-h / 2, w0, d0), (h / 2, w1, d1)):
        for sx in (-1, 1):
            for sz in (-1, 1):
                if ch:
                    P.append((sx * w, y, sz * (d - ch))); P.append((sx * (w - ch), y, sz * d))
                    P.append((sx * (w - ch * .5), y - np.sign(y) * ch * .6, sz * (d - ch * .2)))
                else:
                    P.append((sx * w, y, sz * d))
    return hull(P)

# ------------------------------------------------------------------ cast
CAST = {
 # the founders: dark muted clothing, each with a distinct silhouette
 'chad':  dict(skin='#e2b293', hair='#a8743e', top='#34405e', pants='#1c1f2a', shoes='#2a2420', glasses=False, hairstyle='wavy', detail='hoodie', beard='stubble', bcol='#8a6040', h=1.0, w=1.0, jaw=1.06, seed=11),
 'steve': dict(skin='#e6c19b', hair='#141418', top='#4a2a36', pants='#1d1d24', shoes='#d8d8dc', glasses=False, hairstyle='spiky', detail='zip', beard=None, h=.97, w=.96, jaw=.96, seed=23),
 'jawed': dict(skin='#d9ac94', hair='#5e3a26', top='#1e2742', pants='#16181f', shoes='#1a1a20', glasses=True, hairstyle='curly', detail='crew', beard='goatee', bcol='#3a2418', h=.99, w=.98, jaw=1.0, seed=5),
 'ceo':   dict(skin='#eec5a2', hair='#9a9aa2', top='#24262e', pants='#24262e', shoes='#101014', glasses=True, hairstyle='slick', beard=None, tie='#c8282a', h=1.03, w=1.06, jaw=1.08, seed=41),
 'girl':  dict(skin='#f0c6a0', hair='#6a3418', top='#5a2a48', pants='#22223a', shoes='#e8e8ea', glasses=False, hairstyle='long', beard=None, h=.93, w=.9, jaw=.9, seed=3),
 'otto':  dict(skin='#e2b293', hair='#5a3a22', top='#8a4a30', pants='#1c1f2a', shoes='#2a2420', glasses='round', hairstyle='wavy', detail='hoodie', beard=None, hat='beanie', hatcol='#2f7a4e', pomcol='#d8782a', coat='#e8dcc0', scarf='#b83a3a', mitt='#2f7a4e', boots='#3a2a22', h=.84, w=.92, jaw=.92, seed=31),
 'mia':   dict(skin='#e8bf9c', lash=True, coat='#e8dcc0', scarf='#e8e0d0', mitt='#d8d0c8', boots='#2a2024', hair='#2a1a18', top='#6a3a5a', pants='#22223a', shoes='#e8e8ea', glasses=False, hairstyle='long', beard=None, h=.86, w=.88, jaw=.9, seed=3),
 'lou':   dict(skin='#f0c6a0', lash=True, scarf='#e8c040', mitt='#d86a6a', boots='#6a3a3a', coat='#e8dcc0', hair='#c89a4a', top='#5a6a9a', pants='#4a3a6a', shoes='#d8d8dc', glasses=False, hairstyle='spiky', beard=None, h=.62, w=.8, jaw=.88, seed=14),
 'pepper': dict(skin='#eec5a2', coat='#d8c8a0', scarf='#3a6a4a', boots='#2a2024', mitt='#d8c8a0', hair='#a8a8b0', top='#7a3040', pants='#2a2a34', shoes='#14141a', glasses=True, hairstyle='wavy', beard=None, h=.98, w=1.04, jaw=1.0, seed=52),
 'bob':   dict(skin='#d8a888', coat='#c8b890', boots='#2a2024', mitt='#4a3a2a', hair='#8a8a92', top='#34405e', pants='#1c1f2a', shoes='#2a2420', glasses=False, hairstyle='slick', detail='crew', beard='full', bcol='#9a9aa2', h=1.04, w=1.08, jaw=1.08, seed=63),
 'arthur': dict(skin='#e9b99c', hair='#3b2618', top='#7b7d82', pants='#23252c', shoes='#1c1c20', glasses=False, hairstyle='curly', detail='polo', beard='full', bcol='#3b2618', h=1.0, w=1.02, jaw=1.04, seed=17),
 'kid':   dict(skin='#d7a07a', hair='#3a2416', top='#6a5a1a', pants='#2a3050', shoes='#a83a3a', glasses=False, hairstyle='spiky', beard=None, h=.78, w=.88, jaw=.9, seed=8),
}

_HAIR = {}
def hair_clumps(nm, c, hshp, hpts):
    """list of (local center, shape, colour) for the hair of character nm (cached)"""
    if nm in _HAIR: return _HAIR[nm]
    rng = random.Random(c['seed'] * 7 + 1)
    st = c['hairstyle']; base = c['hair']; out = []
    # hair cap: hull of upper/back head points pushed outward
    cap = []
    for p in hpts:
        x, y, z = p
        top = y > HY * (.30 if st != 'slick' else .38)
        back = z < -HZ * .15 and y > -HY * .45
        side = abs(x) > HX * .7 and y > HY * .05 and z < HZ * .25
        if top or back or side:
            k = 1.07 if st != 'slick' else 1.04
            cap.append((x * k, y * k + .012, z * k - .006))
    # fringe line so the cap reaches the forehead
    fy = {'curly': .7, 'wavy': .66, 'spiky': .7, 'slick': .7, 'long': .6}[st] * HY
    for sx in (-1, -.5, 0, .5, 1):
        z, _ = front_z(hshp, sx * HX * .75, fy)
        cap.append((sx * HX * .82, fy, z + .008))
    out.append((V(0, 0, 0), hull(cap), shade(base, .88)))
    def surf(dirn, push):
        d = np.asarray(dirn, f32); d /= np.linalg.norm(d)
        # distance to hull along d
        nd = hshp.N @ d; t = np.min(np.where(nd > 1e-6, hshp.d / np.maximum(nd, 1e-6), 1e9))
        return d * (t + push)
    if st == 'curly':
        n = 44
        for i in range(n):
            # fibonacci over the upper/back dome
            u = 1 - (i + .5) / n * 1.35
            if u < -.35: continue
            a = i * 2.399963
            s = math.sqrt(max(0, 1 - u * u))
            d = (math.cos(a) * s, u, math.sin(a) * s)
            if d[2] > .45 and d[1] < .5: continue          # keep the face / forehead clear
            if d[2] > .0 and d[1] < .2: continue
            if d[1] < -.05 and abs(d[0]) > .6: continue
            r = rng.uniform(.068, .105)
            p = surf(d, r * .45)
            p = p * V(1.04, 1.08, 1.0) + V(0, .025, 0)
            out.append((p, blob(rng, r, 14, (1.1, .78, 1)), shade(base, rng.uniform(.82, 1.25))))
        # fringe curls hanging on the forehead
        for sx in (-.8, -.4, .05, .45, .85):
            z, _ = front_z(hshp, sx * HX, fy)
            r = rng.uniform(.065, .08)
            out.append((V(sx * HX * 1.0, fy + .075 + rng.uniform(0, .02), z - .03), blob(rng, r, 14, (1, .85, .9)), shade(base, rng.uniform(.9, 1.2))))
    elif st == 'wavy':
        n = 34
        for i in range(n):
            u = 1 - (i + .5) / n * 1.3
            a = i * 2.399963; s = math.sqrt(max(0, 1 - u * u))
            d = (math.cos(a) * s, u, math.sin(a) * s)
            if d[2] > .4 and d[1] < .55: continue
            if d[2] > .0 and d[1] < .25: continue
            if d[1] < -.05 and abs(d[0]) > .6: continue
            r = rng.uniform(.07, .09)
            p = surf(d, r * .25) + V(0, .012, 0)
            sw = Ry(rng.uniform(-.3, .3)) @ Rz(-.3)
            shp = blob(rng, r, 12, (1.35, .6, 1.0)); shp = Shape(shp.N @ sw.T, shp.d, shp.V @ sw.T)
            out.append((p, shp, shade(base, rng.uniform(.88, 1.15))))
        # swept fringe: chunky locks going to the side
        for j, sx in enumerate((-.7, -.25, .2, .62)):
            z, _ = front_z(hshp, sx * HX, fy)
            sw = Rz(-.45 + .1 * j) @ Ry(.2)
            shp = blob(rng, .075, 12, (1.5, .55, .8)); shp = Shape(shp.N @ sw.T, shp.d, shp.V @ sw.T)
            out.append((V(sx * HX + .02, fy + .06 + .015 * j, z - .03), shp, shade(base, rng.uniform(1.0, 1.2))))
    elif st == 'spiky':
        n = 40
        for i in range(n):
            u = 1 - (i + .5) / n * 1.25
            a = i * 2.399963; s = math.sqrt(max(0, 1 - u * u))
            d = (math.cos(a) * s, u, math.sin(a) * s)
            if d[2] > .4 and d[1] < .6: continue
            if d[2] > .0 and d[1] < .25: continue
            if d[1] < -.05 and abs(d[0]) > .6: continue
            p = surf(d, -.005)
            L = rng.uniform(.06, .085)
            dd = np.asarray(d, f32) * .6 + V(0, .5, .12); dd /= np.linalg.norm(dd)
            tip = dd * L
            br = .05
            pts = [(br * math.cos(k * 2.1 + i), rng.uniform(-.015, .0), br * math.sin(k * 2.1 + i)) for k in range(3)] + [tuple(tip), (0, -.03, 0)]
            out.append((p, hull(pts), shade(base, rng.uniform(.9, 1.6))))
        for j, sx in enumerate((-.6, -.2, .2, .6)):
            z, _ = front_z(hshp, sx * HX, fy)
            out.append((V(sx * HX, fy + .04, z - .02), hull([(-.05, 0, -.03), (.05, 0, -.03), (0, 0, .03), (sx * .03, -.06, .03), (0, .04, 0)]), shade(base, 1.3)))
    elif st == 'slick':
        out.append((V(0, .03, -.01), hull([(p[0] * 1.09, p[1] * 1.05 + .01, p[2] * 1.08) for p in hpts if p[1] > HY * .5]), shade(base, 1.0)))
    elif st == 'long':
        for i in range(18):
            u = 1 - (i + .5) / 18 * 1.3
            a = i * 2.399963; s = math.sqrt(max(0, 1 - u * u))
            d = (math.cos(a) * s, u, math.sin(a) * s)
            if d[2] > .35 and d[1] < .5: continue
            r = rng.uniform(.07, .09)
            out.append((surf(d, r * .2), blob(rng, r, 9), shade(base, rng.uniform(.9, 1.15))))
        out.append((V(0, -.22, -.13), hull([(x * .2, y * .25, z * .07) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]), base))
    _HAIR[nm] = out
    return out

_BEARD = {}
def beard_shape(nm, c, hpts):
    if nm in _BEARD: return _BEARD[nm]
    pts = [(x * 1.035, y * 1.02 - .003, z * 1.035 + .004) for x, y, z in hpts if y < -HY * .3 and z > -HZ * .25]
    pts += [(x * 1.0, -HY * .3, z * .98) for x, y, z in hpts if abs(y + HY * .12) < .03 and z > 0]
    _BEARD[nm] = hull(pts)
    return _BEARD[nm]

# ------------------------------------------------------------------ the person
def _limb(S, J, R, L, hw, hd, col, taper=1.0, gl=.08):
    c = J + R @ V(0, -L / 2, 0)
    S.rs.cvx(c, _tbox(hw, hd, L / 2, taper), M(col, gl), R)
    return J + R @ V(0, -L, 0)
_TB = {}
def _tbox(hw, hd, hl, taper):
    key = (round(float(hw), 4), round(float(hd), 4), round(float(hl), 4), round(taper, 3))
    if key not in _TB:
        P = []
        for y, k in ((hl, 1.0), (-hl, taper)):
            ch = min(hw, hd) * .28 * k
            for sx in (-1, 1):
                for sz in (-1, 1):
                    P.append((sx * hw * k, y, sz * (hd * k - ch))); P.append((sx * (hw * k - ch), y, sz * hd * k))
        _TB[key] = hull(P)
    return _TB[key]

def person(S, nm, pos, yaw=0.0, P=None, mouth=0.0, blink=0.0, look=(0, 0), smile=0.0, brow=0.0, eyes='normal'):
    """P: pose dict: armL/armR=(pitch, roll, elbow), legL/legR=(pitch, knee), head=(pitch,yaw,roll), torso=(pitch,roll), bob"""
    c = CAST[nm]; P = P or {}
    sc = c.get('h', 1.0); wd = c.get('w', 1.0)
    Yw = Ry(yaw)
    O = V(*pos) + V(0, P.get('bob', 0.0), 0)
    def W(p): return O + Yw @ (V(*p) * sc)
    ink = '#14121a'
    # ---- legs
    hipy = 1.36
    for sx, key in ((-1, 'legL'), (1, 'legR')):
        pit, kn = P.get(key, (0.0, 0.0))
        J = W((sx * .16 * wd, hipy, 0))
        R1 = Yw @ Rx(pit)
        K = _limb(S, J, R1, .66 * sc, .125 * sc * wd, .14 * sc, c['pants'], .9)
        R2 = R1 @ Rx(-kn)
        F = _limb(S, K, R2, .6 * sc, .11 * sc * wd, .12 * sc, c['pants'], .88)
        Rf = Yw @ Rx(pit - kn)
        S.rs.cvx(F + Rf @ V(0, -.03 * sc, .06 * sc), _tbox(.1 * sc * wd, .17 * sc, .045 * sc, 1.0), M(c['shoes'], .25), Rf)
        if c.get('boots'):
            S.rs.cvx(F + Rf @ V(0, .1 * sc, 0), _tbox(.13 * sc * wd, .14 * sc, .06 * sc, 1.0), M(c['boots'], .2), Rf)
            S.rs.cvx(F + Rf @ V(0, .17 * sc, 0), _tbox(.135 * sc * wd, .145 * sc, .025 * sc, 1.0), M(shade(c['boots'], 1.6), .2), Rf)
        S.rs.cvx(F + Rf @ V(0, -.085 * sc, .065 * sc), _tbox(.108 * sc * wd, .18 * sc, .014 * sc, 1.0), M(c.get('sole', '#d8d4cc'), .1), Rf)
    # ---- torso (boxy sweater, wide shoulders)
    tp, tr = P.get('torso', (0.0, 0.0))
    Rt = Yw @ Rx(tp) @ Rz(tr)
    hip = W((0, hipy, 0))
    TH = 1.0 * sc
    key = ('torso', nm)
    if key not in _TB:
        s_, w_ = sc, wd
        _TB[key] = hull([(x * w_ * s_, y * s_, z * s_) for x, y, z in
                         [(sx * .36, 0, sz * .2) for sx in (-1, 1) for sz in (-1, 1)] +
                         [(sx * .4, .45, sz * .23) for sx in (-1, 1) for sz in (-1, 1)] +
                         [(sx * .47, .86, sz * .22) for sx in (-1, 1) for sz in (-1, 1)] +
                         [(sx * .4, 1.0, sz * .19) for sx in (-1, 1) for sz in (-1, 1)] +
                         [(0, .9, .25), (0, .4, .26)]])
    S.rs.cvx(hip, _TB[key], M(c['top'], .06), Rt)
    # belt line / sweater hem
    S.rs.cvx(hip + Rt @ V(0, .02 * sc, 0), _tbox(.37 * sc * wd, .21 * sc, .04 * sc, 1.0), M(shade(c['top'], .8), .06), Rt)
    S.rs.cvx(hip + Rt @ V(0, .0, .205 * sc), _tbox(.035 * sc, .006 * sc, .025 * sc, 1.0), M('#9a8a6a', .6), Rt)   # buckle
    det = c.get('detail')
    if det == 'hoodie':
        S.rs.cvx(hip + Rt @ V(0, .95 * sc, -.16 * sc), hull(np.array([(sx * .3, y, z) for sx in (-1, 1) for y, z in ((.12, .02), (-.05, .06), (.05, -.12), (-.12, -.05))]) * sc), M(shade(c['top'], .9), .05), Rt)
        for sx in (-1, 1):
            S.rs.pbox(hip + Rt @ V(sx * .07 * sc, .74 * sc, .25 * sc), V(.008, .11, .008) * sc, M('#d8d8dc', .2), Rt @ Rz(sx * .06))
            S.rs.pbox(hip + Rt @ V(sx * .07 * sc, .62 * sc, .255 * sc), V(.014, .016, .012) * sc, M('#d8d8dc', .2), Rt)
        S.rs.pbox(hip + Rt @ V(0, .3 * sc, .238 * sc), V(.24, .11, .01) * sc, M(shade(c['top'], .85), .05), Rt)   # kangaroo pocket
    elif det == 'zip':
        S.rs.pbox(hip + Rt @ V(0, .5 * sc, .25 * sc), V(.008, .42, .006) * sc, M('#b8b8c0', .5), Rt)
        S.rs.pbox(hip + Rt @ V(0, .9 * sc, .235 * sc), V(.012, .03, .008) * sc, M('#d8d8e0', .5), Rt)
        for sx in (-1, 1):   # jacket collar flaps
            S.rs.cvx(hip + Rt @ V(sx * .1 * sc, .96 * sc, .16 * sc), hull(np.array([(0, .06, 0), (sx * .1, .02, -.03), (0, -.08, .03), (sx * .07, -.06, .0), (0, 0, .04)]) * sc), M(shade(c['top'], 1.15), .05), Rt)
    elif det == 'polo':
        S.rs.pbox(hip + Rt @ V(0, .82 * sc, .245 * sc), V(.035, .13, .006) * sc, M(shade(c['top'], .88), .05), Rt)
        for k in range(2): S.rs.pbox(hip + Rt @ V(0, (.86 - k * .09) * sc, .253 * sc), V(.012, .012, .006) * sc, M('#d0d0d4', .3), Rt)
        for sx in (-1, 1):
            S.rs.cvx(hip + Rt @ V(sx * .11 * sc, .97 * sc, .15 * sc), hull(np.array([(0, .07, -.02), (sx * .14, .04, -.06), (sx * .02, -.08, .05), (sx * .12, -.05, .02), (0, 0, .05)]) * sc), M(shade(c['top'], 1.12), .05), Rt)
    elif det == 'crew':
        S.rs.pbox(hip + Rt @ V(0, .5 * sc, .255 * sc), V(.15, .15, .006) * sc, M(shade(c['top'], 1.1), .05), Rt @ Rz(.0))  # chest print
    if c.get('tie'):
        S.rs.cvx(hip + Rt @ V(0, .82 * sc, .2 * sc), hull([(-.11, .14, 0), (.11, .14, 0), (0, -.12, .02), (-.11, .14, .03), (.11, .14, .03)]), M('#f2f2f2', .2), Rt)
        S.rs.cvx(hip + Rt @ V(0, .55 * sc, .245 * sc), hull([(-.04, .3, 0), (.04, .3, 0), (-.06, -.25, 0), (.06, -.25, 0), (0, -.32, 0), (0, 0, .025)]), M(c['tie'], .3), Rt @ Rx(-.06))
        for sx in (-1, 1):   # lapels
            S.rs.cvx(hip + Rt @ V(sx * .13 * sc, .65 * sc, .225 * sc), hull([(0, .25, 0), (sx * .1, .2, 0), (-sx * .06, -.25, 0), (sx * .05, -.25, 0), (0, 0, .02)]), M(shade(c['top'], 1.25), .1), Rt)
    # ---- arms (sleeves + boxy skin hands)
    hands = {}
    for sx, key in ((-1, 'armL'), (1, 'armR')):
        a = P.get(key, (0.0, .08, .15))
        pit, rol, elb = a[0], a[1], a[2]
        J = hip + Rt @ V(sx * .5 * sc * wd, .86 * sc, 0)
        Rl = Rt @ Rx(-pit) @ Rz(sx * rol)
        E = _limb(S, J, Rl, .5 * sc, .105 * sc, .115 * sc, c['top'], .92, .05)
        Rf = Rl @ Rx(-elb)
        Wr = _limb(S, E, Rf, .46 * sc, .095 * sc, .1 * sc, c['top'], .85, .05)
        hands[key] = (Wr + Rf @ V(0, -.13 * sc, .02 * sc), Rf)
        # hand: palm block + thumb
        HCOL = c.get('mitt', c['skin'])
        S.rs.cvx(Wr + Rf @ V(0, -.075 * sc, .0), _tbox(.058 * sc * (1.25 if c.get('mitt') else 1), .085 * sc * (1.25 if c.get('mitt') else 1), .075 * sc * (1.2 if c.get('mitt') else 1), .95), M(HCOL, .08), Rf)
        S.rs.cvx(Wr + Rf @ V(0, -.18 * sc, .012 * sc), _tbox(.05 * sc, .075 * sc, .04 * sc, .85), M(shade(HCOL, .93), .08), Rf @ Rx(.25 + .35 * P.get('grip', 0.0)))
        S.rs.pbox(Wr + Rf @ V(0, -.005 * sc, 0), V(.075, .02, .1) * sc, M(shade(c['top'], .8), .05), Rf)   # cuff
        S.rs.cvx(Wr + Rf @ V(0, -.06 * sc, .08 * sc), _tbox(.03 * sc, .03 * sc, .05 * sc, .8), M(HCOL, .08), Rf @ Rx(.5))
    # ---- neck + collar
    hp, hy, hr = P.get('head', (0.0, 0.0, 0.0))
    Rh = Rt @ Ry(hy) @ Rx(hp) @ Rz(hr)
    neck = hip + Rt @ V(0, 1.0 * sc, 0)
    S.rs.cvx(neck + Rt @ V(0, .05 * sc, 0), _tbox(.085 * sc, .085 * sc, .09 * sc, 1.05), M(c['skin'], .06), Rt)
    if not c.get('tie'):
        S.rs.cvx(neck + Rt @ V(0, .02 * sc, 0), _tbox(.13 * sc, .13 * sc, .045 * sc, 1.08), M(shade(c['top'], .85), .05), Rt)
    if c.get('coat'):
        for yy in (.22, .46, .7):
            S.rs.pbox(hip + Rt @ V(0, yy * sc, .232 * sc), V(.028, .028, .014) * sc, M(c['coat'], .5), Rt)
        for sx in (-1, 1):
            S.rs.pbox(hip + Rt @ V(sx * .2 * sc, .2 * sc, .228 * sc), V(.1, .06, .012) * sc, M(shade(c['top'], .72), .1), Rt)
        S.rs.pbox(hip + Rt @ V(0, .06 * sc, .215 * sc), V(.36, .035, .02) * sc, M(shade(c['top'], .6), .1), Rt)
    if c.get('scarf'):
        S.rs.cvx(neck + Rt @ V(0, .0, .01), _tbox(.23 * sc, .2 * sc, .085 * sc, 1.12), M(c['scarf'], .1), Rt)
        S.rs.cvx(neck + Rt @ V(0, .09 * sc, .01), _tbox(.21 * sc, .19 * sc, .022 * sc, 1.0), M(shade(c['scarf'], 1.7), .1), Rt)
        S.rs.pbox(neck + Rt @ V(.12 * sc, -.3 * sc, .24 * sc), V(.07, .34, .02) * sc, M(c['scarf'], .1), Rt)
        S.rs.pbox(neck + Rt @ V(.12 * sc, -.62 * sc, .24 * sc), V(.07, .03, .022) * sc, M(shade(c['scarf'], 1.7), .1), Rt)
    # ---- head
    hs = sc * 1.27
    hshp, hpts = head_shape(nm, seed=c['seed'], jaw=c.get('jaw', 1.0))
    hc = neck + Rh @ V(0, (.035 * sc + HY * .95 * hs), .02)
    if hs != 1.0:
        key = ('head', nm, hs)
        if key not in _HC: _HC[key] = (hull(hpts * hs), hpts * hs)
        hshp_s = _HC[key][0]
    else: hshp_s = hshp
    S.rs.cvx(hc, hshp_s, M(c['skin'], .04), Rh)
    def Hd(p): return hc + Rh @ (V(*p) * hs)
    def onface(x, y, push=0.0):
        z, n = front_z(hshp, x, y)
        return V(x, y, z + push), n
    def feat(x, y, half, col, push=.004, gl=.15, Rl=None, sh=None):
        p, n = onface(x, y, push)
        B = basis_from_normal(n * V(1, .25, 1))
        if Rl is not None: B = B @ Rl
        S.rs.cvx(Hd(p), sh if sh is not None else box_shape(V(*half) * hs), M(col, gl), Rh @ B)
    # ears
    for sx in (-1, 1):
        S.rs.cvx(Hd((sx * HX * .97, -.01, -.01)), hull([(0, .06, .02), (0, -.05, .03), (0, .05, -.04), (0, -.04, -.03), (sx * .035, .045, -.0), (sx * .03, -.03, 0)]) if hs == 1 else hull(np.array([(0, .06, .02), (0, -.05, .03), (0, .05, -.04), (0, -.04, -.03), (sx * .035, .045, -.0), (sx * .03, -.03, 0)]) * hs), M(shade(c['skin'], .95), .04), Rh)
    # nose: faceted wedge
    nz, _ = front_z(hshp, 0, -.02)
    S.rs.cvx(Hd((0, -.05, nz - .012)), hull(np.array([(0, .07, 0), (0, -.06, .05), (-.035, -.07, .005), (.035, -.07, .005), (0, -.075, .03), (-.015, .06, -.01), (.015, .06, -.01)]) * hs), M(shade(c['skin'], 1.02), .05), Rh)
    # eyes: white sclera blocks with dark pupils (like the reference)
    op = cl(1 - blink)
    ey = .045
    for sx in (-1, 1):
        ex = sx * .085
        wide = eyes == 'wide'
        eh = (.026 if not wide else .034) * max(op, .08)
        feat(ex, ey, (.039, eh * 1.1, .004), '#f4f1ea', .003, .25)
        if op > .3:
            feat(ex + look[0] * .012, ey - .002 + look[1] * .006, (.016, min(eh, .02) * .95, .004), ink, .007, .4)
        # brows: thick dark bars
        bcol = shade(c['hair'], .7) if c['hairstyle'] != 'slick' else shade(c['hair'], .75)
        feat(sx * .088, ey + .07 + brow * .015, (.052, .011, .006), bcol, .006, .1, Rz(-sx * (.06 + brow * .18)))
    if c.get('rosy', True):
        for sx in (-1, 1): feat(sx * .1, -.055, (.032, .02, .003), shade('#e08070', 1.0) if c['skin'] < '#f0' else '#e08878', .003, .1)
    if c.get('lash'):
        for sx in (-1, 1): feat(sx * .085, ey + .04, (.045, .005, .005), '#2a1a1a', .008, .1, Rz(-sx * .15))
    # mouth
    mo = cl(mouth)
    mcol = '#4a1a1e'
    shock = eyes == 'wide' and mo > .3
    if shock:          # round 'O'
        feat(0, -.15, (.026, .012 + .028 * mo, .004), '#2a0a10', .004, .2)
    elif mo > .06:
        feat(0, -.145, (.04 + .012 * mo, .006 + .028 * mo, .004), '#3a0e14', .004, .2)
        if mo > .3: feat(0, -.145 + .028 * mo - .002, (.032 + .008 * mo, .0055, .004), '#eeeeee', .006, .3)
        if mo > .5: feat(0, -.145 - .028 * mo + .004, (.02, .004, .004), '#c0505a', .006, .2)
        if smile > .3:
            for sx in (-1, 1): feat(sx * (.046 + .012 * mo), -.135, (.008, .008, .004), '#3a0e14', .004, .2, Rz(sx * .6))
    else:
        w = .04 + .012 * smile
        if smile > .2:
            feat(0, -.15, (w * .62, .006, .004), mcol, .004, .2)
            for sx in (-1, 1): feat(sx * w * .82, -.144, (w * .32, .0055, .004), mcol, .004, .2, Rz(sx * .55 * smile))
        elif smile < -.2:
            feat(0, -.142, (w * .6, .0055, .004), mcol, .004, .2)
            for sx in (-1, 1): feat(sx * w * .8, -.148, (w * .3, .0055, .004), mcol, .004, .2, Rz(-sx * .5))
        else:
            feat(0, -.145, (w, .0055, .004), mcol, .004, .2)
    # upper eyelids (skin) when half-closed / tired
    if .15 < blink < .85 or brow < -.4:
        for sx in (-1, 1): feat(sx * .085, .058, (.04, .012, .006), shade(c['skin'], .9), .006, .05)
    # beard / moustache
    bd = c.get('beard')
    if bd == 'stubble':
        S.rs.cvx(hc, beard_shape(nm, c, hpts * hs), M(shade(c['skin'], .8), .02), Rh)
    elif bd == 'full':
        S.rs.cvx(hc, beard_shape(nm, c, hpts * hs), M('#8a5e48', .02), Rh)
        feat(0, -.108, (.07, .014, .008), c['bcol'], .006, .05)
    elif bd == 'goatee':
        feat(0, -.112, (.045, .009, .006), c['bcol'], .006, .05)                       # moustache
        feat(0, -.19, (.022, .02, .007), c['bcol'], .006, .05)                          # soul patch / goatee
        for sx in (-1, 1): feat(sx * .045, -.135, (.007, .02, .006), c['bcol'], .005, .05)
    # glasses: thick black rectangular frames
    if c.get('glasses') == 'round':
        g = M('#121216', .55)
        fz = max(front_z(hshp, sx * .085, ey)[0] for sx in (-1, 1)) + .022
        for sx in (-1, 1):
            cx = sx * .088
            for a in range(10):
                ang = a * 2 * math.pi / 10
                S.rs.pbox(Hd((cx + math.cos(ang) * .06, ey + .003 + math.sin(ang) * .06, fz)), V(.026, .012, .012) * hs, g, Rh @ Rz(ang + math.pi / 2))
            S.rs.pbox(Hd((sx * HX * .98, ey + .035, fz * .35 - .02)), V(.008, .01, fz * .6) * hs, g, Rh)
        S.rs.pbox(Hd((0, ey + .03, fz)), V(.03, .008, .01) * hs, g, Rh)
    elif c.get('glasses'):
        g = M('#121216', .55)
        _, nn = front_z(hshp, 0, ey)
        fz = max(front_z(hshp, sx * .085, ey)[0] for sx in (-1, 1)) + .022
        for sx in (-1, 1):
            cx = sx * .088
            for (px, py, hx, hy) in ((cx, ey + .052, .066, .012), (cx, ey - .046, .066, .012), (cx - .058, ey + .003, .011, .06), (cx + .058, ey + .003, .011, .06)):
                S.rs.pbox(Hd((px, py, fz)), V(hx, hy, .012) * hs, g, Rh)
            S.rs.pbox(Hd((sx * HX * .98, ey + .035, fz * .35 - .02)), V(.008, .01, fz * .6) * hs, g, Rh)   # temple arm
        S.rs.pbox(Hd((0, ey + .03, fz)), V(.03, .008, .01) * hs, g, Rh)
    # hat (beanie): faceted dome + folded rim + pompom
    if c.get('hat'):
        ring0 = [(x, z) for (x, y, z) in hpts if abs(y - HY * .24) < .01]
        dome = [(x * 1.12, y * 1.12 + .02, z * 1.12) for (x, y, z) in hpts if y > .1]
        top = max(y for (x, y, z) in hpts) * 1.12 + .05
        dome += [(0, top, 0)]
        S.rs.cvx(hc, hull(np.array(dome, f32) * hs), M(c['hatcol'], .06), Rh)
        rim = [(x * 1.2, yy, z * 1.2) for (x, z) in ring0 for yy in (.135, .215)]
        S.rs.cvx(hc, hull(np.array(rim, f32) * hs), M(shade(c['hatcol'], .78), .06), Rh)
        S.rs.cvx(hc + Rh @ V(0, (top + .09) * hs, 0), blob(random.Random(5), .11 * hs, 12), M(c['pomcol'], .06), Rh)
    for p, shp, col in (hair_clumps(nm, c, hshp, hpts) if not c.get('hat') else hair_clumps(nm, c, hshp, hpts)[:0]):
        if hs != 1.0:
            shp = Shape(shp.N, shp.d * hs, shp.V * hs); p = p * hs
        S.rs.cvx(hc + Rh @ p, shp, M(col, .05), Rh)
    return dict(head=hc, hand_r=hands['armR'][0], hand_l=hands['armL'][0], R_r=hands['armR'][1], R_l=hands['armL'][1])
