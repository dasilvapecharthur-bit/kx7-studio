"""Cartoon renderer v3: analytic ray-cast primitives + deferred shading.
Primitives: rounded box ('box'), ellipsoid ('ell'), capsule ('cap').
Ground plane with procedural material. Shadow map from sun (PCF), SSAO, sky,
bloom, depth of field, colour grade."""
import numpy as np, math, cv2
f32 = np.float32

def hexc(h):
    if not isinstance(h, str): return np.asarray(h, f32)
    h = h.lstrip('#'); return np.array([int(h[i:i + 2], 16) / 255. for i in (0, 2, 4)], f32)

def norm(v):
    v = np.asarray(v, f32); return v / (np.linalg.norm(v) + 1e-9)

def Rx(a):
    c, s = math.cos(a), math.sin(a); return np.array([[1, 0, 0], [0, c, -s], [0, s, c]], f32)
def Ry(a):
    c, s = math.cos(a), math.sin(a); return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]], f32)
def Rz(a):
    c, s = math.cos(a), math.sin(a); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]], f32)
I3 = np.eye(3, dtype=f32)
V = lambda *a: np.array(a, f32)

# ------------------------------------------------------------------ material
class Mat:
    __slots__ = ('col', 'gloss', 'emis', 'tex', 'sss', 'tp')
    def __init__(s, col, gloss=.15, emis=0., tex=None, sss=0., tp=None):
        s.col = hexc(col); s.gloss = gloss; s.emis = emis; s.tex = tex; s.sss = sss; s.tp = tp or {}

# ------------------------------------------------------------------ cameras
class PCam:
    def __init__(s, pos, target, fov=45, W=720, H=1280, roll=0.):
        s.pos = np.asarray(pos, f32); s.W, s.H = W, H
        f = norm(np.asarray(target, f32) - s.pos)
        r = norm(np.cross(f, [0, 1, 0])); u = np.cross(r, f)
        if roll:
            c, sn = math.cos(roll), math.sin(roll); r, u = r * c + u * sn, -r * sn + u * c
        s.f, s.r, s.u = f, r, u
        s.t = math.tan(math.radians(fov) / 2); s.asp = W / H
        ys, xs = np.mgrid[0:H, 0:W].astype(f32)
        uu = ((xs + .5) / W * 2 - 1) * s.t * s.asp; vv = (1 - (ys + .5) / H * 2) * s.t
        D = f[None, None] + uu[..., None] * r[None, None] + vv[..., None] * u[None, None]
        D /= np.linalg.norm(D, axis=2, keepdims=True)
        s.D = D.astype(f32); s.ortho = False
        s.Dp = [np.ascontiguousarray(s.D[..., i]) for i in range(3)]
    def proj(s, P):
        d = P - s.pos; z = d @ s.f
        zz = np.maximum(z, 1e-3)
        x = (d @ s.r) / (zz * s.t * s.asp); y = (d @ s.u) / (zz * s.t)
        return (x + 1) * .5 * s.W, (1 - y) * .5 * s.H, z
    def rays(s, y0, y1, x0, x1):
        D = [p[y0:y1, x0:x1].reshape(-1) for p in s.Dp]
        return None, D

class OCam:
    """orthographic camera looking along dir, used for the sun shadow map"""
    def __init__(s, center, dirn, half, N=1024, far=200.):
        s.f = norm(dirn); r = norm(np.cross(s.f, [0, 1, 0]) if abs(s.f[1]) < .99 else np.cross(s.f, [1, 0, 0]))
        s.r = r; s.u = np.cross(r, s.f); s.c = np.asarray(center, f32); s.half = half; s.W = s.H = N
        s.far = far; s.pos = s.c - s.f * far; s.ortho = True
        g = (np.arange(N, dtype=f32) + .5) / N * 2 - 1
        s.gx = g * half; s.gy = -g * half
    def proj(s, P):
        d = P - s.c
        x = (d @ s.r) / s.half; y = (d @ s.u) / s.half
        return (x + 1) * .5 * s.W, (1 - y) * .5 * s.H, (P - s.pos) @ s.f
    def rays(s, y0, y1, x0, x1):
        X, Y = np.meshgrid(s.gx[x0:x1], s.gy[y0:y1])
        O = s.pos[None] + X.reshape(-1, 1) * s.r[None] + Y.reshape(-1, 1) * s.u[None]
        D = [np.full(O.shape[0], s.f[i], f32) for i in range(3)]
        return O.astype(f32), D

# ------------------------------------------------------------------ gbuffer
class GB:
    def __init__(s, cam, full=True):
        H, W = cam.H, cam.W; s.cam = cam
        s.z = np.full((H, W), 1e9, f32)
        if full:
            s.col = np.zeros((H, W, 3), f32); s.n = np.zeros((H, W, 3), f32); s.n[..., 1] = 1
            s.gl = np.zeros((H, W), f32); s.em = np.zeros((H, W), f32); s.ss = np.zeros((H, W), f32)
            s.id = np.zeros((H, W), np.int32)
        s.full = full
    def copy(s):
        g = GB.__new__(GB); g.cam = s.cam; g.full = s.full; g.z = s.z.copy()
        if s.full:
            g.col = s.col.copy(); g.n = s.n.copy(); g.gl = s.gl.copy(); g.em = s.em.copy(); g.ss = s.ss.copy(); g.id = s.id.copy()
        return g

def _bbox(cam, P, pad=2):
    px, py, z = cam.proj(P)
    if (not cam.ortho) and (z < .05).any():
        if (z < -1).all(): return None
        return 0, cam.H, 0, cam.W
    x0 = max(int(px.min()) - pad, 0); x1 = min(int(px.max()) + pad + 1, cam.W)
    y0 = max(int(py.min()) - pad, 0); y1 = min(int(py.max()) + pad + 1, cam.H)
    if x1 <= x0 or y1 <= y0: return None
    return y0, y1, x0, x1

CORN = np.array([[i, j, k] for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)], f32)

def draw(gb, pr, oid):
    """pr = (kind, c, R, size, mat)"""
    kind, c, R, sz, m = pr
    cam = gb.cam
    if kind == 'cap':
        a, b, r = c, R, sz
        lo = np.minimum(a, b) - r; hi = np.maximum(a, b) + r
        P = lo[None] + (CORN * .5 + .5) * (hi - lo)[None]
    else:
        ext = sz if kind == 'box' else sz
        P = c[None] + (CORN * ext[None]) @ R.T
    bb = _bbox(cam, P)
    if bb is None: return
    y0, y1, x0, x1 = bb
    O, D = cam.rays(y0, y1, x0, x1)
    o = cam.pos if O is None else O
    if kind == 'box':
        t, n, lp, hit = _box(o, D, c, R, sz)
    elif kind == 'ell':
        t, n, lp, hit = _ell(o, D, c, R, sz)
    else:
        t, n, lp, hit = _cap(o, D, a, b, r)
    if hit is None: return
    W = x1 - x0
    zb = gb.z[y0:y1, x0:x1].reshape(-1)
    hi = np.nonzero(hit)[0]
    if not len(hi): return
    tt = t[hi] if t.shape[0] != len(hi) else t
    ok = tt < zb[hi]
    hi = hi[ok]
    if not len(hi): return
    tt = tt[ok]; n = n[ok]; lp = lp[ok] if lp is not None else None
    yy = hi // W + y0; xx = hi % W + x0
    gb.z[yy, xx] = tt
    if not gb.full: return
    col = np.broadcast_to(m.col[None], (len(hi), 3))
    if m.tex is not None:
        col = m.tex(lp, n, col.copy(), m.tp, sz)
    gb.col[yy, xx] = col; gb.n[yy, xx] = n; gb.gl[yy, xx] = m.gloss; gb.em[yy, xx] = m.emis
    gb.ss[yy, xx] = m.sss; gb.id[yy, xx] = oid

def _box(o, D, c, R, h):
    # rounded box via slab + edge rounding (r = 18% of min half size)
    Dx, Dy, Dz = D
    if o.ndim == 1:
        oo = (o - c) @ R
        ol = [oo[0], oo[1], oo[2]]
    else:
        oo = (o - c[None]) @ R
        ol = [oo[:, 0], oo[:, 1], oo[:, 2]]
    dl = [Dx * R[0, j] + Dy * R[1, j] + Dz * R[2, j] for j in range(3)]
    tmin = None; tmax = None; ax = None
    tn_l = []
    for j in range(3):
        dj = dl[j]
        inv = 1. / np.where(np.abs(dj) < 1e-7, f32(1e-7), dj)
        t1 = (-h[j] - ol[j]) * inv; t2 = (h[j] - ol[j]) * inv
        a_ = np.minimum(t1, t2); b_ = np.maximum(t1, t2)
        tn_l.append(a_)
        tmin = a_ if tmin is None else np.maximum(tmin, a_)
        tmax = b_ if tmax is None else np.minimum(tmax, b_)
    hit = (tmin < tmax) & (tmin > .01)
    if not hit.any(): return None, None, None, None
    hi = np.nonzero(hit)[0]
    t = tmin[hi]
    d3 = np.stack([dl[0][hi], dl[1][hi], dl[2][hi]], 1)
    o3 = (np.stack([ol[0], ol[1], ol[2]], 0)[None] if o.ndim == 1 else np.stack([ol[0][hi], ol[1][hi], ol[2][hi]], 1))
    p = o3 + d3 * t[:, None]
    r = float(min(h.min() * .5, .18 * h.min() + .02))
    inner = np.maximum(h - r, 0)[None]
    q = p - np.clip(p, -inner, inner)
    ql = np.sqrt((q * q).sum(1, keepdims=True))
    keep = ql[:, 0] <= r * 1.42
    axs = np.stack([tn_l[0][hi], tn_l[1][hi], tn_l[2][hi]], 1).argmax(1)
    ar = np.arange(len(hi))
    fn = np.zeros_like(p); fn[ar, axs] = -np.sign(d3[ar, axs])
    nl = np.where(ql > 1e-4, q / np.maximum(ql, 1e-6), fn)
    n = nl @ R.T
    full = np.zeros(hit.shape, bool); full[hi[keep]] = True
    return t[keep], n[keep], p[keep], full

def _ell(o, D, c, R, r):
    Dx, Dy, Dz = D
    dl = [(Dx * R[0, j] + Dy * R[1, j] + Dz * R[2, j]) / r[j] for j in range(3)]
    if o.ndim == 1:
        oo = ((o - c) @ R) / r
        ol = [np.full(Dx.shape, oo[j], f32) for j in range(3)]
    else:
        oo = ((o - c[None]) @ R) / r[None]
        ol = [oo[:, j] for j in range(3)]
    a = dl[0] ** 2 + dl[1] ** 2 + dl[2] ** 2
    b = ol[0] * dl[0] + ol[1] * dl[1] + ol[2] * dl[2]
    cc = ol[0] ** 2 + ol[1] ** 2 + ol[2] ** 2 - 1
    h = b * b - a * cc
    t = (-b - np.sqrt(np.maximum(h, 0))) / a
    hit = (h > 0) & (t > .01)
    if not hit.any(): return None, None, None, None
    hi = np.nonzero(hit)[0]
    tt = t[hi]
    p = np.stack([ol[j][hi] + dl[j][hi] * tt for j in range(3)], 1)  # unit sphere space
    nl = p / r[None]  # gradient in local space
    n = nl @ R.T; n /= np.linalg.norm(n, axis=1, keepdims=True)
    return tt, n, p, hit

def _cap(o, D, a, b, r):
    Dx, Dy, Dz = D
    rd = np.stack([Dx, Dy, Dz], 1)
    ba = b - a; baba = float(ba @ ba)
    oa = (o - a)[None] if o.ndim == 1 else o - a[None]
    bard = rd @ ba; baoa = oa @ ba if oa.shape[0] > 1 else np.full(len(rd), float(oa[0] @ ba), f32)
    rdoa = (rd * oa).sum(1); oaoa = (oa * oa).sum(1)
    A = baba - bard * bard; B = baba * rdoa - baoa * bard; C = baba * oaoa - baoa * baoa - r * r * baba
    h = B * B - A * C
    t = np.full(len(rd), 1e9, f32)
    with np.errstate(invalid='ignore', divide='ignore'):
        tb = (-B - np.sqrt(np.maximum(h, 0))) / np.where(np.abs(A) < 1e-9, 1e-9, A)
        y = baoa + tb * bard
        body = (h > 0) & (y > 0) & (y < baba)
        t = np.where(body, tb, t)
        oc_a = oa; oc_b = oa - ba[None]
        y0 = y <= 0
        oc = np.where(y0[:, None], oc_a, oc_b) if oa.shape[0] > 1 else np.where(y0[:, None], np.broadcast_to(oc_a, rd.shape), np.broadcast_to(oc_b, rd.shape))
        bb = (rd * oc).sum(1); cc = (oc * oc).sum(1) - r * r; hh = bb * bb - cc
        tc = -bb - np.sqrt(np.maximum(hh, 0))
        capm = (~body) & (h > 0) & (hh > 0)
        t = np.where(capm, tc, t)
    hit = (t < 1e8) & (t > .01)
    if not hit.any(): return None, None, None, None
    hi = np.nonzero(hit)[0]; tt = t[hi]
    O_ = (o[None] if o.ndim == 1 else o[hi])
    p = O_ + rd[hi] * tt[:, None]
    pa = p - a[None]
    hcl = np.clip((pa @ ba) / baba, 0, 1)
    n = pa - hcl[:, None] * ba[None]; n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-9
    return tt, n, np.concatenate([hcl[:, None], n], 1), hit

def draw_ground(gb, fn, y0=0.):
    cam = gb.cam
    if cam.ortho:
        O = cam.pos; f = cam.f
        X, Y = np.meshgrid(cam.gx, cam.gy)
        Oa = cam.pos[None, None] + X[..., None] * cam.r + Y[..., None] * cam.u
        t = (y0 - Oa[..., 1]) / f[1]
        m = t < gb.z; gb.z[m] = t[m]
        return
    D = cam.D
    with np.errstate(divide='ignore', invalid='ignore'):
        t = (y0 - cam.pos[1]) / D[..., 1]
    m = (D[..., 1] < -1e-4) & (t > 0) & (t < 1500) & (t < gb.z)
    idx = np.nonzero(m)
    tt = t[idx]
    P = cam.pos[None] + D[idx] * tt[:, None]
    gb.z[idx] = tt
    if gb.full:
        col, gl = fn(P[:, 0], P[:, 2])
        gb.col[idx] = col; gb.n[idx] = V(0, 1, 0); gb.gl[idx] = gl; gb.em[idx] = 0; gb.ss[idx] = 0; gb.id[idx] = 0

# ------------------------------------------------------------------ scene
class Scene:
    def __init__(s):
        s.prims = []; s.ground = None
    def add(s, kind, c, R, sz, m):
        if kind == 'cap':
            s.prims.append(('cap', np.asarray(c, f32), np.asarray(R, f32), float(sz), m))
        else:
            s.prims.append((kind, np.asarray(c, f32), I3 if R is None else np.asarray(R, f32), np.asarray(sz, f32), m))
    def box(s, c, h, m, R=None): s.add('box', c, R, h, m)
    def ell(s, c, r, m, R=None): s.add('ell', c, R, r, m)
    def cap(s, a, b, r, m): s.add('cap', a, b, r, m)
    def extend(s, other): s.prims += other.prims

def raster(scene, cam, gb=None, full=True, ground=True):
    gb = gb or GB(cam, full)
    for i, pr in enumerate(scene.prims):
        draw(gb, pr, i + 1)
    if ground and scene.ground is not None:
        draw_ground(gb, scene.ground)
    return gb

# ------------------------------------------------------------------ lighting
class Light:
    def __init__(s, sun=(-.55, .62, .55), sun_col='#fff0d6', sun_k=1.25, sky_top='#4aa6ff', sky_hor='#d9efff',
                 fill='#a9c8ff', fill_k=.55, bounce='#ffd9a8', bounce_k=.22, fog='#dbeeff', fog_d=.0025, exposure=1.0,
                 shadow_k=.62, sun_disk=True):
        s.sun = norm(sun); s.sun_col = hexc(sun_col) * sun_k; s.sky_top = hexc(sky_top); s.sky_hor = hexc(sky_hor)
        s.fill = hexc(fill) * fill_k; s.bounce = hexc(bounce) * bounce_k; s.fog = hexc(fog); s.fog_d = fog_d
        s.exposure = exposure; s.shadow_k = shadow_k; s.sun_disk = sun_disk

def shadow_map(scene, L, center, half=40., N=1024, chars=None):
    sc = OCam(center, -L.sun, half, N)
    gb = GB(sc, full=False)
    for pr in scene.prims: draw(gb, pr, 0)
    if chars is not None:
        for pr in chars.prims: draw(gb, pr, 0)
    draw_ground(gb, None)
    return sc, gb.z

def shade(gb, L, smap=None, ssao=True, dof=None, bloom=.25, vign=.22, grade=True):
    cam = gb.cam; H, W = cam.H, cam.W
    D = cam.D
    sky = np.clip(D[..., 1], 0, 1)[..., None] ** .6
    skyc = L.sky_hor[None, None] * (1 - sky) + L.sky_top[None, None] * sky
    if L.sun_disk:
        sd = np.clip(D @ L.sun, 0, 1)
        skyc = skyc + (sd ** 400 * 4 + sd ** 30 * .35)[..., None] * hexc('#fff4c8')[None, None]
    geo = gb.z < 1e8
    P = cam.pos[None, None] + D * gb.z[..., None]
    n = gb.n
    ndl = (n * L.sun[None, None]).sum(2)
    # shadows
    sh = np.ones((H, W), f32)
    if smap is not None:
        sc, sz = smap
        Pn = P + n * (.04 + .02 * np.minimum(gb.z, 60)[..., None] / 10)
        px, py, pz = sc.proj(Pn.reshape(-1, 3))
        px = px.reshape(H, W).astype(f32); py = py.reshape(H, W).astype(f32); pz = pz.reshape(H, W)
        acc = np.zeros((H, W), f32); k = 0
        bias = .03 + .06 * (1 - np.clip(ndl, 0, 1))
        for dx in (-1.5, 0, 1.5):
            for dy in (-1.5, 0, 1.5):
                d = cv2.remap(sz, px + dx, py + dy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=1e9)
                acc += (d + bias >= pz).astype(f32); k += 1
        sh = acc / k
        sh = cv2.GaussianBlur(sh, (0, 0), 1.2)
    lit = np.clip(ndl, 0, 1) * sh
    wrap = np.clip((ndl + .35) / 1.35, 0, 1) * (.35 + .65 * sh)
    # AO
    ao = np.ones((H, W), f32)
    if ssao:
        z = np.minimum(gb.z, 400)
        for sig, kk in ((3, .5), (12, .45), (30, .3)):
            zb = cv2.GaussianBlur(z, (0, 0), sig)
            occ = np.clip((z - zb) / (z * .035 + .02), 0, 1)
            ao -= occ * kk * .45
        ao = np.clip(ao, .35, 1)
        ao = cv2.GaussianBlur(ao, (0, 0), 1.0)
    base = gb.col
    up = np.clip(n[..., 1], -1, 1)
    amb = L.fill[None, None] * (.55 + .45 * up)[..., None] + L.bounce[None, None] * np.clip(-up * .5 + .5, 0, 1)[..., None] ** 2
    col = base * (L.sun_col[None, None] * (.55 * lit + .45 * wrap)[..., None] + amb * ao[..., None])
    # skin subsurface warmth
    if gb.ss.any():
        col += base * hexc('#ff5a3c')[None, None] * (gb.ss * .18 * (1 - lit) * ao)[..., None]
    # specular
    vd = -D
    hv = vd + L.sun[None, None]; hv /= np.linalg.norm(hv, axis=2, keepdims=True)
    ndh = np.clip((n * hv).sum(2), 0, 1)
    spec = (ndh ** (12 + 120 * gb.gl)) * gb.gl * 1.4 * sh
    col += spec[..., None] * L.sun_col[None, None]
    # fresnel rim from sky
    fr = np.clip(1 - (n * vd).sum(2), 0, 1) ** 4
    col += (fr * .25 * ao)[..., None] * L.sky_hor[None, None]
    col = col * (1 - gb.em[..., None]) + base * gb.em[..., None] * 1.15
    # fog / aerial perspective
    if L.fog_d:
        fg = 1 - np.exp(-np.minimum(gb.z, 2000) * L.fog_d)
        col = col * (1 - fg[..., None] * .85) + L.fog[None, None] * fg[..., None] * .85
    img = np.where(geo[..., None], col, skyc) * L.exposure
    # DOF
    if dof is not None:
        focus, amt = dof
        zc = np.minimum(gb.z, 3000)
        coc = np.clip(np.abs(1 / zc - 1 / focus) * focus * amt, 0, 1)
        bl = cv2.GaussianBlur(img, (0, 0), 3.0 * W / 720)
        bl2 = cv2.GaussianBlur(img, (0, 0), 7.0 * W / 720)
        c1 = np.clip(coc * 2, 0, 1)[..., None]; c2 = np.clip(coc * 2 - 1, 0, 1)[..., None]
        img = img * (1 - c1) + bl * c1
        img = img * (1 - c2) + bl2 * c2
    if bloom:
        br = np.clip(img - .85, 0, None)
        img = img + cv2.GaussianBlur(br, (0, 0), 10 * W / 720) * bloom * 2.0
    if grade:
        img = np.clip(img, 0, None)
        img = img / (1 + img * .18) * 1.16                   # soft tone map
        lum = img.mean(2, keepdims=True)
        img = lum + (img - lum) * 1.12                       # saturation
        img = img * hexc('#fff8ef')[None, None]              # warm
        img = np.clip(img, 0, 1)
        img = img * img * (3 - 2 * img) * .35 + img * .65    # s-curve
    if vign:
        ys, xs = np.mgrid[0:H, 0:W].astype(f32)
        d = ((xs / W - .5) ** 2 * 1.2 + (ys / H - .5) ** 2)
        img = img * (1 - vign * d * 1.6)[..., None]
    return np.clip(img, 0, 1)

def to8(img, out_w=None, out_h=None):
    if out_w:
        img = cv2.resize(img, (out_w, out_h), interpolation=cv2.INTER_AREA)
    return (img * 255 + .5).astype(np.uint8)
