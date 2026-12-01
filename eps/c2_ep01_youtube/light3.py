"""light3.py — Sets & lighting v3 for compte 2 (30/11).  Imported by c2lib (after cvx), patches eng.Scene.finish.

What it adds on top of the r3 deferred shader (same API: out(S, ground_fn, dof=...) does everything):
  * a LOOK per scene ('night' | 'warm' | 'dusk' | 'day' | 'hall'), auto-detected from the env sky, or forced with
    S.look = 'night' (or a dict of overrides, see LOOKS) -> key/fill ratio, rim colour, haze, grade.
  * RIM / BACK light: a coloured directional light from behind the subject (relative to the camera), strongest on
    silhouettes (fresnel) and only on the near plane -> characters separate from the background.
  * PRACTICAL point lights: add_light(S, pos, col, k, r) (lamp, neon, screen, fire, window).  Lights with fall-off,
    no shadow.  Emissive props (lamps, neons, screens, fires) become point lights AUTOMATICALLY (auto_lights, max 4).
  * BACKGROUND FALL-OFF: far, non-emissive geometry is darker (key light fall-off), so faces are the brightest thing.
  * HAZE: depth + height atmosphere in the look colour (dark navy at night, warm at dusk, sky blue by day).
  * BLOOM / GLOW on emissives (2 scales, cheap, 1/4 res), LIGHT SHAFTS (radial blur from the sun or a window).
  * GRADE: filmic (ACES-like) tone curve, split toning (cool shadows, warm highlights), navy-lifted blacks,
    vignette and a light animated film grain.
Switch off for a whole render with LIGHT3=0 (falls back to the old r3.shade).  Cost: about +10-20 % per frame.
"""
import os, math
import numpy as np, cv2
import r3, eng
f32 = np.float32
ON = os.environ.get('LIGHT3', '1') != '0'

def H(c): return r3.hexc(c)
def _norm(v): v = np.asarray(v, f32); return v / (np.linalg.norm(v) + 1e-9)

# ------------------------------------------------------------------ looks
# amb: ambient multiplier · key: sun multiplier · wrap: soft-wrap share (low = more contrast)
# rim: (colour, strength) · bg: background fall-off (0..1) · haze: (colour, density, height) ·
# lift: colour of the blacks · sh/hi: split-tone colours + amount · sat · expo · bloom · rays · vign · grain
LOOKS = {
    'night': dict(amb=.70, key=1.12, wrap=.26, rim=('#5fb4ff', 1.6), bg=.45, haze=('#0e1c5a', .014, 5.0), lift='#02040e',
                  sh=('#1c3a88', .2), hi=('#ffb878', .14), sat=1.2, con=.42, expo=.92, bloom=.55, bth=.86, rays=.3, vign=.32,
                  grain=.006, spot=(2.0, 6.5, .38), top=(4.0, 8.0, .4), fillc=('#3a4a9a', .3), auto=1.0, bokeh=.45, stars=.8),
    'warm':  dict(amb=.70, key=1.10, wrap=.26, rim=('#7fd4ff', 1.55), bg=.30, haze=('#1a0e10', .016, 4.0), lift='#040208',
                  sh=('#1e3a6a', .28), hi=('#ffb070', .18), sat=1.2, con=.42, expo=.95, bloom=.75, bth=.76, rays=.4, vign=.34,
                  grain=.006, spot=(1.8, 6.0, .35), top=(3.0, 6.5, .45), fillc=('#4a5aa0', .35), auto=1.0, bokeh=.45),
    'hall':  dict(amb=.72, key=1.08, wrap=.28, rim=('#9ec6ff', .8), bg=.32, haze=('#1e2436', .012, 6.0), lift='#03050a',
                  sh=('#203a70', .20), hi=('#ffd8a8', .10), sat=1.10, con=.40, expo=1.0, bloom=.5, bth=.8, rays=.25, vign=.30,
                  grain=.005, spot=(2.5, 8.0, .45), top=(4.5, 9.0, .35), fillc=('#4a5aa0', .35), auto=1.0, bokeh=.45),
    'dusk':  dict(amb=.72, key=1.15, wrap=.28, rim=('#ffb27a', 1.3), bg=.25, haze=('#7a4a6a', .012, 7.0), lift='#06030c',
                  sh=('#3a2a88', .22), hi=('#ffc080', .14), sat=1.14, con=.38, expo=1.0, bloom=.5, bth=.82, rays=.35, vign=.28,
                  grain=.005, spot=(3.0, 10.0, .6), top=None, fillc=('#4a4aa0', .35), auto=1.0, bokeh=.45, clouds=.3, cloud_col='#ffb890'),
    'day':   dict(amb=.55, key=1.0, wrap=.24, rim=('#fff0d0', .5), bg=.05, haze=('#a8ccf4', .0015, 9.0), lift='#03060e',
                  sh=('#2a58a8', .10), hi=('#ffe0a8', .12), sat=1.25, con=.55, expo=.92, bloom=.35, bth=.95, rays=.30, vign=.22,
                  grain=.005, spot=(4.0, 14.0, .75), top=None, fillc=('#7aa0e8', .25), auto=.6, bokeh=.15, clouds=.35),
}

def detect_look(L):
    top = L.sky_top; hor = L.sky_hor
    lt, lh = float(top.mean()), float(hor.mean())
    if lt > .3: return 'day'
    if hor[0] > hor[2] + .2 and lh > .35: return 'dusk'
    if top[0] > top[2] + .02 or hor[0] > hor[2] + .05: return 'warm'
    if abs(float(hor[0] - hor[2])) < .07 and lh > .15: return 'hall'
    return 'night'

# v4 (Arthur 30/11 night: "mieux faire les ombres, plus de couleurs et plus de vivacité"): applied on top of every look.
# LIGHT4=0 in the environment brings back the v3 values.
V4 = dict(sat=1.26, con=1.3, amb=.74, key=.95, wrap=.6, ao=1.8, rim=1.2)
def _v4(r):
    if os.environ.get('LIGHT4', '1') == '0': return r
    r = dict(r)
    r['sat'] = r['sat'] * V4['sat']; r['con'] = min(.75, r.get('con', .4) * V4['con'])
    r['amb'] = r['amb'] * V4['amb']; r['key'] = r['key'] * V4['key']; r['wrap'] = r['wrap'] * V4['wrap']
    r['ao'] = V4['ao']
    if r.get('rim'): r['rim'] = (r['rim'][0], r['rim'][1] * V4['rim'])
    return r
def look_of(S):
    r = _v4(_look_of(S))
    if os.environ.get('LIGHT3_OVR'):
        import json; r.update(json.loads(os.environ['LIGHT3_OVR']))
    return r
def _look_of(S):
    lk = getattr(S, 'look', None)
    if isinstance(lk, dict):
        base = dict(LOOKS[lk.get('base', detect_look(S.L))]); base.update(lk); return base
    return dict(LOOKS[lk if lk in LOOKS else detect_look(S.L)])

# ------------------------------------------------------------------ point lights
def add_light(S, pos, col='#ffc878', k=1.0, r=3.0):
    """practical light (lamp / neon / screen / fire / window glow). k ~ 0.5..3, r = fall-off radius (units)."""
    if not hasattr(S, 'plights'): S.plights = []
    S.plights.append((np.asarray(pos, f32), H(col) if isinstance(col, str) else np.asarray(col, f32), float(k), float(r)))

def add_beam(S, p0, p1, r0=.1, r1=1.0, col='#ffd9a0', k=.35):
    """volumetric light beam (lamp cone, window shaft, projector, sun ray) from p0 (narrow end, radius r0) to p1 (wide end,
    radius r1).  Additive, fades towards p1, hidden behind closer geometry.  k ~ .15 (subtle) .. .6 (strong)."""
    if not hasattr(S, 'vbeams'): S.vbeams = []
    S.vbeams.append((np.asarray(p0, f32), np.asarray(p1, f32), float(r0), float(r1), H(col) if isinstance(col, str) else np.asarray(col, f32), float(k)))

_TEXCOL = {}
def _emit_col(m):
    if m.tex is None: return m.col
    img = m.tp.get('img') if isinstance(m.tp, dict) else None
    if img is None and isinstance(m.tp, dict) and '_tp' in m.tp: img = m.tp['_tp'].get('img')
    if img is None: return None
    k = id(img)
    if k not in _TEXCOL:
        a = img[::8, ::8]
        c = a[..., :3].reshape(-1, 3).mean(0) if a.shape[-1] == 3 else (a[..., :3] * a[..., 3:4]).reshape(-1, 3).sum(0) / max(a[..., 3].sum(), 1)
        _TEXCOL[k] = np.asarray(c, f32) * .8 + .2 * np.asarray(m.col, f32) * float(np.mean(c))
        if len(_TEXCOL) > 400: _TEXCOL.clear()
    return _TEXCOL[k]

def auto_lights(S, maxn=4, gain=1.0):
    """emissive props -> point lights (merged within 1 unit, the strongest near the camera target win)"""
    cam = S.pc; cands = []
    tgt = cam.pos + cam.f * 6.0
    for pr in S.rs.prims:
        kind, c, R, sz, m = pr
        em = float(m.emis)
        if em < .5: continue
        if kind == 'cap':
            ext = np.abs(np.asarray(R) - np.asarray(c)) * .5 + sz; ctr = (np.asarray(c) + np.asarray(R)) * .5
        elif kind == 'cvx':
            V_ = sz.V; ext = (V_.max(0) - V_.min(0)) * .5; ctr = c + R @ ((V_.max(0) + V_.min(0)) * .5)
        else:
            ext = np.abs(np.asarray(sz, f32)); ctr = c
        e = np.sort(ext)[::-1]
        if e[0] > 3.0: continue                       # plates, buildings, big screens -> no
        area = float(4 * e[0] * e[1])
        if area < .004: continue                      # LEDs
        col = _emit_col(m)
        if col is None: continue
        lum = float(np.dot(col, (.3, .55, .15)))
        if lum < .2: continue
        d = float(np.linalg.norm(ctr - tgt))
        if d > 16: continue
        dc = ctr - cam.pos
        if float(np.dot(dc, cam.f)) < -4: continue    # far behind the camera
        p = em * lum * math.sqrt(area)
        cands.append([np.asarray(ctr, f32), np.asarray(col, f32) / max(lum, .2) * .55 + .45 * np.asarray(col, f32), p, d])
    if not cands: return []
    cands.sort(key=lambda x: -x[2])
    merged = []
    for cp in cands:
        for mg in merged:
            if np.linalg.norm(mg[0] - cp[0]) < 1.0:
                w = mg[2] + cp[2]; mg[0] = (mg[0] * mg[2] + cp[0] * cp[2]) / w; mg[1] = (mg[1] * mg[2] + cp[1] * cp[2]) / w
                mg[2] = w; mg[3] = min(mg[3], cp[3]); break
        else: merged.append(list(cp))
    merged.sort(key=lambda x: -x[2] / (1 + .04 * x[3] ** 2))
    out = []
    for ctr, col, p, d in merged[:maxn]:
        k = float(np.clip(.45 + 1.2 * math.sqrt(p), .4, 1.6)) * gain
        r = float(np.clip(1.6 + 3.0 * math.sqrt(p), 1.6, 4.5))
        out.append((ctr, np.clip(col, 0, 1.4).astype(f32), k, r))
    return out

# ------------------------------------------------------------------ helpers
_GR = {}
def _grain(H_, W_, t):
    k = (H_, W_)
    if k not in _GR:
        rng = np.random.default_rng(7)
        g = rng.standard_normal((256, 256)).astype(f32)
        g = cv2.GaussianBlur(g, (0, 0), .6); g /= g.std() + 1e-6
        _GR[k] = g
    g = _GR[k]
    ox, oy = int(t * 997) % 256, int(t * 613) % 256
    reps = (H_ // 256 + 2, W_ // 256 + 2)
    return np.tile(g, reps)[oy:oy + H_, ox:ox + W_]
_VG = {}
def _vign(H_, W_):
    k = (H_, W_)
    if k not in _VG:
        ys, xs = np.mgrid[0:H_, 0:W_].astype(f32)
        d = ((xs / W_ - .5) ** 2 * 1.3 + (ys / H_ - .48) ** 2 * .9)
        _VG[k] = d
    return _VG[k]
_CT = {}
def _cloud_tex():
    if 'c' not in _CT:
        rng = np.random.default_rng(11)
        acc = np.zeros((256, 1024), f32)
        for o, a in ((8, .5), (16, .25), (32, .14), (64, .08), (128, .04)):
            g = rng.standard_normal((max(o // 4, 2), o)).astype(f32)
            g = np.concatenate([g, g[:, :1]], 1)
            acc += cv2.resize(g, (1024 + 1024 // o, 256), interpolation=cv2.INTER_CUBIC)[:, :1024] * a
        acc = (acc - acc.mean()) / (acc.std() + 1e-6)
        _CT['c'] = acc
        st = np.zeros((512, 2048), f32)
        n = 1400; ys = rng.integers(0, 512, n); xs = rng.integers(0, 2048, n)
        st[ys, xs] = rng.uniform(.3, 1.0, n) ** 3
        _CT['s'] = cv2.GaussianBlur(st, (0, 0), .7) * 3
    return _CT['c'], _CT['s']
def _sky_detail(skyc, D, L, LK):
    """soft low-poly-friendly clouds (day/dusk) or stars (night) painted into the sky gradient"""
    ct, st = _cloud_tex()
    dy = np.clip(D[..., 1], -.02, 1)
    u = (np.arctan2(D[..., 0], -D[..., 2]) / (2 * np.pi) + .5)
    if LK.get('clouds', 0):
        v = np.clip(1 - dy * 1.6, 0, 1) * 255
        c = cv2.remap(ct, (u * 1023).astype(f32), v.astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
        cov = LK['clouds']
        m = sstep(.55 - cov, 1.25 - cov, c) * sstep(-.01, .12, dy) * (1 - sstep(.55, .95, dy))
        top = np.clip(c - .6, 0, 1)                            # brighter cloud tops, bluer bellies
        cc = H(LK.get('cloud_col', '#ffffff'))[None, None] * (.82 + .25 * top[..., None]) + L.sky_top[None, None] * .12
        skyc = skyc * (1 - m[..., None] * .9) + cc * (m[..., None] * .9)
    if LK.get('stars', 0):
        v = np.clip(1 - dy, 0, 1) * 511
        sv = cv2.remap(st, (u * 2047).astype(f32), v.astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
        skyc = skyc + (sv * sstep(.05, .35, dy) * LK['stars'])[..., None] * H('#dfe8ff')[None, None]
    return skyc
_DK = {}
def _disc(r):
    if r not in _DK:
        ys, xs = np.mgrid[-r:r + 1, -r:r + 1]
        k = np.clip(r + .5 - np.sqrt(xs * xs + ys * ys), 0, 1).astype(f32)
        k[np.sqrt(xs * xs + ys * ys) > r - 1.2] *= 1.6          # brighter rim, like a lens
        _DK[r] = k / k.sum() * 2.2
    return _DK[r]
def sstep(a, b, x): x = np.clip((x - a) / (b - a), 0, 1); return x * x * (3 - 2 * x)
def _down(img, f): return cv2.resize(img, (max(img.shape[1] // f, 1), max(img.shape[0] // f, 1)), interpolation=cv2.INTER_AREA)
def _up(img, W_, H_): return cv2.resize(img, (W_, H_), interpolation=cv2.INTER_LINEAR)
def aces(x):
    return np.clip(x * (2.51 * x + .03) / (x * (2.43 * x + .59) + .14), 0, 1)

# ------------------------------------------------------------------ the shader
def shade3(gb, L, smap, dof, LK, plights, t=0.0, vbeams=()):
    cam = gb.cam; H_, W_ = cam.H, cam.W
    D = cam.D
    geo = gb.z < 1e8
    z = np.minimum(gb.z, 3000).astype(f32)
    n = gb.n; base = gb.col
    # sky: gradient + soft horizon glow (+ sun disk by day)
    sky = np.clip(D[..., 1], 0, 1)[..., None] ** .55
    skyc = L.sky_hor[None, None] * (1 - sky) + L.sky_top[None, None] * sky
    hz = np.exp(-np.abs(D[..., 1]) * 9)[..., None]
    skyc = skyc + hz * L.sky_hor[None, None] * .18
    if LK.get('clouds', 0) or LK.get('stars', 0):
        skyc = _sky_detail(skyc, D, L, LK)
    if L.sun_disk:
        sd = np.clip(D @ L.sun, 0, 1)
        skyc = skyc + (sd ** 600 * 5 + sd ** 40 * .35 + sd ** 6 * .08)[..., None] * H('#fff2c8')[None, None]
    P = cam.pos[None, None] + D * gb.z[..., None]
    ndl = (n * L.sun[None, None]).sum(2)
    sh = np.ones((H_, W_), f32)
    if smap is not None:
        sc, szm = smap
        Pn = P + n * (.04 + .02 * np.minimum(gb.z, 60)[..., None] / 10)
        px, py, pz = sc.proj(Pn.reshape(-1, 3))
        px = px.reshape(H_, W_).astype(f32); py = py.reshape(H_, W_).astype(f32); pz = pz.reshape(H_, W_)
        bias = .03 + .06 * (1 - np.clip(ndl, 0, 1))
        acc = np.zeros((H_, W_), f32)
        for dx, dy in ((-1.2, -.6), (.6, -1.2), (1.2, .6), (-.6, 1.2), (0, 0)):
            d = cv2.remap(szm, px + dx, py + dy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=1e9)
            acc += (d + bias >= pz)
        sh = cv2.GaussianBlur(acc * .2, (0, 0), 1.3)
    lit = np.clip(ndl, 0, 1) * sh
    wrap = np.clip((ndl + .35) / 1.35, 0, 1) * (.3 + .7 * sh)
    # AO at half res (3 scales) — contact shadows + creases
    zs = _down(np.minimum(z, 400), 2)
    ao_s = np.ones_like(zs)
    for sig, kk in ((1.5, .5), (6, .5), (15, .35)):
        zb = cv2.GaussianBlur(zs, (0, 0), sig)
        ao_s -= np.clip((zs - zb) / (zs * .035 + .02), 0, 1) * kk * .5
    ao_s = 1 - (1 - ao_s) * LK.get('ao', 1.0)
    ao = _up(np.clip(ao_s, .25, 1), W_, H_)
    # depth helpers: near = subject plane, far = background
    focus = dof[0] if dof is not None else 8.0
    far = sstep(focus * 1.35, focus * 3.2 + 2.0, z)
    near = 1 - far
    up = np.clip(n[..., 1], -1, 1)
    kw = LK['wrap']
    keyt = (1 - kw) * lit + kw * wrap
    # key POOL: the key is a big soft spot on the subject zone, the set around it falls off (cinematic contrast)
    sp = LK.get('spot')
    pool = None
    if sp:
        cpt = cam.pos + cam.f * focus
        dd = np.sqrt(((P - cpt[None, None]) ** 2).sum(2))
        pool = 1 - (1 - sp[2]) * sstep(sp[0], sp[1], dd)
        tp_ = LK.get('top')
        if tp_: pool = pool * (1 - tp_[2] * sstep(tp_[0], tp_[1], P[..., 1]))
        pool = np.where(geo, pool, 1).astype(f32)
        keyt = keyt * pool
    fill = L.fill
    if LK.get('fillc'):
        fc_, fk_ = LK['fillc']; fcv = H(fc_); fcv = fcv / max(float(fcv.mean()), 1e-3) * float(np.mean(L.fill))
        fill = (L.fill * (1 - fk_) + fcv * fk_).astype(f32)
    amb = (fill[None, None] * (.5 + .5 * up)[..., None] + L.bounce[None, None] * np.clip(-up * .5 + .5, 0, 1)[..., None] ** 2) * LK['amb']
    if pool is not None: amb = amb * (.35 + .65 * pool)[..., None]
    light = L.sun_col[None, None] * (keyt * LK['key'])[..., None] + amb * ao[..., None]
    # rim / back light: from behind the subject (opposite the camera), above, a bit to the side
    vd = -D
    rc, rk = LK['rim']
    if rk > 0:
        fl = cam.f.copy(); fl[1] = 0; fl = _norm(fl)
        side = _norm(np.cross(fl, (0, 1, 0)))
        Lr = _norm(fl * .85 + np.array((0, .55, 0), f32) + side * .45)
        nr = np.clip((n * Lr[None, None]).sum(2), 0, 1)
        fr = np.clip(1 - (n * vd).sum(2), 0, 1)
        rim = nr * (.25 + .75 * fr * fr) * near * rk
        light = light + H(rc)[None, None] * (rim * (.6 + .4 * ao))[..., None]
    # practical point lights
    for (lp, lc, lk_, lr) in plights:
        Lv = lp[None, None] - P
        d2 = (Lv * Lv).sum(2) + 1e-4
        inv = 1 / np.sqrt(d2)
        nd = (n * Lv).sum(2) * inv
        att = lk_ / (1 + d2 / (lr * lr * .35)) * np.clip(1 - d2 / (lr * lr * 9), 0, 1) * np.clip(d2 * 2.5, 0, 1)   # no hot spot right at the bulb
        light = light + lc[None, None] * (att * (np.clip(nd, 0, 1) * .8 + .2) * (.5 + .5 * ao))[..., None]
    col = base * light
    if gb.ss.any():
        col += base * H('#ff5a3c')[None, None] * (gb.ss * .2 * (1 - lit) * ao)[..., None]
    # specular (key) + sheen from the rim
    hv = vd + L.sun[None, None]; hv /= np.linalg.norm(hv, axis=2, keepdims=True)
    ndh = np.clip((n * hv).sum(2), 0, 1)
    spec = (ndh ** (12 + 120 * gb.gl)) * gb.gl * 1.3 * sh
    col += spec[..., None] * L.sun_col[None, None]
    fr4 = np.clip(1 - (n * vd).sum(2), 0, 1) ** 4
    col += (fr4 * .18 * ao * near)[..., None] * L.sky_hor[None, None]
    em = gb.em[..., None]
    col = col * (1 - em) + base * em * 1.12
    # background fall-off (non-emissive far geometry gets darker)
    if LK['bg']:
        col = col * (1 - LK['bg'] * far * (1 - np.clip(gb.em * 1.5, 0, 1)))[..., None]
    # haze: depth + height
    hc, hd, hh = LK['haze']
    if hd:
        hgt = np.exp(-np.clip(P[..., 1], 0, 50) / hh)
        fg = (1 - np.exp(-np.maximum(z - focus * 1.5, 0) * hd * (.45 + .55 * hgt))) * .9
        fg = fg * (1 - .6 * np.clip(gb.em, 0, 1))
        col = col * (1 - fg[..., None]) + H(hc)[None, None] * fg[..., None]
    if L.fog_d:
        fg = 1 - np.exp(-np.minimum(gb.z, 2000) * L.fog_d)
        col = col * (1 - fg[..., None] * .7) + L.fog[None, None] * fg[..., None] * .7
    img = np.where(geo[..., None], col, skyc) * (L.exposure * LK['expo'])
    # depth of field (blur at half res)
    if dof is not None:
        focus, amt = dof
        coc = np.clip(np.abs(1 / np.maximum(z, .05) - 1 / focus) * focus * amt, 0, 1)
        sm = _down(img, 2)
        bl = _up(cv2.GaussianBlur(sm, (0, 0), 1.5 * W_ / 720), W_, H_)
        bl2 = _up(cv2.GaussianBlur(sm, (0, 0), 3.5 * W_ / 720), W_, H_)
        c1 = np.clip(coc * 2, 0, 1)[..., None]; c2 = np.clip(coc * 2 - 1, 0, 1)[..., None]
        img = img * (1 - c1) + bl * c1
        img = img * (1 - c2) + bl2 * c2
        # bokeh: bright points in the blurred zones open into soft discs (city windows, bulbs, neons)
        if LK.get('bokeh', 0):
            sl = sm.mean(2, keepdims=True)
            hl = sm * np.clip((sl - .55) * 2.5, 0, 1)
            rr = max(2, int(round(2.6 * W_ / 720)))
            bk = cv2.filter2D(hl, -1, _disc(rr))
            img = img + _up(bk, W_, H_) * (np.clip(coc * 1.6 - .2, 0, 1)[..., None] * LK['bokeh'])
    # bloom / glow (1/4 res, 2 scales; emissives weigh more)
    q = _down(img, 4); qe = _down(gb.em, 4)
    lum = q.mean(2, keepdims=True)
    th = LK.get('bth', .8)
    br = q * np.clip((lum - th) * 3.0, 0, 1) * (1 - .5 * np.clip(qe, 0, 1))[..., None] + q * np.clip(qe, 0, 1)[..., None] * .18
    s = W_ / 4 / 180
    glow = cv2.GaussianBlur(br, (0, 0), 3 * s) * .6 + cv2.GaussianBlur(br, (0, 0), 12 * s) * .55
    # light shafts: radial blur of the bright sky / windows from the sun position
    if LK['rays'] > 0:
        skym = _down((~geo).astype(f32) + np.clip(gb.em, 0, 1) * .6, 4)
        src = q * (skym * np.clip((lum[..., 0] - .4) * 2, 0, 1))[..., None]
        sdir = L.sun; fz = float(np.dot(sdir, cam.f)); cx = cy = None
        if fz > .05 and L.sun_disk:
            x = float(np.dot(sdir, cam.r)) / (fz * cam.t * cam.asp); y = float(np.dot(sdir, cam.u)) / (fz * cam.t)
            cx = (x + 1) * .5 * q.shape[1]; cy = (1 - y) * .5 * q.shape[0]
            if not (-q.shape[1] < cx < 2 * q.shape[1] and -q.shape[0] < cy < 2 * q.shape[0]): cx = None
        if cx is None:                                   # no sun in view: rays come from the brightest window / sky area
            wm = src.mean(2); tot = float(wm.sum())
            if tot > wm.size * .01:
                ys_, xs_ = np.mgrid[0:wm.shape[0], 0:wm.shape[1]]
                cx = float((wm * xs_).sum() / tot); cy = float((wm * ys_).sum() / tot) - wm.shape[0] * .15
        if cx is not None:
            acc = src.copy(); cur = src
            for i in range(6):
                sc_ = 1.07 + .025 * i
                M_ = np.float32([[sc_, 0, cx * (1 - sc_)], [0, sc_, cy * (1 - sc_)]])
                cur = cv2.warpAffine(cur, M_, (q.shape[1], q.shape[0]), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT) * .88
                acc += cur
            glow = glow + cv2.GaussianBlur(acc, (0, 0), 1.5) * (LK['rays'] / 5)
    if vbeams:
        zq = _down(z, 4)
        bm = np.zeros(q.shape, f32)
        fq = 1.0 / (cam.t * 2) * q.shape[0]                    # pixels per unit at depth 1 (quarter res)
        for (p0, p1, r0, r1, bc, bk) in vbeams:
            x0, y0, z0 = cam.proj(p0[None]); x1, y1, z1 = cam.proj(p1[None])
            x0, y0, z0, x1, y1, z1 = [float(v[0]) for v in (x0, y0, z0, x1, y1, z1)]
            if z0 < .2 and z1 < .2: continue
            z0 = max(z0, .2); z1 = max(z1, .2)
            a0 = np.array((x0, y0)) / 4; a1 = np.array((x1, y1)) / 4
            dv = a1 - a0; L_ = np.linalg.norm(dv) + 1e-6; nv = np.array((-dv[1], dv[0])) / L_
            w0 = r0 / z0 * fq; w1 = r1 / z1 * fq
            m = np.zeros(q.shape[:2], f32)
            NS = 7
            for i in range(NS):
                u0, u1 = i / NS, (i + 1) / NS
                c0 = a0 + dv * u0; c1 = a0 + dv * u1; wa = w0 + (w1 - w0) * u0; wb = w0 + (w1 - w0) * u1
                poly = np.array([c0 + nv * wa, c1 + nv * wb, c1 - nv * wb, c0 - nv * wa], np.float32)
                cv2.fillPoly(m, [np.round(poly * 4).astype(np.int32)], (1 - u0) ** 1.3, lineType=cv2.LINE_AA, shift=2)
            zb = (z0 + z1) * .5
            m = m * np.clip((zq - zb * .85) / max(zb * .15, .3), 0, 1)
            m = cv2.GaussianBlur(m, (0, 0), 2.0 + .12 * max(w0, w1))
            bm += m[..., None] * (bc * bk)[None, None]
        glow = glow + bm * (1.0 / max(LK['bloom'], .05))
    img = img + _up(glow, W_, H_) * LK['bloom']
    return img

def grade(img, LK, t=0.0):
    """img float (output res) -> graded 0..1"""
    H_, W_ = img.shape[:2]
    x = np.clip(img, 0, None) * LK['expo']
    x = x / (1 + x * .24) * 1.2                                    # soft shoulder (mid grey stays mid grey)
    lum = (x * np.array((.3, .55, .15), f32)).sum(2, keepdims=True)
    x = lum + (x - lum) * LK['sat']
    shc, shk = LK['sh']; hic, hik = LK['hi']
    sv = H(shc); sv = sv - sv.mean(); hv = H(hic); hv = hv - hv.mean()
    ws = np.clip(1 - lum * 1.8, 0, 1) ** 1.5; wh = np.clip(lum * 1.8 - .7, 0, 1)
    x = x + sv[None, None] * ws * shk * 1.6 + hv[None, None] * wh * hik * 1.6
    x = np.clip(x, 0, 1)
    x = x * x * (3 - 2 * x) * LK.get('con', .35) + x * (1 - LK.get('con', .35))   # S-curve contrast
    lift = H(LK['lift'])
    x = lift + x * (1 - lift)                                      # navy blacks, never pure black
    if LK['vign']:
        x = x * (1 - LK['vign'] * _vign(H_, W_) * 1.7)[..., None]
    return np.clip(x, 0, 1)

# ------------------------------------------------------------------ patched Scene.finish
_finish0 = eng.Scene.finish
def finish3(s, outline=True, ocol=None, thick=1, vign=0.18, bloom=0.0, dof=None):
    if not ON or getattr(s, 'light3', True) is False:
        return _finish0(s, outline, ocol, thick, vign, bloom, dof)
    gb = r3.raster(s.rs, s.pc)
    cp = s.pc.pos; f = s.pc.f
    tt = min(-cp[1] / f[1], 80) if f[1] < -.05 else 25
    ctr = cp + f * tt; ctr[1] = 0
    dist = float(np.linalg.norm(ctr - cp))
    half = float(np.clip(dist * .9 + 6, 10, 75))
    smap = r3.shadow_map(s.rs, s.L, ctr, half, 1400)
    if dof is None:
        H_, W_ = gb.z.shape
        zc = gb.z[int(H_ * .3):int(H_ * .75), int(W_ * .3):int(W_ * .7)]
        zc = zc[zc < 1e8]
        foc = float(np.percentile(zc, 30)) if zc.size else dist
        dof = (max(foc, 2.0), .45 if foc < 20 else .2)
    LK = look_of(s)
    pl = list(getattr(s, 'plights', []))
    if LK.get('auto', 0) and getattr(s, 'auto_lights', True):
        pl += auto_lights(s, max(0, 4 - len(pl)), LK['auto'])
    t = float(getattr(s, 'lt3', 0.0) or 0.0)
    img = shade3(gb, s.L, smap, dof, LK, pl, t, getattr(s, 'vbeams', ()))
    img = cv2.resize(img, (eng.OUT_W, eng.OUT_H), interpolation=cv2.INTER_AREA)
    img = grade(img, LK, t)
    if LK['grain']:
        img = img + (_grain(eng.OUT_H, eng.OUT_W, t) * LK['grain'])[..., None]
    return (np.clip(img, 0, 1) * 255 + .5).astype(np.uint8)
eng.Scene.finish = finish3
