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
 'chaleo':   dict(skin='#c8946c', hair='#141210', top='#f0ece0', pants='#3a3a44', shoes='#1a1612', glasses=True, hairstyle='slick', beard=None, tuck=True, h=.95, w=1.04, jaw=1.04, belly=1.1, seed=201),
 'dietrich': dict(skin='#ecc4a4', hair='#4a3424', top='#2a3048', pants='#2a3048', shoes='#141418', glasses=False, hairstyle='wavy', beard='stubble', bcol='#5a4030', tie='#c8302a', tuck=True, h=1.04, w=1.0, jaw=1.06, seed=202),
 'trucker':  dict(skin='#b8825c', hair='#1a1410', top='#d86a2a', pants='#2a3a5a', shoes='#2a2018', glasses=False, hairstyle='spiky', detail='crew', beard='stubble', bcol='#1a1410', h=1.0, w=1.08, jaw=1.08, seed=203),
 'worker6':  dict(skin='#c48a62', hair='#201814', top='#3a6a8a', pants='#3a3428', shoes='#2a2018', glasses=False, hairstyle='curly', detail='crew', beard=None, h=.95, w=.98, jaw=.98, seed=204),
 'analyst1': dict(skin='#f0c8a8', hair='#c8a060', top='#5a5a62', pants='#2a2a30', shoes='#141418', glasses=True, hairstyle='long', beard=None, h=.94, w=.92, jaw=.92, seed=205),
 'analyst2': dict(skin='#e4b494', hair='#8a8a92', top='#3a2a30', pants='#22222a', shoes='#141418', glasses=True, hairstyle='slick', beard='full', bcol='#9a9aa2', tie='#2a4a8a', tuck=True, h=1.02, w=1.06, jaw=1.06, seed=206),
 'fan1':     dict(skin='#f0c6a0', hair='#e0b050', top='#2a5ad8', pants='#22223a', shoes='#e8e8ea', glasses=False, hairstyle='spiky', detail='hoodie', beard=None, h=.95, w=.96, jaw=.96, seed=207),
 'fan2':     dict(skin='#d9ac94', hair='#3a1e14', top='#d8303a', pants='#22223a', shoes='#e8e8ea', glasses=False, hairstyle='long', beard=None, h=.92, w=.9, jaw=.9, seed=208),
 # the founders: dark muted clothing, each with a distinct silhouette
 'chad':  dict(skin='#e2b293', hair='#a8743e', top='#34405e', pants='#1c1f2a', shoes='#2a2420', glasses=False, hairstyle='wavy', detail='hoodie', beard='stubble', bcol='#8a6040', h=1.0, w=1.0, jaw=1.06, seed=11),
 'steve': dict(skin='#e6c19b', hair='#141418', top='#4a2a36', pants='#1d1d24', shoes='#d8d8dc', glasses=False, hairstyle='spiky', detail='zip', beard=None, h=.97, w=.96, jaw=.96, seed=23),
 'jawed': dict(skin='#d9ac94', hair='#5e3a26', top='#1e2742', pants='#16181f', shoes='#1a1a20', glasses=True, hairstyle='curly', detail='crew', beard='goatee', bcol='#3a2418', h=.99, w=.98, jaw=1.0, seed=5),
 'ceo':   dict(skin='#eec5a2', hair='#9a9aa2', top='#24262e', pants='#24262e', shoes='#101014', glasses=True, hairstyle='slick', beard=None, tie='#c8282a', h=1.03, w=1.06, jaw=1.08, seed=41),
 'girl':  dict(skin='#f0c6a0', hair='#6a3418', top='#5a2a48', pants='#22223a', shoes='#e8e8ea', glasses=False, hairstyle='long', beard=None, h=.93, w=.9, jaw=.9, seed=3),
 'otto':  dict(skin='#e2b293', hair='#5a3a22', top='#8a4a30', pants='#1c1f2a', shoes='#2a2420', glasses='round', hairstyle='wavy', detail='hoodie', beard=None, hat='beanie', hatcol='#2f7a4e', pomcol='#d8782a', h=.84, w=.92, jaw=.92, seed=31),
 'mia':   dict(skin='#e8bf9c', hair='#2a1a18', top='#6a3a5a', pants='#22223a', shoes='#e8e8ea', glasses=False, hairstyle='long', beard=None, h=.86, w=.88, jaw=.9, seed=3),
 'lou':   dict(skin='#f0c6a0', hair='#c89a4a', top='#5a6a9a', pants='#4a3a6a', shoes='#d8d8dc', glasses=False, hairstyle='spiky', beard=None, h=.62, w=.8, jaw=.88, seed=14),
 'pepper': dict(skin='#eec5a2', hair='#a8a8b0', top='#7a3040', pants='#2a2a34', shoes='#14141a', glasses=True, hairstyle='wavy', beard=None, h=.98, w=1.04, jaw=1.0, seed=52),
 'bob':   dict(skin='#d8a888', hair='#8a8a92', top='#34405e', pants='#1c1f2a', shoes='#2a2420', glasses=False, hairstyle='slick', detail='crew', beard='full', bcol='#9a9aa2', h=1.04, w=1.08, jaw=1.08, seed=63),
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
        # v2: chunky faceted locks falling to the shoulders (they sway with P['hair'])
        for j, (x, z, L) in enumerate(((-1.0, -.12, .4), (1.0, -.12, .4), (-.95, -.35, .46), (.95, -.35, .46), (-.6, -.8, .5), (.6, -.8, .5), (-.2, -1.0, .52), (.2, -1.0, .52))):
            w = rng.uniform(.06, .075)
            tip = (rng.uniform(-.02, .02) + x * .02, -L, rng.uniform(-.02, .02))
            pts = [(sx_ * w, .05, sz_ * w * .7) for sx_ in (-1, 1) for sz_ in (-1, 1)] + [(sx_ * w * .8, -L * .55, sz_ * w * .55) for sx_ in (-1, 1) for sz_ in (-1, 1)] + [tip]
            out.append((V(x * HX * 1.02, -.02, z * HZ * .95 + .01), hull(pts), shade(base, rng.uniform(.85, 1.12))))
        # side-swept fringe
        for j, sx_ in enumerate((-.55, -.1, .35)):
            z, _ = front_z(hshp, sx_ * HX, HY * .62)
            sw = Rz(-.5 + .12 * j)
            shp = blob(rng, .07, 12, (1.6, .5, .7)); shp = Shape(shp.N @ sw.T, shp.d, shp.V @ sw.T)
            out.append((V(sx_ * HX + .03, HY * .62 + .03, z - .035), shp, shade(base, rng.uniform(1.0, 1.15))))
    _HAIR[nm] = out
    return out

_BEARD = {}
def beard_shape(nm, c, hpts):
    if nm in _BEARD: return _BEARD[nm]
    pts = [(x * 1.035, y * 1.02 - .003, z * 1.035 + .004) for x, y, z in hpts if y < -HY * .3 and z > -HZ * .25]
    pts += [(x * 1.0, -HY * .3, z * .98) for x, y, z in hpts if abs(y + HY * .12) < .03 and z > 0]
    _BEARD[nm] = hull(pts)
    return _BEARD[nm]

# ---- v1 helpers kept for compatibility (shots use PM._tbox)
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


# ------------------------------------------------------------------ the person  (v2: expressive)
# Characters v2: shaped faceted limbs (deltoid, bicep, elbow/knee blocks, cuffs), pelvis + belly + chest
# (torso can bend and twist), shrug, squash/stretch, lean, mitten hands with poses, bending shoes,
# big readable eyes with lids, two-part brows, many mouth shapes, cheeks/blush, `expr` presets,
# subtle per-facet colour variation (+ optional stripes/checks), hair secondary motion.
import sys as _sys

def _cur_t():
    m = _sys.modules.get('c2lib')
    try: return float(m.CUR_T[0])
    except Exception: return 0.0

# --- facet colour variation / patterns (flat per facet: still low-poly)
def _hash_n(n):
    h = np.sin(n[:, 0] * 12.9898 + n[:, 1] * 78.233 + n[:, 2] * 37.719) * 43758.5453
    return h - np.floor(h) - .5
def _tex_cloth(P, n, col, tp, shp):
    k = 1 + tp.get('jit', .07) * _hash_n(n)
    col = col * k[:, None]
    pat = tp.get('pat')
    if pat:
        c2 = tp['c2']; per = tp.get('per', .09)
        if pat == 'stripes':
            m = (np.floor(P[:, 1] / per) % 2) == 0
        else:
            m = ((np.floor(P[:, 1] / per) + np.floor((P[:, 0] + P[:, 2]) / per)) % 2) == 0
        col = np.where(m[:, None], c2[None] * k[:, None], col)
    return col.astype(f32)
def _tex_skin(P, n, col, tp, shp):
    hs = tp['hs']
    k = 1 + .045 * _hash_n(n)
    y = P[:, 1] / (HY * hs)
    k = k * (1 - .16 * np.clip((-y - .55) / .4, 0, 1) * np.clip(-n[:, 1] * 2 + .6, 0, 1))      # darker under the chin
    col = col * k[:, None]
    b = tp.get('blush', 0.0)
    if b > .01:
        for sx in (-1, 1):
            d = ((P[:, 0] - sx * .108 * hs) ** 2 + ((P[:, 1] + .075 * hs) * 1.3) ** 2) / (.05 * hs) ** 2
            w = np.clip(1.4 - d, 0, 1) * (P[:, 2] > 0) * b * .55
            col = col * (1 - w[:, None]) + r3.hexc('#e0606a')[None] * w[:, None]
    return col.astype(f32)
def MC(c, gl=.06, jit=.07, pat=None, c2=None, per=.09):
    if not jit and not pat: return M(c, gl)
    return _m(c, gl, 0., _tex_cloth, dict(jit=jit, pat=pat, c2=None if c2 is None else r3.hexc(c2), per=per))

# --- shapes (all cached)
_SH = {}
def _key(*a): return tuple(round(float(x), 4) if isinstance(x, (float, int, np.floating)) else x for x in a)
def _ring(w, d, y, k=.42):
    """chamfered octagon ring (half width w on x, half depth d on z) at height y"""
    return [(w, y, d * k), (w * k, y, d), (-w * k, y, d), (-w, y, d * k), (-w, y, -d * k), (-w * k, y, -d), (w * k, y, -d), (w, y, -d * k)]
def seg(w0, d0, w1, d1, L, bulge=1.0, bpos=.35, zb=0.0):
    """limb segment hanging from its joint (origin) down to y=-L: top ring w0/d0, bottom w1/d1, bulge ring"""
    key = _key('seg', w0, d0, w1, d1, L, bulge, bpos, zb)
    if key not in _SH:
        wm = (w0 + (w1 - w0) * bpos) * bulge; dm = (d0 + (d1 - d0) * bpos) * bulge
        P = _ring(w0 * .86, d0 * .86, .0) + _ring(w0, d0, -L * .08) + [(x, y, z + zb) for x, y, z in _ring(wm, dm, -L * bpos)] + _ring(w1, d1, -L * .97) + _ring(w1 * .8, d1 * .8, -L)
        _SH[key] = hull(P)
    return _SH[key]
def gem(r, sq=(1, 1, 1), n=0):
    """small faceted joint ball (octahedron-ish, 14 pts)"""
    key = _key('gem', r, *sq, n)
    if key not in _SH:
        P = []
        for i in range(6):
            a = i * math.pi / 3 + n * .3
            P.append((math.cos(a) * r * sq[0], 0, math.sin(a) * r * sq[2]))
        for i in range(4):
            a = i * math.pi / 2 + .4
            for yy in (-.62, .62): P.append((math.cos(a) * r * .62 * sq[0], yy * r * sq[1], math.sin(a) * r * .62 * sq[2]))
        P += [(0, r * sq[1], 0), (0, -r * sq[1], 0)]
        _SH[key] = hull(P)
    return _SH[key]
def flat(poly, th=.004):
    """thin flat plate from a 2D convex polygon (face features)"""
    key = ('flat',) + tuple(round(v, 4) for p in poly for v in p) + (round(th, 4),)
    if key not in _SH:
        _SH[key] = hull([(x, y, z) for x, y in poly for z in (-th, th)])
    if len(_SH) > 6000: _SH.clear()
    return _SH[key]
def blk(x0, x1, y0, y1, z0, z1, ch=0.0):
    """axis box from extents with optional chamfer on the 4 vertical edges"""
    key = _key('blk', x0, x1, y0, y1, z0, z1, ch)
    if key not in _SH:
        P = []
        for y in (y0, y1):
            for x, z in ((x0, z0), (x0, z1), (x1, z0), (x1, z1)):
                if ch:
                    P.append((x + (ch if x == x0 else -ch), y, z)); P.append((x, y, z + (ch if z == z0 else -ch)))
                else: P.append((x, y, z))
        _SH[key] = hull(P)
    return _SH[key]
def aim(d, up=(0, 0, 1)):
    """rotation whose -y axis points along d"""
    y = -np.asarray(d, f32); y /= np.linalg.norm(y) + 1e-9
    u = np.asarray(up, f32)
    if abs(float(u @ y)) > .95: u = V(1, 0, 0)
    x = np.cross(y, u); x /= np.linalg.norm(x) + 1e-9
    z = np.cross(x, y)
    return np.stack([x, y, z], 1).astype(f32)

# --- hands: (curl, index curl, thumb mode, spread)  thumb: 0 side, 1 out(open), 2 across(fist), 3 up(thumbs)
HANDS = {'relax': (.55, .55, 0., .0), 'open': (.05, .05, 1., 1.), 'fist': (1.9, 1.9, 2., 0.), 'point': (1.9, 0., 2., 0.),
         'thumbs': (1.9, 1.9, 3., 0.), 'grab': (1.15, 1.15, 0., 0.), 'flat': (0., 0., 0., 0.), 'claw': (.9, .9, 1., 1.)}
def hand_params(h):
    if h is None: return HANDS['relax']
    if isinstance(h, str): return HANDS.get(h, HANDS['relax'])
    return tuple(h)

def _hand(S, Wr, Rw, sx, hp, skin, sc, cuffcol=None):
    """mitten hand at wrist Wr, frame Rw (-y along the hand, +z thumb side, palm faces -sx*x)"""
    curl, icurl, tm, spread = hp
    s = sc * 1.32
    sk = M(skin, .07); skd = M(shade(skin, .9), .07)
    # palm
    S.rs.cvx(Wr, blk(-.036 * s, .036 * s, -.115 * s, -.01 * s, -.062 * s, .062 * s, .016 * s), sk, Rw)
    kn = Wr + Rw @ V(0, -.11 * s, 0)
    rcurl = lambda c: Rz(-sx * c)
    if abs(curl - icurl) < .05:
        n = 4 if spread > .3 else 1
        for j in range(n):
            zc = 0 if n == 1 else (.045 - .03 * j) * s
            hw = .06 * s if n == 1 else .0135 * s
            ln = .085 if n == 1 else (.08, .09, .086, .07)[j]
            Rf_ = Rw @ Rx(0 if n == 1 else (.18 - .12 * j) * spread) @ rcurl(curl)
            S.rs.cvx(kn + Rw @ V(0, 0, zc), blk(-.029 * s, .029 * s, -ln * s, .008 * s, -hw, hw, .006 * s), skd if j % 2 else sk, Rf_)
            if curl > 1.2:      # second phalanx folds back toward the palm
                tip = kn + Rw @ V(0, 0, zc) + Rf_ @ V(0, -.075 * s, 0)
                S.rs.cvx(tip, blk(-.029 * s, .029 * s, -.05 * s, .006 * s, -hw * .96, hw * .96, .008 * s), sk, Rf_ @ rcurl(1.2))
    else:
        # index separate from the 3 other fingers
        Ri = Rw @ rcurl(icurl)
        S.rs.cvx(kn + Rw @ V(0, 0, .042 * s), blk(-.027 * s, .027 * s, -.1 * s, .008 * s, -.019 * s, .019 * s, .008 * s), sk, Ri)
        Rr = Rw @ rcurl(curl)
        S.rs.cvx(kn + Rw @ V(0, 0, -.018 * s), blk(-.03 * s, .03 * s, -.075 * s, .008 * s, -.042 * s, .042 * s, .009 * s), skd, Rr)
        if curl > 1.2:
            tip = kn + Rw @ V(0, 0, -.018 * s) + Rr @ V(0, -.068 * s, 0)
            S.rs.cvx(tip, blk(-.028 * s, .028 * s, -.045 * s, .006 * s, -.04 * s, .04 * s, .008 * s), sk, Rr @ rcurl(1.2))
    # thumb
    base = Wr + Rw @ V(-sx * .012 * s, -.035 * s, .058 * s)
    if tm < 1: d = lerp_v(V(0, -1, .25), V(-sx * .2, -1, .9), tm)
    elif tm < 2: d = lerp_v(V(-sx * .2, -1, .9), V(-sx * 1.0, -.55, .35), tm - 1)
    else: d = lerp_v(V(-sx * 1.0, -.55, .35), V(0, -.05, 1.0), tm - 2)
    d = Rw @ (d / np.linalg.norm(d))
    S.rs.cvx(base, seg(.024 * s, .026 * s, .02 * s, .022 * s, .075 * s, 1.08, .3), sk, aim(d, Rw @ V(-sx, 0, 0)))
    if cuffcol:
        S.rs.cvx(Wr + Rw @ V(0, .012 * s, 0), blk(-.05 * s, .05 * s, -.02 * s, .02 * s, -.075 * s, .075 * s, .015 * s), MC(cuffcol, .05, .04), Rw)
def lerp_v(a, b, k): return a + (b - a) * min(max(k, 0), 1)

# --- shoe with bending toe
def _shoe(S, F, Rf, sc, wd, col, sole, toe=0.0, lace='#e8e6e0'):
    s = sc
    S.rs.cvx(F, blk(-.1 * s * wd, .1 * s * wd, -.085 * s, .03 * s, -.11 * s, .1 * s, .03 * s), MC(col, .22, .05), Rf)            # heel / quarter
    S.rs.cvx(F, blk(-.104 * s * wd, .104 * s * wd, -.105 * s, -.07 * s, -.12 * s, .1 * s, .03 * s), M(sole, .1), Rf)             # heel sole
    Rt = Rf @ Rx(-toe)
    B = F + Rf @ V(0, -.105 * s, .1 * s)
    S.rs.cvx(B, hull(np.array([(sx * .1 * wd, y, z) for sx in (-1, 1) for y, z in ((.035, 0), (.11, 0), (.06, .12), (.035, .15), (.0, .16)) ] + [(0, .085, .1)]) * s), MC(col, .22, .05), Rt)
    S.rs.cvx(B, blk(-.104 * s * wd, .104 * s * wd, 0, .036 * s, -.005 * s, .165 * s, .03 * s), M(sole, .1), Rt)
    for k in range(2):
        S.rs.cvx(B + Rt @ V(0, (.1 - k * .02) * s, (.015 + k * .035) * s), blk(-.055 * s, .055 * s, -.006 * s, .006 * s, -.007 * s, .007 * s), M(lace, .2), Rt @ Rx(.5))
    S.rs.cvx(F + Rf @ V(0, .03 * s, -.005 * s), blk(-.088 * s * wd, .088 * s * wd, -.012 * s, .012 * s, -.1 * s, .09 * s, .025 * s), M(shade(col, .7), .1), Rf)   # collar

# --- expressions
EXPR = {
 'neutral': dict(),
 'happy':   dict(smile=.9, brow=.25, cheek=1., mshape='auto'),
 'laugh':   dict(smile=1., brow=.45, eyes='happy', mshape='laugh', mouth=.85, cheek=1.),
 'sad':     dict(smile=-.85, brow=-.05, browtilt=1., lid=.35, look=(0, -.6), mshape='frown'),
 'angry':   dict(smile=-.5, brow=-.55, browtilt=-1., lid=.25, eyes='squint', mshape='grit'),
 'shock':   dict(brow=1., browtilt=.25, eyes='wide', mshape='O', mouth=.85),
 'smug':    dict(smile=.5, brow=0., browLR=(.45, -.15), lid=.45, mshape='smirk'),
 'scared':  dict(brow=.85, browtilt=1., eyes='wide', mshape='grit', mouth=.35, look=(.4, 0)),
 'think':   dict(brow=.1, browLR=(.5, -.25), look=(.65, .7), lid=.12, mshape='smirk', smile=.1),
 'sceptic': dict(browLR=(.65, -.4), lid=.3, eyes='squint', mshape='flat', smile=-.15, look=(-.3, 0)),
 'tired':   dict(lid=.6, brow=-.15, browtilt=.4, smile=-.2, look=(0, -.4)),
 'excited': dict(smile=1., brow=.9, eyes='wide', mshape='laugh', mouth=.7, cheek=1.),
 'nervous': dict(brow=.4, browtilt=.8, mshape='wavy', smile=-.1, look=(-.6, 0), blush=.6),
 'love':    dict(smile=.9, brow=.4, eyes='happy', blush=1., cheek=1.),
 'determined': dict(brow=-.35, browtilt=-.6, smile=.2, lid=.2, mshape='smirk'),
}

# --- body transform (squash / stretch / lean) applied to all prims of the person
def _xform(S, n0, origin, A):
    o = np.asarray(origin, f32)
    Ai = np.linalg.inv(A).astype(f32)
    pr = S.rs.prims
    for i in range(n0, len(pr)):
        p = pr[i]
        if p[0] != 'cvx': continue
        _, c, R, shp, m = p
        Aw = A @ R
        N2 = shp.N @ (np.linalg.inv(Aw).astype(f32))
        ln = np.linalg.norm(N2, axis=1)
        sh2 = Shape.__new__(Shape)
        sh2.N = (N2 / ln[:, None]).astype(f32); sh2.d = (shp.d / ln).astype(f32); sh2.V = (shp.V @ Aw.T).astype(f32)
        pr[i] = ('cvx', (o + A @ (c - o)).astype(f32), r3.I3, sh2, m)

def person(S, nm, pos, yaw=0.0, P=None, mouth=0.0, blink=0.0, look=None, smile=None, brow=None, eyes=None,
           expr=None, lid=None, browtilt=None, browLR=None, mshape=None, blush=None, cheek=None, t=None):
    """P: pose dict: armL/armR=(pitch, roll, elbow), legL/legR=(pitch, knee), head=(pitch,yaw,roll), torso=(pitch,roll), bob
    v2 optional keys: handL/handR ('relax','open','fist','point','thumbs','grab','flat','claw' or a 4-tuple), wristL/wristR=(pitch, twist),
    shrug (float, or (L,R)), twist (chest yaw vs hips), squash (+ squash / - stretch), lean=(fwd, side), footL/footR=(ankle, toe),
    hair=(sway_x, sway_y) secondary motion offset, grip (legacy: closes the hands).
    Face: expr preset (see EXPR) overridden by smile/brow/eyes/lid/browtilt/browLR/mshape/blush/cheek/look/mouth."""
    c = CAST[nm]; P = P or {}
    E = EXPR.get(expr, {}) if isinstance(expr, str) else (expr or {})
    def F_(v, k, d):
        return v if v is not None else E.get(k, d)
    smile = F_(smile, 'smile', 0.0); brow = F_(brow, 'brow', .7 if (eyes == 'wide' and not E) else 0.0); eyes = F_(eyes, 'eyes', 'normal'); look = F_(look, 'look', (0, 0))
    lid = F_(lid, 'lid', 0.0); browLR = F_(browLR, 'browLR', (0, 0)); mshape = F_(mshape, 'mshape', 'auto')
    blush = F_(blush, 'blush', 0.0); cheek = F_(cheek, 'cheek', max(0.0, smile) if smile > .5 else 0.0)
    if browtilt is None: browtilt = E.get('browtilt', brow * .9 if brow < 0 else .15)
    if 'mouth' in E and mouth < E['mouth']: mouth = max(mouth, E['mouth']) if mshape in ('O', 'laugh') else mouth
    t = _cur_t() if t is None else t
    n0 = len(S.rs.prims)
    sc = c.get('h', 1.0); wd = c.get('w', 1.0)
    Yw = Ry(yaw)
    O = V(*pos) + V(0, P.get('bob', 0.0), 0)
    def W(p): return O + Yw @ (V(*p) * sc)
    ink = '#14121a'
    top = c['top']; pants = c['pants']; trim = c.get('trim') or shade(top, .8)
    pat = c.get('pattern'); pc2 = c.get('pcol') or shade(top, 1.25)
    Mtop = MC(top, .06, .07, pat, pc2, c.get('pper', .085 * sc))
    Mtop_sl = MC(top, .06, .07, pat, pc2, c.get('pper', .085 * sc)) if pat else Mtop
    Mpants = MC(pants, .06, .06)
    # ---- legs
    hipy = 1.36
    for sx, key, fk in ((-1, 'legL', 'footL'), (1, 'legR', 'footR')):
        pit, kn = P.get(key, (0.0, 0.0))[:2]
        J = W((sx * .165 * wd, hipy, 0))
        R1 = Yw @ Rx(pit)
        S.rs.cvx(J, seg(.17 * sc * wd, .176 * sc, .132 * sc * wd, .14 * sc, .66 * sc, 1.07, .3, .012 * sc), Mpants, R1)
        K = J + R1 @ V(0, -.66 * sc, 0)
        S.rs.cvx(K + R1 @ V(0, .0, .015 * sc), gem(.138 * sc, (wd, .9, 1.0)), Mpants, R1 @ Rx(-kn * .5))
        R2 = R1 @ Rx(-kn)
        S.rs.cvx(K, seg(.13 * sc * wd, .138 * sc, .108 * sc * wd, .116 * sc, .58 * sc, 1.08, .28, -.014 * sc), Mpants, R2)
        A = K + R2 @ V(0, -.6 * sc, 0)
        S.rs.cvx(A + R2 @ V(0, .07 * sc, 0), seg(.12 * sc * wd, .126 * sc, .126 * sc * wd, .132 * sc, .085 * sc, 1.0), M(shade(pants, .82), .05), R2)   # hem
        fa, ft = P.get(fk, (0.0, 0.0))
        Rf = R2 @ Rx(fa)
        _shoe(S, A + Rf @ V(0, .0, .0), Rf, sc, wd, c['shoes'], c.get('sole', '#d8d4cc'), ft)
    # ---- pelvis / belly / chest
    tp, tr = P.get('torso', (0.0, 0.0))[:2]
    tw = P.get('twist', 0.0)
    Rp = Yw @ Rx(tp * .3) @ Rz(tr * .3)
    Rb = Yw @ Rx(tp * .68) @ Rz(tr * .68) @ Ry(tw * .5)
    Rt = Yw @ Rx(tp) @ Rz(tr) @ Ry(tw)
    hip = W((0, hipy, 0))
    key = ('pelvis', nm)
    if key not in _SH:
        _SH[key] = hull(np.array([(sx * x * wd, y, sz * z) for sx in (-1, 1) for sz in (-1, 1) for x, y, z in
                                  ((.31, -.14, .19), (.36, .02, .21), (.37, .2, .215))] + [(0, -.22, .05), (0, -.22, -.05), (0, .05, .235)]) * sc)
    S.rs.cvx(hip, _SH[key], Mpants, Rp)
    # pockets + fly + belt
    for sx in (-1, 1):
        S.rs.cvx(hip + Rp @ V(sx * .24 * sc * wd, .1 * sc, .2 * sc), blk(-.07 * sc, .07 * sc, -.006 * sc, .006 * sc, -.012 * sc, .012 * sc), M(shade(pants, .62), .05), Rp @ Ry(sx * .5) @ Rz(sx * .85))
        S.rs.cvx(hip + Rp @ V(sx * .17 * sc * wd, .05 * sc, -.2 * sc), blk(-.07 * sc, .07 * sc, -.08 * sc, .05 * sc, -.008 * sc, .008 * sc, .01 * sc), M(shade(pants, .85), .05), Rp)
    S.rs.cvx(hip + Rp @ V(0, .04 * sc, .222 * sc), blk(-.005 * sc, .005 * sc, -.12 * sc, .1 * sc, -.006 * sc, .006 * sc), M(shade(pants, .7), .05), Rp)
    wa = hip + Rp @ V(0, .2 * sc, 0)
    key = ('belly', nm)
    bel = c.get('belly', 1.0)
    det = c.get('detail')
    tuck = c.get('tuck', det not in ('hoodie', 'zip', 'crew'))
    yb0 = -.1 if tuck else -.17
    if key not in _SH:
        _SH[key] = hull(np.array([(sx * x * wd, y, z) for sx in (-1, 1) for x, y, z in
                                  ((.355 if tuck else .385, yb0, .2 if tuck else .225), (.355 if tuck else .385, yb0, -.2 if tuck else -.225), (.37, .14, .23 * bel), (.37, .14, -.21), (.385, .36, .24), (.385, .36, -.21), (.2, .2, .26 * bel))] + [(0, .15, .275 * bel), (0, -.1, .215)]) * sc)
        _SH[('chest', nm)] = hull(np.array([(sx * x * wd, y, z) for sx in (-1, 1) for x, y, z in
                                  ((.38, .05, .22), (.38, .05, -.21), (.43, .4, .24), (.44, .4, -.22), (.2, .5, .275), (.46, .6, .2), (.46, .6, -.2), (.39, .74, .17), (.39, .74, -.17), (.2, .8, .12), (.2, .8, -.12), (.25, .2, -.24))]) * sc)
    S.rs.cvx(wa, _SH[key], Mtop, Rb)
    # belt (over the shirt hem)
    if tuck:
        S.rs.cvx(hip + Rp @ V(0, .17 * sc, 0), seg(.382 * sc * wd, .232 * sc, .378 * sc * wd, .228 * sc, .06 * sc, 1.0), M(c.get('belt', '#241c18'), .2), Rp)
    else:
        S.rs.cvx(wa + Rb @ V(0, -.1 * sc, 0), seg(.392 * sc * wd, .232 * sc, .395 * sc * wd, .235 * sc, .075 * sc, 1.0), MC(shade(top, .8), .05, .05), Rb)
    if tuck:
        S.rs.cvx(hip + Rp @ V(0, .14 * sc, .232 * sc), blk(-.04 * sc, .04 * sc, -.028 * sc, .028 * sc, -.008 * sc, .008 * sc), M('#a8946a', .6), Rp)   # buckle
    chest = wa + Rb @ V(0, .3 * sc, 0) - Rt @ V(0, .3 * sc, 0)       # chest origin so that the chest pivots at the belly top
    S.rs.cvx(chest, _SH[('chest', nm)], Mtop, Rt)
    def Ch(p): return chest + Rt @ (V(*p) * sc)
    # fabric folds (thin darker planes) + side seams
    fold = M(shade(top, .78), .04)
    for sx in (-1, 1):
        S.rs.cvx(Ch((sx * .2 * wd, .12, .262 * bel)), blk(-.09 * sc, .09 * sc, -.006 * sc, .006 * sc, -.006 * sc, .006 * sc), fold, Rt @ Rz(sx * (.35 + .25 * tr * sx)) @ Rx(-.1))
        S.rs.cvx(Ch((sx * .3 * wd, -.02, .24 * bel)), blk(-.06 * sc, .06 * sc, -.005 * sc, .005 * sc, -.006 * sc, .006 * sc), fold, Rt @ Rz(sx * .6))
        S.rs.cvx(Ch((sx * .405 * wd, .3, 0)), blk(-.006 * sc, .006 * sc, -.28 * sc, .25 * sc, -.008 * sc, .008 * sc), fold, Rt @ Rz(-sx * .08))
    # ---- shoulders (shrug), traps
    sh = P.get('shrug', 0.0)
    shL, shR = (sh, sh) if not isinstance(sh, tuple) else sh
    # ---- clothing details on the chest (coordinates relative to the old hip: y - .2)
    def DT(p): return Ch((p[0], p[1] - .2, p[2]))
    if det == 'hoodie':
        S.rs.cvx(DT((0, .95, -.16)), hull(np.array([(sx * .3, y, z) for sx in (-1, 1) for y, z in ((.12, .02), (-.05, .06), (.05, -.12), (-.12, -.05))]) * sc), MC(shade(top, .9), .05), Rt)
        sw = P.get('hair', (0, 0))[0]
        for sx in (-1, 1):
            S.rs.pbox(DT((sx * .07, .74, .275)), V(.009, .11, .009) * sc, M('#d8d8dc', .2), Rt @ Rz(sx * .06 + sw * .6))
            S.rs.cvx(DT((sx * .07, .62, .28)), gem(.017 * sc), M('#d8d8dc', .2), Rt)
            S.rs.pbox(DT((sx * .07, .86, .262)), V(.016, .016, .006) * sc, M(shade(top, .6), .2), Rt)     # eyelets
        S.rs.cvx(DT((0, .3, .26)), blk(-.24 * sc, .24 * sc, -.11 * sc, .11 * sc, -.012 * sc, .012 * sc, .05 * sc), MC(shade(top, .86), .05), Rt)   # kangaroo pocket
        S.rs.cvx(DT((0, .41, .272)), blk(-.19 * sc, .19 * sc, -.006 * sc, .006 * sc, -.006 * sc, .006 * sc), M(shade(top, .7), .05), Rt)
    elif det == 'zip':
        S.rs.pbox(DT((0, .5, .278)), V(.009, .42, .006) * sc, M('#b8b8c0', .5), Rt)
        S.rs.pbox(DT((0, .9, .262)), V(.014, .032, .009) * sc, M('#d8d8e0', .5), Rt)
        for sx in (-1, 1):
            S.rs.cvx(DT((sx * .1, .96, .16)), hull(np.array([(0, .06, 0), (sx * .1, .02, -.03), (0, -.08, .03), (sx * .07, -.06, .0), (0, 0, .04)]) * sc), MC(shade(top, 1.15), .05), Rt)
            S.rs.cvx(DT((sx * .22, .55, .268)), blk(-.07 * sc, .07 * sc, -.005 * sc, .005 * sc, -.006 * sc, .006 * sc), M(shade(top, .7), .05), Rt @ Rz(sx * 1.2))   # chest pocket zips
    elif det == 'polo':
        S.rs.pbox(DT((0, .82, .27)), V(.036, .13, .006) * sc, M(shade(top, .86), .05), Rt)
        for k in range(2): S.rs.cvx(DT((0, .86 - k * .09, .278)), gem(.013 * sc), M('#d0d0d4', .3), Rt)
        for sx in (-1, 1):
            S.rs.cvx(DT((sx * .11, .97, .15)), hull(np.array([(0, .07, -.02), (sx * .14, .04, -.06), (sx * .02, -.08, .05), (sx * .12, -.05, .02), (0, 0, .05)]) * sc), MC(shade(top, 1.12), .05), Rt)
        S.rs.cvx(DT((.2 * wd, .58, .262)), blk(-.07 * sc, .07 * sc, -.08 * sc, .06 * sc, -.008 * sc, .008 * sc, .01 * sc), MC(shade(top, .9), .05), Rt)   # chest pocket
    elif det == 'crew':
        S.rs.cvx(DT((0, .5, .278)), blk(-.15 * sc, .15 * sc, -.15 * sc, .15 * sc, -.006 * sc, .006 * sc, .03 * sc), MC(shade(top, 1.12), .05), Rt)  # chest print
        S.rs.cvx(DT((0, .5, .284)), gem(.06 * sc, (1, 1, .1)), M(shade(top, .8), .1), Rt)
    if c.get('tie'):
        S.rs.cvx(DT((0, .82, .21)), hull([(-.11 * sc, .14 * sc, 0), (.11 * sc, .14 * sc, 0), (0, -.12 * sc, .02 * sc), (-.11 * sc, .14 * sc, .03 * sc), (.11 * sc, .14 * sc, .03 * sc)]), M('#f2f2f2', .2), Rt)
        sw = P.get('hair', (0, 0))[0]
        S.rs.cvx(DT((0, .55, .27)), hull(np.array([(-.04, .3, 0), (.04, .3, 0), (-.06, -.25, 0), (.06, -.25, 0), (0, -.32, 0), (0, 0, .025)]) * sc), MC(c['tie'], .3, .08), Rt @ Rx(-.06) @ Rz(sw * .5))
        S.rs.cvx(DT((0, .86, .27)), gem(.035 * sc, (1, .8, .6)), M(shade(c['tie'], .8), .3), Rt)    # knot
        for sx in (-1, 1):   # lapels
            S.rs.cvx(DT((sx * .13, .65, .245)), hull(np.array([(0, .25, 0), (sx * .1, .2, 0), (-sx * .06, -.25, 0), (sx * .05, -.25, 0), (0, 0, .02)]) * sc), MC(shade(top, 1.25), .1), Rt)
    # ---- arms
    hands = {}
    grip = P.get('grip', 0.0)
    sleeve = c.get('sleeves', 'long')
    for sx, key, hk, wk, shv in ((-1, 'armL', 'handL', 'wristL', shL), (1, 'armR', 'handR', 'wristR', shR)):
        a = P.get(key, (0.0, .08, .15))
        pit, rol, elb = a[0], a[1], a[2]
        shv = shv + .32 * cl(pit - 1.7, 0, 1.2)            # raising the arm high lifts the shoulder
        Jb = Ch((sx * .48 * wd, .6 + .1 * shv, 0))
        Rl = Rt @ Rx(-pit) @ Rz(sx * rol)
        # trapezius slope neck -> shoulder (moves with the shrug)
        n0_ = Ch((sx * .12, .78, -.01)); d_ = Jb + Rt @ V(0, .07 * sc, 0) - n0_
        S.rs.cvx(n0_, seg(.07 * sc, .14 * sc, .085 * sc, .16 * sc, float(np.linalg.norm(d_)), 1.0), Mtop, aim(d_, Rt @ V(0, 0, 1)))
        S.rs.cvx(Jb + Rl @ V(0, -.01 * sc, 0), gem(.162 * sc, (1.0, .92, 1.0), 1), Mtop_sl, Rt @ Rx(-pit * .5) @ Rz(sx * rol * .5))   # deltoid
        S.rs.cvx(Jb, seg(.146 * sc, .15 * sc, .118 * sc, .122 * sc, .48 * sc, 1.08, .35, .0), Mtop_sl, Rl)
        E = Jb + Rl @ V(0, -.48 * sc, 0)
        Rf = Rl @ Rx(-elb)
        S.rs.cvx(E, gem(.122 * sc, (1, .9, 1.05), 2), Mtop_sl, Rl @ Rx(-elb * .5))
        Wr = E + Rf @ V(0, -.44 * sc, 0)
        if sleeve == 'long':
            S.rs.cvx(E, seg(.118 * sc, .123 * sc, .094 * sc, .1 * sc, .41 * sc, 1.07, .3), Mtop_sl, Rf)
            S.rs.cvx(E + Rf @ V(0, -.37 * sc, 0), seg(.105 * sc, .11 * sc, .105 * sc, .11 * sc, .07 * sc, 1.0), M(trim, .05), Rf)   # cuff
            S.rs.cvx(E + Rf @ V(0, -.2 * sc, .1 * sc), blk(-.05 * sc, .05 * sc, -.005 * sc, .005 * sc, -.006 * sc, .006 * sc), fold, Rf @ Rz(sx * .5))
            S.rs.cvx(Wr + Rf @ V(0, .07 * sc, 0), seg(.072 * sc, .074 * sc, .07 * sc, .072 * sc, .09 * sc, 1.0), M(c['skin'], .07), Rf)  # wrist
        else:   # rolled sleeves: skin forearm + rolled band
            S.rs.cvx(E, seg(.1 * sc, .104 * sc, .075 * sc, .08 * sc, .44 * sc, 1.08, .3), M(c['skin'], .07), Rf)
            S.rs.cvx(E + Rf @ V(0, .02 * sc, 0), seg(.122 * sc, .128 * sc, .118 * sc, .124 * sc, .1 * sc, 1.04), MC(shade(top, .9), .05), Rf)
        wp, wt_ = P.get(wk, (0.0, 0.0))
        hv = P.get(hk)
        if hv is None:          # automatic hand shape from the arm (gestures read better with open hands)
            hv = 'open' if (pit > 1.0 and elb < 1.3) else ('relax' if pit < .6 else (.35, .35, .5, .5))
        hp_ = hand_params(hv)
        if grip: hp_ = (max(hp_[0], .5 + 1.4 * grip), max(hp_[1], .5 + 1.4 * grip), hp_[2], hp_[3])
        Rw = Rf @ Rx(wp) @ Ry(sx * wt_)
        _hand(S, Wr, Rw, sx, hp_, c['skin'], sc)
        hands[key] = (Wr + Rw @ V(0, -.13 * sc, .02 * sc), Rw)
    # ---- neck + collar
    hp, hy, hr = P.get('head', (0.0, 0.0, 0.0))[:3]
    Rh = Rt @ Ry(hy) @ Rx(hp) @ Rz(hr)
    Rn = Rt @ Ry(hy * .5) @ Rx(hp * .5) @ Rz(hr * .5)
    neck = chest + Rt @ V(0, .8 * sc, 0)
    S.rs.cvx(neck - Rt @ V(0, .05 * sc, 0), seg(.092 * sc, .09 * sc, .086 * sc, .083 * sc, .2 * sc, 1.0), M(shade(c['skin'], .9), .06), Rn @ Rx(math.pi))
    if not c.get('tie'):
        S.rs.cvx(neck + Rt @ V(0, .045 * sc, 0), seg(.135 * sc, .13 * sc, .155 * sc, .15 * sc, .07 * sc, 1.0), MC(trim, .05, .05), Rt)
    # ---- head
    hs = sc * 1.27
    hshp, hpts = head_shape(nm, seed=c['seed'], jaw=c.get('jaw', 1.0))
    hc = neck + Rh @ V(0, (.035 * sc + HY * .95 * hs), .02)
    key = ('head', nm, hs)
    if key not in _HC: _HC[key] = (hull(hpts * hs), hpts * hs)
    hshp_s = _HC[key][0]
    S.rs.cvx(hc, hshp_s, _m(c['skin'], .04, 0., _tex_skin, dict(hs=hs, blush=blush)), Rh)
    def Hd(p): return hc + Rh @ (V(*p) * hs)
    def onface(x, y, push=0.0):
        z, n = front_z(hshp, x, y)
        return V(x, y, z + push), n
    def feat(x, y, half, col, push=.004, gl=.15, Rl=None, sh=None):
        p, n = onface(x, y, push)
        B = basis_from_normal(n * V(1, .25, 1))
        if Rl is not None: B = B @ Rl
        if sh is not None and hs != 1.0: sh = Shape(sh.N, sh.d * hs, sh.V * hs)
        S.rs.cvx(Hd(p), sh if sh is not None else box_shape(V(*half) * hs), M(col, gl), Rh @ B)
    # ears
    for sx in (-1, 1):
        S.rs.cvx(Hd((sx * HX * .97, -.01, -.01)), hull(np.array([(0, .06, .02), (0, -.05, .03), (0, .05, -.04), (0, -.04, -.03), (sx * .035, .045, -.0), (sx * .03, -.03, 0)]) * hs), M(shade(c['skin'], .95), .04), Rh)
        S.rs.cvx(Hd((sx * HX * 1.0 + sx * .012, -.0, -.0)), hull(np.array([(0, .03, .01), (0, -.025, .015), (0, .025, -.02), (sx * .01, 0, 0)]) * hs), M(shade(c['skin'], .78), .04), Rh)
    # nose
    nz, _ = front_z(hshp, 0, -.02)
    S.rs.cvx(Hd((0, -.05, nz - .012)), hull(np.array([(0, .07, 0), (0, -.06, .05), (-.035, -.07, .005), (.035, -.07, .005), (0, -.075, .03), (-.015, .06, -.01), (.015, .06, -.01)]) * hs), M(shade(c['skin'], 1.02), .05), Rh)
    bd = c.get('beard')
    # cheeks (lift with the smile) + blush
    ck = max(cheek, 0.0)
    if ck > .05 and bd != 'full':
        for sx in (-1, 1):
            p, n = onface(sx * .105, -.065 + .012 * ck, -.004)
            S.rs.cvx(Hd(p), gem(.042, (1.25 * hs, .75 * hs, .35 * hs)), M(shade(c['skin'], 1.0 + .05 * ck) if not bd == 'full' else c['bcol'], .05), Rh @ basis_from_normal(n))
    # eyes
    op = cl(1 - blink)
    ey = .045
    lidv = cl(max(lid, 1 - op))
    if eyes == 'wide': eh = .041; ew = .047
    elif eyes == 'squint': eh = .022; ew = .046
    else: eh = .033; ew = .046
    lo = .45 if eyes == 'squint' else (.3 * max(0, smile - .4) + .15 * ck if eyes == 'normal' else 0.0)      # lower lid
    lidc = shade(c['skin'], .82)
    bt = browtilt
    bcol = shade(c['hair'], .7) if c['hairstyle'] != 'slick' else shade(c['hair'], .75)
    if c['hair'] in ('#a8a8b0', '#9a9aa2', '#8a8a92') or c.get('bcol') in ('#9a9aa2',): bcol = shade(c['hair'], .62)
    for sx, bl_ in ((-1, browLR[0]), (1, browLR[1])):
        ex = sx * .086
        bh = brow + bl_
        if eyes in ('happy', 'closed') or lidv > .93:
            if eyes == 'happy':
                for k in (-1, 1):
                    feat(ex + k * .02, ey + .003, (.024, .0065, .004), ink, .005, .2, Rz(-k * .5))
            else:
                feat(ex, ey - .006, (.042, .006, .004), ink, .005, .2, Rz(sx * .08))
                feat(ex, ey + .012, (.046, .02, .004), lidc, .003, .05)
        else:
            yt = ey + eh; yb = ey - eh
            yb2 = yb + lo * eh * 1.4
            ylid = yt - lidv * (yt - yb2)
            ylid = max(ylid, yb2 + .006)
            poly = [(ew, eh * .4), (ew * .62, eh), (-ew * .62, eh), (-ew, eh * .4), (-ew, -eh * .35), (-ew * .62, -eh), (ew * .62, -eh), (ew, -eh * .35)]
            feat(ex, ey, None, '#f6f3ec', .003, .3, sh=flat(poly, .004))
            # iris + pupil + highlight
            px = ex + look[0] * .017 * (1 if True else sx); py = ey - .003 + look[1] * .011
            ih = min(.026, eh * .92)
            feat(px, py, (.021, ih, .004), '#2e2018' if c.get('eyecol') is None else c['eyecol'], .006, .3)
            feat(px, py - .001, (.012, min(.015, ih * .7), .004), '#050408', .0075, .4)
            feat(px + .009, py + .009, (.0055, .0055, .004), '#ffffff', .009, .1)
            # upper lid (skin) from the top + lash line, tilted with the brows
            la = -sx * bt * .22
            if lidv > .02:
                hgt = (yt - ylid) / 2 + .004
                feat(ex, ylid + hgt, (ew * 1.05, hgt + .002, .004), lidc, .0105, .05, Rz(la))
            feat(ex, ylid + .002, (ew * 1.02, .0055, .004), ink, .0115, .2, Rz(la))
            if lo > .03:
                hb = (yb2 - yb) / 2 + .003
                feat(ex, yb + hb - .003, (ew * .95, hb, .004), shade(c['skin'], .95), .0105, .05)
        # brows: inner + outer chunk, height per side, tilt (+ sad / - angry)
        by = ey + .072 + bh * .02 - (.008 if eyes == 'squint' else 0)
        a = -sx * bt * .38
        bw = .05
        ti = bt * .008
        poly = [(-.054, -.01 - ti * .3), (-.056, .009 + ti), (-.012, .017 + ti * .4), (.03, .014), (.056, .002), (.054, -.009), (0, -.008)]
        poly = [(x * -sx, y) for x, y in poly]          # inner end (toward the nose) first
        feat(ex + sx * .002, by, None, bcol, .012, .1, Rz(a * .8), sh=flat(poly, .006))
    # mouth
    mo = cl(mouth)
    my = -.148
    bpush = {'full': .024, 'stubble': .014}.get(bd, 0.0)
    dark = '#3a0e14'; mcol = '#4a1a1e'; teeth = '#f2efe8'; tongue = '#c25560'
    def mf(poly, col, push, gl=.2):
        feat(0, my, None, col, push + bpush, gl, sh=flat(poly, .004))
    def bar(x, y, hw, hh, col, push, ang=0.0):
        feat(x, y, (hw, hh, .004), col, push + bpush, .2, Rz(ang))
    s_ = smile
    if mshape == 'auto':
        mshape = 'open' if mo > .06 else ('smile' if s_ > .2 else ('frown' if s_ < -.2 else 'flat'))
    elif mshape in ('frown', 'smile', 'flat', 'smirk', 'wavy') and mo > .12:
        mshape = 'open'
    if mshape in ('open', 'laugh'):
        if mshape == 'laugh': mo = max(mo, .6); s_ = max(s_, .8)
        vis = .5 + .5 * math.sin(t * 9.1 + mo * 6)        # cheap visemes: width breathes while talking
        w = .047 + .014 * mo + .012 * max(s_, 0) - .008 * vis * (mshape == 'open')
        h = .007 + .036 * mo * (1.1 if mshape == 'laugh' else 1)
        cy = .012 * s_
        if s_ >= 0:
            poly = [(-w, cy + .002), (-w * .55, h * .3 + .004), (w * .55, h * .3 + .004), (w, cy + .002), (w * .55, -h), (-w * .55, -h), (0, -h * 1.15)]
        else:
            poly = [(-w, cy - .004), (-w * .5, h * .8), (w * .5, h * .8), (w, cy - .004), (w * .5, -h * .45), (-w * .5, -h * .45)]
        poly = [(x, y + .003) for x, y in poly]
        mf(poly, dark, .004)
        top_y = max(p[1] for p in poly)
        if mo > .22:
            th = min(.011, h * .35)
            bar(0, my + top_y - th - .001, w * .62, th, teeth, .007)
        if mo > .45:
            bar(0, my - h * .65 + .003, w * .4, min(.01, h * .3), tongue, .0065)
        if s_ > .3:
            for sx in (-1, 1): bar(sx * (w + .004), my + cy + .008, .008, .004, dark, .005, sx * .7)    # dimples
    elif mshape == 'O':
        r = .02 + .012 * mo; h = .016 + .03 * mo
        poly = [(math.cos(a) * r, math.sin(a) * h) for a in np.linspace(0, 2 * math.pi, 9)[:-1]]
        mf(poly, '#2a0a10', .004)
        if mo > .5: bar(0, my - h * .55, r * .55, h * .22, tongue, .0065)
    elif mshape == 'grit':
        w = .046 + .006 * mo; h = .015 + .012 * mo
        mf([(-w, h), (w, h), (w * 1.05, 0), (w, -h), (-w, -h), (-w * 1.05, 0)], dark, .004)
        mf([(-w * .9, h * .72), (w * .9, h * .72), (w * .9, -h * .72), (-w * .9, -h * .72)], teeth, .0065)
        bar(0, my, w * .9, .0022, '#8a7e78', .008)
        for k in (-2, -1, 0, 1, 2): bar(k * w * .36, my, .0018, h * .7, '#9a8e88', .0085)
        if s_ < -.2:
            for sx in (-1, 1): bar(sx * (w + .006), my - .008, .009, .004, dark, .005, -sx * .7)
    elif mshape == 'smirk':
        w = .046
        side = 1 if s_ >= 0 else -1
        bar(-side * w * .25, my - .001, w * .7, .0058, mcol, .004)
        bar(side * w * .72, my + .009, w * .33, .0058, mcol, .004, side * .55)
        bar(side * (w * 1.02), my + .018, .007, .005, mcol, .005, side * .9)
    elif mshape == 'wavy':
        w = .044
        for k in range(4):
            bar(-w + w * (k + .5) / 2, my + (.004 if k % 2 else -.003), w / 4 + .002, .0055, mcol, .004, .5 if k % 2 == 0 else -.5)
    else:
        w = .046 + .012 * max(s_, 0)
        if mshape == 'smile' or (mshape == 'flat' and s_ > .2):
            k = max(s_, .3)
            bar(0, my - .002, w * .55, .0062, mcol, .004)
            for sx in (-1, 1): bar(sx * w * .8, my + .006 * k, w * .35, .0062, mcol, .004, sx * .6 * k)
            if k > .6:
                for sx in (-1, 1): bar(sx * (w * 1.12), my + .016, .007, .005, dark, .005, sx * 1.0)
        elif mshape == 'frown' or s_ < -.2:
            k = max(-s_, .3)
            bar(0, my + .004, w * .55, .006, mcol, .004)
            for sx in (-1, 1): bar(sx * w * .8, my - .004 * k, w * .33, .006, mcol, .004, -sx * .55 * k)
        else:
            bar(0, my, w, .0058, mcol, .004)
    # lower lip / chin crease (volume)
    if bd not in ('full', 'goatee'):
        feat(0, my - .038 - .02 * mo, (.026, .006, .004), shade(c['skin'], .86), .003, .05)
    # beard / moustache
    if bd == 'stubble':
        S.rs.cvx(hc, beard_shape(nm, c, hpts * hs), _m(shade(c['skin'], .8), .02, 0., _tex_cloth, dict(jit=.12)), Rh)
    elif bd == 'full':
        S.rs.cvx(hc, beard_shape(nm, c, hpts * hs), _m(c.get('bfill', '#8a5e48') if c.get('bcol') is None else shade(c['bcol'], 1.0), .02, 0., _tex_cloth, dict(jit=.16)), Rh)
        feat(0, -.108, (.07, .014, .008), shade(c['bcol'], .85), .006 + bpush, .05)
        for sx in (-1, 1): feat(sx * .068, -.13, (.012, .022, .008), shade(c['bcol'], .85), .006 + bpush, .05, Rz(sx * .3))
    elif bd == 'goatee':
        feat(0, -.112, (.045, .009, .006), c['bcol'], .006, .05)
        feat(0, -.19, (.022, .02, .007), c['bcol'], .006, .05)
        for sx in (-1, 1): feat(sx * .045, -.135, (.007, .02, .006), c['bcol'], .005, .05)
    # glasses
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
        fz = max(front_z(hshp, sx * .085, ey)[0] for sx in (-1, 1)) + .022
        for sx in (-1, 1):
            cx = sx * .088
            for (px, py, hx, hy_) in ((cx, ey + .054, .066, .012), (cx, ey - .048, .066, .012), (cx - .058, ey + .003, .011, .062), (cx + .058, ey + .003, .011, .062)):
                S.rs.pbox(Hd((px, py, fz)), V(hx, hy_, .012) * hs, g, Rh)
            S.rs.pbox(Hd((sx * HX * .98, ey + .035, fz * .35 - .02)), V(.008, .01, fz * .6) * hs, g, Rh)
            S.rs.pbox(Hd((cx + .03, ey + .03, fz + .006)), V(.012, .004, .002) * hs, M('#cfe6ff', .9, .2), Rh @ Rz(.6))   # lens glint
        S.rs.pbox(Hd((0, ey + .03, fz)), V(.03, .008, .01) * hs, g, Rh)
    # hair sway (secondary motion): explicit P['hair'] + a gentle idle drift
    hsw = P.get('hair', (0.0, 0.0))
    swx = hsw[0] + .012 * math.sin(t * 1.9 + c['seed']); swy = hsw[1] + .008 * math.sin(t * 2.7 + c['seed'] * .7)
    if c.get('hat') in ('toque', 'tophat'):
        ring0 = [(x, z) for (x, y, z) in hpts if abs(y - HY * .24) < .01]
        topy = max(y for (x, y, z) in hpts) * 1.1
        hcol = c.get('hatcol', '#f4f2ec')
        cap = [(x * 1.13, y * 1.13 + .02, z * 1.13) for (x, y, z) in hpts if y > HY * .2]
        S.rs.cvx(hc, hull(np.array(cap, f32) * hs), MC(hcol, .08, .05), Rh)
        if c['hat'] == 'toque':
            band = [(x * 1.0, yy, z * 1.0) for (x, z) in ring0 for yy in (topy - .05, topy + .32)]
            S.rs.cvx(hc, hull(np.array(band, f32) * hs), MC(hcol, .08, .05), Rh)
            for j, (ox, oz) in enumerate(((0, 0), (-.12, .02), (.12, .02), (0, -.1), (0, .1))):
                S.rs.cvx(hc + Rh @ (V(ox + swx * .5, topy + .42, oz) * hs), blob(random.Random(11 + j), .2 * hs, 12), M(hcol, .06), Rh)
        else:
            rim = [(x * 1.55, yy, z * 1.55) for (x, z) in ring0 for yy in (HY * .24 + .1, HY * .24 + .14)]
            S.rs.cvx(hc, hull(np.array(rim, f32) * hs), MC(hcol, .1, .1), Rh)
            crown = [(x * 1.02, yy, z * 1.02) for (x, z) in ring0 for yy in (HY * .24 + .12, topy + .38)]
            S.rs.cvx(hc, hull(np.array(crown, f32) * hs), MC(hcol, .1, .1), Rh)
            band = [(x * 1.04, yy, z * 1.04) for (x, z) in ring0 for yy in (HY * .24 + .14, HY * .24 + .24)]
            S.rs.cvx(hc, hull(np.array(band, f32) * hs), MC(c.get('bandcol', '#6a2a2a'), .1, .1), Rh)
    elif c.get('hat') in ('feathers', 'crown'):
        for p_, shp, col in hair_clumps(nm, c, hshp, hpts):
            if float(np.linalg.norm(p_)) > HY * 1.7: continue
            S.rs.cvx(hc + Rh @ (p_ * hs), shp if hs == 1.0 else Shape(shp.N, shp.d * hs, shp.V * hs), M(col, .05), Rh)
        ring0 = [(x, z) for (x, y, z) in hpts if abs(y - HY * .24) < .01]
        topy = max(y for (x, y, z) in hpts) * 1.08
        bcol = c.get('hatcol', '#e8b830')
        band = [(x * 1.1, yy, z * 1.1) for (x, z) in ring0 for yy in (topy - .2, topy - .04)]
        S.rs.cvx(hc, hull(np.array(band, f32) * hs), MC(bcol, .7, .05), Rh)
        if c['hat'] == 'feathers':
            fc = ('#2a9a6a', '#1e7a58', '#2a6ad8', '#c82a2a', '#e8b830')
            for j in range(9):
                a = -1.15 + j * .2875
                fp = V(math.sin(a) * .32, topy + .22 + math.cos(a) * .22, -.16 - .05 * math.cos(a))
                S.rs.pbox(hc + Rh @ (fp * hs), V(.05, .28, .015) * hs, M(fc[j % 5], .15), Rh @ Rz(-a) @ Rx(-.25))
            S.rs.ell(hc + Rh @ (V(0, topy - .12, HZ * 1.05) * hs), V(.06, .06, .03) * hs, M('#2ab8a8', .6, .2), Rh)
        else:
            for j in range(8):
                a = j * math.pi / 4
                S.rs.pbox(hc + Rh @ (V(math.sin(a) * HX * 1.05, topy + .06, math.cos(a) * HZ * 1.05) * hs), V(.035, .08, .012) * hs, MC(bcol, .7, .05), Rh @ Ry(a))
                if j % 2 == 0: S.rs.ell(hc + Rh @ (V(math.sin(a) * HX * 1.1, topy - .12, math.cos(a) * HZ * 1.1) * hs), V(.025, .025, .02) * hs, M(('#c82a2a', '#2a6ad8')[j // 2 % 2], .6, .3), Rh)
    elif c.get('hat'):
        ring0 = [(x, z) for (x, y, z) in hpts if abs(y - HY * .24) < .01]
        dome = [(x * 1.12, y * 1.12 + .02, z * 1.12) for (x, y, z) in hpts if y > .1]
        topy = max(y for (x, y, z) in hpts) * 1.12 + .05
        dome += [(0, topy, 0)]
        S.rs.cvx(hc, hull(np.array(dome, f32) * hs), MC(c['hatcol'], .06, .1), Rh)
        rim = [(x * 1.2, yy, z * 1.2) for (x, z) in ring0 for yy in (.135, .215)]
        S.rs.cvx(hc, hull(np.array(rim, f32) * hs), MC(shade(c['hatcol'], .78), .06, .1), Rh)
        S.rs.cvx(hc + Rh @ V(swx * 2, (topy + .09) * hs, swy), blob(random.Random(5), .11 * hs, 12), M(c['pomcol'], .06), Rh)
    else:
        for p, shp, col in hair_clumps(nm, c, hshp, hpts):
            if float(np.linalg.norm(p)) > HY * 1.7: continue      # stray fringe lock (front_z miss at the head edge)
            w = cl((HY * .7 - p[1]) / (HY * 1.6), 0, 1.3) + cl(abs(p[0]) / HX - .6, 0, 1) * .4
            off = V(swx * w, swy * w * .5 - abs(swx) * w * .15, -abs(swy) * w * .2)
            Rr = Rh @ Rz(-swx * w * 2.2) if w > .05 else Rh
            if hs != 1.0:
                shp = Shape(shp.N, shp.d * hs, shp.V * hs); pp = p * hs
            else: pp = p
            S.rs.cvx(hc + Rh @ (pp + off * hs), shp, M(col, .05), Rr)
    # ---- squash / stretch / lean around the feet
    sq = P.get('squash', 0.0); ln = P.get('lean', (0.0, 0.0))
    res = dict(head=hc, hand_r=hands['armR'][0], hand_l=hands['armL'][0], R_r=hands['armR'][1], R_l=hands['armL'][1], chest=Ch((0, .5, .25)))
    if abs(sq) > 1e-3 or abs(ln[0]) > 1e-3 or abs(ln[1]) > 1e-3:
        A = Yw @ Rx(ln[0]) @ Rz(-ln[1]) @ np.diag([1 + sq * .5, 1 - sq, 1 + sq * .5]).astype(f32) @ Yw.T
        org = O.copy()
        _xform(S, n0, org, A.astype(f32))
        for k in ('head', 'hand_r', 'hand_l', 'chest'): res[k] = org + A @ (res[k] - org)
        for k in ('R_r', 'R_l'):
            u, _, vt = np.linalg.svd(A @ res[k]); res[k] = (u @ vt).astype(f32)
    return res


# ---- Origin Story ep2 (LEGO) cast
CAST.update({
 'ole':      dict(skin='#e4b494', hair='#a08a6a', top='#5a4a36', pants='#2a2420', shoes='#3a2618', glasses=True, hairstyle='slick', detail='crew', beard='full', bcol='#9a8468', h=1.0, w=1.04, jaw=1.06, seed=71),
 'godtfred': dict(skin='#f0c8a4', hair='#6a4a2a', top='#4a5a7a', pants='#3a3028', shoes='#2a2018', glasses=False, hairstyle='wavy', beard=None, h=.7, w=.82, jaw=.86, seed=72),
 'karl':     dict(skin='#ecc09c', hair='#c09a5a', top='#7a3a34', pants='#2a2a3a', shoes='#2a2018', glasses=False, hairstyle='spiky', beard=None, h=.68, w=.8, jaw=.86, seed=73),
 'godtfred_adult': dict(skin='#ecc09c', hair='#2a1e16', top='#2e3448', pants='#22252e', shoes='#141418', glasses=False, hairstyle='slick', beard=None, tie='#8a2a2a', h=1.02, w=1.0, jaw=1.02, seed=74),
 'shop':     dict(skin='#dcae8e', hair='#5a5a60', top='#6a3a2a', pants='#2a2a30', shoes='#1a1a1e', glasses=True, hairstyle='slick', detail='polo', beard='stubble', bcol='#5a5a60', h=.98, w=1.1, jaw=1.08, seed=75),
 'kristine': dict(skin='#f0c8a8', hair='#8a5a32', top='#4a3a5a', pants='#2a2430', shoes='#2a1e1a', glasses=False, hairstyle='long', beard=None, h=.94, w=.9, jaw=.9, seed=76),
 'worker':   dict(skin='#d8a888', hair='#3a2a1e', top='#3a4a5a', pants='#2a2a30', shoes='#1e1a16', glasses=False, hairstyle='spiky', detail='crew', beard='stubble', bcol='#3a2a1e', h=.98, w=1.04, jaw=1.04, seed=77),
})



# ---- Origin Story ep3 (Coca-Cola) cast
CAST.update({
 'pemberton': dict(skin='#e8b898', hair='#b8b8be', top='#4a3a2a', pants='#2a2420', shoes='#1e1612', glasses=True, hairstyle='slick', detail='crew', beard='full', bcol='#c0c0c6', trim='#e8e0d0', tuck=True, h=1.0, w=1.04, jaw=1.06, belly=1.15, seed=81),
 'frank':     dict(skin='#ecc4a0', hair='#3a2618', top='#3a4258', pants='#2a2a34', shoes='#141418', glasses=False, hairstyle='wavy', beard='stubble', bcol='#3a2618', tie='#8a2a2a', tuck=True, h=.98, w=.94, jaw=.96, seed=82),
 'candler':   dict(skin='#e4b090', hair='#6a5a4a', top='#22252e', pants='#22252e', shoes='#101014', glasses=True, hairstyle='slick', beard=None, tie='#c8102e', tuck=True, h=1.03, w=1.08, jaw=1.1, belly=1.1, seed=83),
 'bottler1':  dict(skin='#e8bc9c', hair='#2a1c14', top='#4a3a2a', pants='#3a3028', shoes='#1a1410', glasses=False, hairstyle='slick', beard='full', bcol='#2a1c14', tie='#2a4a3a', tuck=True, pattern='checks', pcol='#5a4a36', h=1.0, w=1.04, jaw=1.04, seed=84),
 'bottler2':  dict(skin='#dca888', hair='#8a5a2a', top='#2e3448', pants='#2a2c36', shoes='#141418', glasses=True, hairstyle='wavy', beard='goatee', bcol='#8a5a2a', tie='#c8963a', tuck=True, h=.96, w=.96, jaw=.98, seed=85),
 'lady1890':  dict(skin='#f0c8a8', hair='#6a3a1e', top='#6a2a3a', pants='#4a2030', shoes='#2a1a1a', glasses=False, hairstyle='long', beard=None, trim='#f0e8e0', h=.94, w=.9, jaw=.9, seed=86),
 'kid1890':   dict(skin='#eec09c', hair='#c8964a', top='#3a5a7a', pants='#3a3028', shoes='#2a1a12', glasses=False, hairstyle='spiky', beard=None, pattern='stripes', pcol='#e8e0d0', h=.7, w=.82, jaw=.86, seed=87),
 'exec85':    dict(skin='#e8bc98', hair='#4a3020', top='#3a3e52', pants='#3a3e52', shoes='#141418', glasses=True, hairstyle='slick', beard=None, tie='#c8102e', tuck=True, h=1.02, w=1.06, jaw=1.06, seed=88),
 'fan85a':    dict(skin='#d8a07a', hair='#2a1a14', top='#c8402a', pants='#2a3a6a', shoes='#e8e8ea', glasses=False, hairstyle='curly', detail='crew', beard=None, h=.97, w=.98, jaw=.98, seed=89),
 'fan85b':    dict(skin='#f0c8a4', hair='#d8a84a', top='#2a8a8a', pants='#4a3a6a', shoes='#e8e8ea', glasses=False, hairstyle='long', detail='zip', beard=None, h=.93, w=.9, jaw=.9, seed=90),
 'protester': dict(skin='#c89070', hair='#3a2416', top='#6a7a2a', pants='#2a2a34', shoes='#3a2a1a', glasses=False, hairstyle='spiky', detail='hoodie', beard='stubble', bcol='#3a2416', h=1.0, w=1.02, jaw=1.02, seed=91),
})

# ---- Origin Story ep4 (McDonald's) cast
CAST.update({
 'dick':   dict(skin='#ecc09c', hair='#3a2a1e', top='#f2f0ea', pants='#2a2c36', shoes='#141418', glasses=True, hairstyle='slick', beard=None, tie='#c82022', tuck=True, trim='#ffffff', h=.99, w=.98, jaw=1.0, seed=101),
 'mac':    dict(skin='#e8b898', hair='#5a3a22', top='#f2f0ea', pants='#3a3a44', shoes='#1e1a16', glasses=False, hairstyle='wavy', beard=None, tuck=True, belt='#3a2a1e', trim='#ffffff', h=1.02, w=1.12, jaw=1.1, belly=1.22, seed=102),
 'ray':    dict(skin='#e8b898', hair='#8a8a92', top='#4a5066', pants='#4a5066', shoes='#101014', glasses=False, hairstyle='slick', beard=None, tie='#2a6ac8', tuck=True, h=1.0, w=1.04, jaw=1.08, belly=1.08, seed=103),
 'carhop': dict(skin='#f0c8a8', hair='#c8783a', top='#d8484a', pants='#2a2a3a', shoes='#f4f4f0', glasses=False, hairstyle='long', beard=None, trim='#ffffff', h=.93, w=.9, jaw=.9, seed=104),
 'cook1':  dict(skin='#d8a888', hair='#2a1e16', top='#f4f4f0', pants='#2a2c36', shoes='#141418', glasses=False, hairstyle='spiky', detail='crew', beard=None, h=.97, w=.98, jaw=.98, seed=105),
 'cook2':  dict(skin='#eec5a2', hair='#a8743e', top='#f4f4f0', pants='#2a2c36', shoes='#141418', glasses=False, hairstyle='wavy', detail='crew', beard='stubble', bcol='#8a6040', h=1.0, w=1.0, jaw=1.02, seed=106),
 'dad50':  dict(skin='#e4b494', hair='#4a3020', top='#3a5a8a', pants='#3a3028', shoes='#2a1a12', glasses=False, hairstyle='slick', beard=None, pattern='checks', pcol='#2a3a5a', h=1.0, w=1.02, jaw=1.04, seed=107),
 'kid50':  dict(skin='#f0c8a4', hair='#d8a84a', top='#c8402a', pants='#2a3a6a', shoes='#e8e8ea', glasses=False, hairstyle='spiky', beard=None, pattern='stripes', pcol='#f4f0e4', h=.68, w=.82, jaw=.86, seed=108),
 'mom50':  dict(skin='#ecc09c', hair='#2a1a14', top='#2a8a7a', pants='#4a3a5a', shoes='#2a1e1a', glasses=False, hairstyle='long', beard=None, trim='#f4f0e4', h=.94, w=.9, jaw=.9, seed=109),
})

# ---- Origin Story ep5 (Nutella) cast
CAST.update({
 'pietro':   dict(skin='#e8b898', hair='#2a1e16', top='#f4f0e4', pants='#4a4036', shoes='#2a1a12', glasses=False, hairstyle='slick', beard=None, tie='#8a3a2a', tuck=True, trim='#ffffff', pattern='stripes', pcol='#e8e0cc', h=1.0, w=1.06, jaw=1.06, belly=1.18, seed=111),
 'giovanni': dict(skin='#e4b494', hair='#3a2a1e', top='#3a4a6a', pants='#2a2a34', shoes='#1e1612', glasses=True, hairstyle='wavy', beard='stubble', bcol='#3a2a1e', tie='#c8963a', tuck=True, h=1.0, w=.98, jaw=1.0, seed=112),
 'michele':  dict(skin='#ecc09c', hair='#1e1612', top='#2e3a5a', pants='#22252e', shoes='#141418', glasses=False, hairstyle='slick', beard=None, tie='#d8282a', tuck=True, h=1.02, w=1.0, jaw=1.02, seed=113),
 'kidA':     dict(skin='#eec09c', hair='#4a3020', top='#c8802a', pants='#3a3a4a', shoes='#2a1e1a', glasses=False, hairstyle='spiky', beard=None, h=.68, w=.82, jaw=.86, seed=114),
 'kidB':     dict(skin='#f0c8a4', hair='#8a5a2a', top='#4a8a6a', pants='#3a3028', shoes='#2a1e1a', glasses=False, hairstyle='long', beard=None, h=.66, w=.8, jaw=.86, seed=115),
 'farmer':   dict(skin='#d8a080', hair='#8a8a92', top='#6a7a4a', pants='#4a4030', shoes='#2a1e12', glasses=False, hairstyle='wavy', beard='full', bcol='#8a8a92', h=.99, w=1.04, jaw=1.06, seed=116),
 'mom5':     dict(skin='#ecc09c', hair='#5a3a22', top='#c85a4a', pants='#3a3a4a', shoes='#2a1e1a', glasses=False, hairstyle='long', beard=None, h=.94, w=.9, jaw=.9, seed=117),
 'worker5':  dict(skin='#e0b090', hair='#3a2a1e', top='#f4f4f0', pants='#e8e4da', shoes='#e8e4da', glasses=False, hairstyle='spiky', detail='crew', beard=None, h=.98, w=1.0, jaw=1.0, seed=118),
})

# ---- Origin Story ep7 (Potato chips) cast
CAST.update({
 'george':   dict(skin='#8a5a3e', hair='#1a1410', top='#f4f2ec', pants='#3a3436', shoes='#1a1410', glasses=False, hairstyle='slick', detail='crew', beard='full', bcol='#1a1410', trim='#ffffff', tuck=True, hat='toque', hatcol='#f6f4ee', h=1.02, w=1.06, jaw=1.08, seed=121),
 'rich':     dict(skin='#f0c8a8', hair='#8a6a4a', top='#2a2a3a', pants='#2a2a34', shoes='#101014', glasses=True, hairstyle='slick', beard='goatee', bcol='#8a6a4a', tie='#8a2a3a', tuck=True, belly=1.25, hat='tophat', hatcol='#18181e', bandcol='#5a2a2a', h=1.0, w=1.08, jaw=1.04, seed=122),
 'waiter':   dict(skin='#e8b898', hair='#3a2a1e', top='#f4f2ec', pants='#1e1e24', shoes='#101014', glasses=False, hairstyle='slick', beard=None, tie='#1e1e24', tuck=True, h=.98, w=.94, jaw=.96, seed=123),
 'guestw':   dict(skin='#f0c8a8', hair='#6a3a1e', top='#5a3a6a', pants='#4a2a40', shoes='#2a1a1a', glasses=False, hairstyle='long', beard=None, trim='#f0e8e0', h=.94, w=.9, jaw=.9, seed=124),
 'historian':dict(skin='#e4b494', hair='#9a9aa0', top='#5a4a3a', pants='#2a2a30', shoes='#1e1612', glasses=True, hairstyle='wavy', detail='crew', beard='stubble', bcol='#9a9aa0', h=.98, w=1.0, jaw=1.0, seed=125),
 'grocer':   dict(skin='#e0ac8c', hair='#4a3020', top='#e8e4da', pants='#3a3a44', shoes='#1e1612', glasses=False, hairstyle='slick', beard=None, tie='#2a4a3a', tuck=True, belly=1.2, h=.98, w=1.08, jaw=1.06, seed=126),
 'laura':    dict(skin='#f0c8a8', hair='#4a2e1c', top='#3a4a6a', pants='#2a2a3a', shoes='#2a1a12', glasses=False, hairstyle='wavy', beard=None, trim='#f0ece0', h=.94, w=.92, jaw=.9, seed=127),
 'wk1':      dict(skin='#e8b898', hair='#c8964a', top='#6a8a7a', pants='#3a3a44', shoes='#2a1e1a', glasses=False, hairstyle='long', beard=None, trim='#f4f0e4', h=.93, w=.9, jaw=.9, seed=128),
 'wk2':      dict(skin='#c89070', hair='#1e1612', top='#8a4a4a', pants='#3a3028', shoes='#2a1e1a', glasses=False, hairstyle='curly', beard=None, trim='#f4f0e4', h=.92, w=.9, jaw=.9, seed=129),
 'herman':   dict(skin='#ecc09c', hair='#2a1e16', top='#4a4a5a', pants='#4a4a5a', shoes='#141418', glasses=False, hairstyle='slick', beard=None, tie='#c8963a', tuck=True, h=1.02, w=1.0, jaw=1.06, seed=130),
 'teen1':    dict(skin='#d8a07a', hair='#2a1a14', top='#e0a030', pants='#2a3a6a', shoes='#e8e8ea', glasses=False, hairstyle='curly', detail='hoodie', beard=None, h=.92, w=.94, jaw=.94, seed=131),
 'teen2':    dict(skin='#f0c8a4', hair='#d8a84a', top='#2a8a8a', pants='#4a3a6a', shoes='#e8e8ea', glasses=False, hairstyle='long', detail='zip', beard=None, h=.9, w=.9, jaw=.9, seed=132),
})

# ---- ep8 Google (01/12)
CAST.update({
 'larry':    dict(skin='#ecc4a4', hair='#3a2a1e', top='#3a5a8a', pants='#2a3040', shoes='#e8e8ea', glasses=False, hairstyle='spiky', detail='polo', beard=None, h=1.04, w=.96, jaw=1.02, seed=141),
 'sergey':   dict(skin='#f0caa8', hair='#2a1e16', top='#8a2a3a', pants='#3a3a48', shoes='#f0f0f2', glasses=False, hairstyle='curly', detail='hoodie', beard=None, h=.98, w=.96, jaw=.98, seed=142),
 'sean':     dict(skin='#e8b894', hair='#8a5a2a', top='#2a7a5a', pants='#2a3a6a', shoes='#3a2618', glasses=True, hairstyle='wavy', detail='crew', beard='stubble', bcol='#7a4a22', h=1.0, w=1.0, jaw=1.0, seed=143),
 'andy':     dict(skin='#e4b494', hair='#5a5a5e', top='#4a4a52', pants='#2a2a30', shoes='#141418', glasses=False, hairstyle='wavy', detail='zip', beard='stubble', bcol='#6a6a6e', h=1.02, w=1.04, jaw=1.06, seed=144),
 'exboss':   dict(skin='#f0c8a8', hair='#9a8a7a', top='#22283a', pants='#22283a', shoes='#101014', glasses=True, hairstyle='slick', beard=None, tie='#c8302a', tuck=True, belly=1.15, h=1.0, w=1.06, jaw=1.04, seed=145),
 'stud1':    dict(skin='#c89070', hair='#1a1410', top='#d8a030', pants='#2a3a6a', shoes='#e8e8ea', glasses=False, hairstyle='curly', detail='hoodie', h=.96, w=.94, jaw=.96, seed=146),
 'stud2':    dict(skin='#f0c8a4', hair='#c88a4a', top='#4a6a3a', pants='#3a3040', shoes='#e8e8ea', glasses=True, hairstyle='long', detail='zip', h=.94, w=.92, jaw=.92, seed=147),
})

# ---- ep9 Netflix (01/12)
CAST.update({
 'reed':     dict(skin='#eec6a6', hair='#2a2018', top='#2a3a5e', pants='#3a3a44', shoes='#2a2018', glasses=False, hairstyle='slick', detail='crew', beard=None, trim='#e8e4da', h=1.04, w=.94, jaw=1.04, seed=301),
 'marc':     dict(skin='#e6b896', hair='#3a2618', top='#8a3a2a', pants='#3a4a6a', shoes='#5a3a22', glasses=False, hairstyle='curly', pattern='checks', pcol='#4a2018', pper=.22, sleeves='rolled', beard='stubble', bcol='#3a2618', h=1.0, w=1.0, jaw=1.02, seed=302),
 'clerk':    dict(skin='#f0c8a4', hair='#d8b060', top='#2a4aa8', pants='#2a2a34', shoes='#e8e8ea', glasses=False, hairstyle='spiky', detail='polo', trim='#f4c430', beard=None, h=.92, w=.92, jaw=.94, seed=303),
 'antioco':  dict(skin='#e8b898', hair='#a8a8b0', top='#3a3e4a', pants='#3a3e4a', shoes='#101014', glasses=False, hairstyle='slick', beard=None, tie='#f4c430', tuck=True, belly=1.12, h=1.04, w=1.06, jaw=1.08, seed=304),
 'exec9':    dict(skin='#c8946c', hair='#1a1410', top='#1e2a4a', pants='#1e2a4a', shoes='#101014', glasses=True, hairstyle='slick', beard='goatee', bcol='#1a1410', tie='#2a5ad8', tuck=True, h=1.0, w=1.02, jaw=1.02, seed=305),
 'mailman':  dict(skin='#b8825c', hair='#1a1410', top='#4a6a9a', pants='#2a3a5a', shoes='#141418', glasses=False, hairstyle='spiky', detail='polo', trim='#c8302a', beard='full', bcol='#1a1410', h=1.0, w=1.06, jaw=1.06, belly=1.1, seed=306),
 'packer1':  dict(skin='#f0c8a8', hair='#8a3a1e', top='#c8302a', pants='#2a3040', shoes='#e8e8ea', glasses=True, hairstyle='long', detail='hoodie', beard=None, h=.92, w=.9, jaw=.9, seed=307),
 'packer2':  dict(skin='#9a6a48', hair='#141010', top='#3a7a5a', pants='#3a3a44', shoes='#2a2018', glasses=False, hairstyle='curly', detail='crew', beard='stubble', bcol='#141010', h=.98, w=1.0, jaw=1.0, seed=308),
 'mom9':     dict(skin='#e0a882', hair='#4a2a1a', top='#7a3a6a', pants='#2a2a3a', shoes='#e8e8ea', glasses=False, hairstyle='long', detail='zip', beard=None, h=.94, w=.9, jaw=.9, seed=309),
 'kid9':     dict(skin='#f0c6a0', hair='#c88a3a', top='#e8a020', pants='#2a4a8a', shoes='#d8302a', glasses=False, hairstyle='spiky', detail='hoodie', beard=None, h=.74, w=.86, jaw=.88, seed=310),
 'teen9':    dict(skin='#c08a66', hair='#2a1a14', top='#2a8aa8', pants='#2a2a34', shoes='#f0f0f2', glasses=True, hairstyle='curly', detail='hoodie', beard=None, h=.9, w=.9, jaw=.92, seed=311),
 'manager':  dict(skin='#f0caa8', hair='#a87a4a', top='#2a4aa8', pants='#2a2a34', shoes='#141418', glasses=True, hairstyle='long', detail='polo', trim='#f4c430', beard=None, h=.94, w=.92, jaw=.92, seed=312),
 'cust1':    dict(skin='#d8a47e', hair='#6a3a1a', top='#c84a3a', pants='#3a4a6a', shoes='#f0f0f2', glasses=False, hairstyle='long', detail='zip', beard=None, h=.95, w=.9, jaw=.9, seed=313),
 'cust2':    dict(skin='#8a5a3e', hair='#141010', top='#4a8a4a', pants='#2a2a34', shoes='#2a2018', glasses=True, hairstyle='slick', detail='crew', beard=None, h=1.0, w=.95, jaw=1.0, seed=314),
})

# ---- ep10 Chocolate (02/12)
CAST.update({
 'grinder':  dict(skin='#b87a52', hair='#141010', top='#e8dcc0', pants='#c8a878', shoes='#6a4a2e', glasses=False, hairstyle='long', beard=None, trim='#c83a2a', h=.92, w=.9, jaw=.9, seed=401),
 'trader':   dict(skin='#a86a44', hair='#141010', top='#d8c8a0', pants='#2a6a8a', shoes='#6a4a2e', glasses=False, hairstyle='slick', beard=None, trim='#c83a2a', h=1.0, w=1.0, jaw=1.04, seed=402),
 'buyer':    dict(skin='#b07450', hair='#1a1210', top='#2a8a7a', pants='#e8dcc0', shoes='#6a4a2e', glasses=False, hairstyle='curly', beard=None, trim='#e8b830', h=.98, w=1.02, jaw=1.0, seed=403),
 'monte':    dict(skin='#a86a44', hair='#141010', top='#2a7a6a', pants='#e8dcc0', shoes='#c8a040', glasses=False, hairstyle='slick', beard=None, trim='#e8b830', hat='feathers', hatcol='#e8b830', belly=1.1, h=1.06, w=1.06, jaw=1.06, seed=404),
 'conq':     dict(skin='#e8b898', hair='#3a2a1e', top='#8a8e98', pants='#6a2a2a', shoes='#2a1e14', glasses=False, hairstyle='wavy', beard='full', bcol='#3a2a1e', trim='#e8b830', tuck=True, h=1.02, w=1.04, jaw=1.06, seed=405),
 'king':     dict(skin='#f0c8a8', hair='#8a6a4a', top='#7a1a2a', pants='#2a1a2a', shoes='#1a1014', glasses=False, hairstyle='wavy', beard='goatee', bcol='#8a6a4a', trim='#f4f0e4', hat='crown', hatcol='#e8b830', belly=1.15, h=1.0, w=1.04, jaw=1.04, seed=406),
 'duchess':  dict(skin='#f4d0b4', hair='#3a2214', top='#2a3a7a', pants='#2a3a7a', shoes='#1a1014', glasses=False, hairstyle='long', beard=None, trim='#f4f0e4', h=.94, w=.9, jaw=.9, seed=407),
 'vanh':     dict(skin='#f0c8a8', hair='#c8a060', top='#3a3a44', pants='#2a2a30', shoes='#1a1410', glasses=False, hairstyle='wavy', beard='stubble', bcol='#a88040', tie='#f4f0e4', tuck=True, h=1.04, w=.96, jaw=1.04, seed=408),
 'fry':      dict(skin='#ecc4a4', hair='#6a6a70', top='#2a3a2a', pants='#2a2a30', shoes='#141010', glasses=True, hairstyle='slick', beard='full', bcol='#7a7a80', tie='#6a1a1a', tuck=True, hat='tophat', hatcol='#18181e', bandcol='#6a1a1a', belly=1.2, h=1.0, w=1.06, jaw=1.04, seed=409),
 'peter':    dict(skin='#f0c8a8', hair='#4a3020', top='#8e8678', pants='#3a3a44', shoes='#1a1410', glasses=False, hairstyle='slick', beard='full', bcol='#4a3020', sleeves='rolled', tuck=True, h=1.0, w=1.0, jaw=1.04, seed=410),
 'nestle':   dict(skin='#ecc4a4', hair='#8a8a90', top='#2a2a3a', pants='#2a2a34', shoes='#101014', glasses=False, hairstyle='slick', beard='full', bcol='#a8a8b0', tie='#2a4a8a', tuck=True, belly=1.15, h=.98, w=1.04, jaw=1.06, seed=411),
 'lindt':    dict(skin='#f0caa8', hair='#2a1e16', top='#4a3a2e', pants='#2a2a30', shoes='#141010', glasses=False, hairstyle='wavy', beard='stubble', bcol='#2a1e16', tie='#c8a040', tuck=True, h=1.04, w=.94, jaw=1.0, seed=412),
 'kidc1':    dict(skin='#d8a07a', hair='#2a1a14', top='#e0503a', pants='#2a3a6a', shoes='#e8e8ea', glasses=False, hairstyle='curly', beard=None, detail='hoodie', h=.8, w=.86, jaw=.88, seed=413),
 'kidc2':    dict(skin='#f0c8a4', hair='#d8a84a', top='#3a8ad8', pants='#4a3a6a', shoes='#e8e8ea', glasses=True, hairstyle='long', beard=None, detail='zip', h=.78, w=.84, jaw=.86, seed=414),
 'seller':   dict(skin='#e8b898', hair='#6a3a1e', top='#8a2a4a', pants='#2a2a34', shoes='#1a1410', glasses=False, hairstyle='wavy', beard=None, detail='polo', h=.98, w=.98, jaw=1.0, seed=415),
 'kofi':     dict(skin='#6a4028', hair='#141010', top='#e8a030', pants='#3a3a44', shoes='#2a1e14', glasses=False, hairstyle='curly', beard='stubble', bcol='#141010', detail='crew', pattern='stripes', pcol='#2a6a3a', h=1.02, w=1.0, jaw=1.04, seed=416),
 'ama':      dict(skin='#5e3824', hair='#141010', top='#c83a6a', pants='#e8b830', shoes='#2a1e14', glasses=False, hairstyle='long', beard=None, detail='crew', pattern='checks', pcol='#2a4a9a', h=.94, w=.92, jaw=.92, seed=417),
})
CAST.update({
 'caleb':    dict(skin='#f0c8a8', hair='#3a2618', top='#f0ece4', pants='#2a2a34', shoes='#141010', glasses=True, hairstyle='slick', beard='stubble', bcol='#3a2618', tie='#1a3a8a', tuck=True, trim='#1a4ab8', h=1.02, w=.98, jaw=1.02, seed=501),
 'lady1':    dict(skin='#f4d0b4', hair='#7a4a2a', top='#6a2a4a', pants='#6a2a4a', shoes='#1a1014', glasses=False, hairstyle='long', beard=None, trim='#f4f0e4', h=.94, w=.9, jaw=.9, seed=502),
 'gent1':    dict(skin='#e8b898', hair='#5a5a60', top='#3a3a2a', pants='#2a2a30', shoes='#141010', glasses=False, hairstyle='slick', beard='full', bcol='#6a6a70', tie='#8a1a1a', tuck=True, hat='tophat', hatcol='#18181e', bandcol='#3a3a44', belly=1.15, h=1.0, w=1.04, jaw=1.04, seed=503),
 'guth':     dict(skin='#ecc4a4', hair='#2a2018', top='#3a3e4a', pants='#3a3e4a', shoes='#101014', glasses=True, hairstyle='slick', beard=None, tie='#c8a040', tuck=True, belly=1.12, h=.98, w=1.04, jaw=1.06, seed=504),
 'cokeman':  dict(skin='#f0c8a8', hair='#6a6a70', top='#2a2a30', pants='#2a2a30', shoes='#101014', glasses=False, hairstyle='slick', beard=None, tie='#c8102e', tuck=True, h=1.04, w=1.0, jaw=1.08, seed=505),
 'kidn1':    dict(skin='#d8a07a', hair='#2a1a14', top='#c86a3a', pants='#3a4a6a', shoes='#2a1e14', glasses=False, hairstyle='curly', beard=None, detail='crew', pattern='stripes', pcol='#f4f0e4', h=.8, w=.86, jaw=.88, seed=506),
 'kidn2':    dict(skin='#f0c8a4', hair='#c8903a', top='#3a7a5a', pants='#5a4a3a', shoes='#2a1e14', glasses=False, hairstyle='wavy', beard=None, detail='crew', h=.78, w=.84, jaw=.86, seed=507),
 'host75':   dict(skin='#e8b898', hair='#5a3a1e', top='#1a3a8a', pants='#c8b89a', shoes='#3a2a1e', glasses=False, hairstyle='wavy', beard=None, detail='polo', trim='#d8202a', h=1.02, w=1.0, jaw=1.04, seed=508),
 'taster1':  dict(skin='#8a5a3a', hair='#141010', top='#d88a2a', pants='#4a3a2a', shoes='#2a1e14', glasses=False, hairstyle='curly', beard=None, detail='crew', h=1.0, w=1.0, jaw=1.0, seed=509),
 'taster2':  dict(skin='#f0c8a4', hair='#e0b050', top='#7a3a6a', pants='#2a3a5a', shoes='#e8e8ea', glasses=True, hairstyle='long', beard=None, detail='zip', h=.94, w=.92, jaw=.92, seed=510),
 'sovman':   dict(skin='#ecc4a4', hair='#8a7a6a', top='#4a5a3a', pants='#3a4a2e', shoes='#141010', glasses=False, hairstyle='slick', beard=None, trim='#c8a040', tuck=True, hat='beanie', hatcol='#4a5a3a', pomcol='#4a5a3a', belly=1.1, h=1.02, w=1.06, jaw=1.1, seed=511),
 'pepsiman': dict(skin='#e8b898', hair='#4a3a2e', top='#1a3a8a', pants='#2a2a30', shoes='#101014', glasses=True, hairstyle='slick', beard=None, tie='#d8202a', tuck=True, h=1.0, w=1.0, jaw=1.02, seed=512),
})
