import numpy as np, math
from eng import *

SK = {'peach': '#f8c79a', 'tan': '#f0b583', 'dark': '#8a5a3b', 'pale': '#fbd9bb'}

def face_tex(p, ax, sg, base, h, tp):
    """front face = +z local (ax==2,sg>0). tp: expr params"""
    m = (ax == 2) & (sg > 0)
    if not m.any(): return base
    idx = np.nonzero(m)[0]
    u = p[idx, 0] / h[0]; v = p[idx, 1] / h[1]
    e = tp.get('expr', {})
    op = e.get('open', 1.0); br = e.get('brow', -0.6); bh = e.get('bh', 0.0)
    mo = e.get('mouth', 0.0); sm = e.get('smile', 0.0); mw = e.get('mw', 0.28)
    pup = e.get('pupil', 1.0); look = e.get('look', (0, 0)); big = e.get('big', 0.0)
    out = base[idx]
    ink = np.array([.10, .07, .09], f32)
    for sx in (-1, 1):
        cx = sx * .40; cy = .06
        # eye
        rx = .15 + .08 * big; ry = (.20 * op + .02) * (1 + .5 * big)
        d = ((u - cx) / rx) ** 2 + ((v - cy) / max(ry, .02)) ** 2
        if big > 0.01:
            white = d < 1.0
            out[white] = np.array([1, 1, 1], f32)
            dp = ((u - cx - look[0] * .06) / (rx * .5 * pup)) ** 2 + ((v - cy - look[1] * .06) / (max(ry, .02) * .5 * pup)) ** 2
            out[dp < 1] = ink
            ring = (d > .85) & (d < 1.1); out[ring] = ink
        else:
            eye = d < 1.0
            out[eye] = ink
            hl = ((u - cx - .045) / (rx * .35)) ** 2 + ((v - cy - ry * .35) / (max(ry, .02) * .3)) ** 2 < 1
            out[hl & eye] = np.array([1, 1, 1], f32)
        # glasses ring
        if tp.get('glasses'):
            gd = np.sqrt(((u - cx) / .30) ** 2 + ((v - cy) / .30) ** 2)
            out[(gd > .82) & (gd < 1.0)] = np.array([.12, .09, .1], f32)
        # brow: line from inner to outer, angle
        bx = (u - cx) * sx  # +outward
        ang = br * .6   # br<0 angry (inner lower)
        by = cy + .36 + bh * .15
        line = by + (-ang) * (bx) * -1.0 * 0 + ang * (-bx) * 0
        # inner end at bx=-0.17 ; outer at +0.17
        yb = by - br * (-bx) * .55 * -1  # slope
        yb = by - br * bx * .55
        dist = np.abs(v - yb)
        mb = (np.abs(bx) < .22) & (dist < .055 + .02 * abs(br))
        out[mb] = tp.get('browcol', np.array([.12, .08, .08], f32))
    # mouth
    mdx = u; mdy = v + .46
    if mo > .05:
        d = (mdx / (mw * (1 + .3 * mo))) ** 2 + (mdy / (.05 + .2 * mo)) ** 2
        out[d < 1] = np.array([.25, .05, .08], f32)
        tg = (mdx / (mw * (1 + .3 * mo))) ** 2 + ((mdy - .05 * mo) / (.04 + .1 * mo)) ** 2 < .8
        out[(mdy < -.02) & (d < 1) & (mdy > -.12 * mo)] = np.array([.9, .35, .4], f32)
    else:
        curve = sm * .12
        yy = -.46 + curve * (1 - (u / mw) ** 2) * (np.abs(u) < mw)
        mm = (np.abs(u) < mw) & (np.abs(v - yy) < .035)
        out[mm] = ink
    if tp.get('blush'):
        for sx in (-1, 1):
            bd = ((u - sx * .6) / .15) ** 2 + ((v + .22) / .08) ** 2 < 1
            out[bd] = out[bd] * .75 + np.array([1, .5, .5], f32) * .25
    base[idx] = out
    return base

def stripes_tex(p, ax, sg, base, h, tp):
    per = tp.get('per', .24)
    k = (np.floor((p[:, 1] + 10) / per).astype(int) % 2) == 0
    c2 = tp['c2']
    base[k] = c2
    return base

def vstripes_tex(p, ax, sg, base, h, tp):
    per = tp.get('per', .2)
    k = (np.floor((p[:, 0] + 10) / per).astype(int) % 2) == 0
    base[k] = tp['c2']; return base

def shirt_tex(p, ax, sg, base, h, tp):
    kind = tp.get('kind')
    m = (ax == 2) & (sg > 0)
    if kind == 'buttons':
        for yy in (.35, 0, -.35):
            d = ((p[:, 0]) / .05) ** 2 + ((p[:, 1] / h[1] - yy) / .08) ** 2
            base[m & (d < 1)] = np.array([1, 1, 1], f32)
        base[m & (p[:, 1] > h[1] * .78) & (np.abs(p[:, 0]) < h[0] * .5)] = np.array([1, 1, 1], f32)
    elif kind == 'hoodie':
        base[m & (np.abs(p[:, 0]) < h[0] * .42) & (p[:, 1] > -h[1] * .3)] = hexc('#ffd35e')
    elif kind == 'stripes':
        base = stripes_tex(p, ax, sg, base, h, tp)
    return base

def win_tex(p, ax, sg, base, h, tp):
    """building windows on vertical faces"""
    vert = ax != 1
    if not vert.any(): return base
    cw = tp.get('cw', 1.6); ch = tp.get('ch', 2.0)
    u = np.where(ax == 0, p[:, 2], p[:, 0]); v = p[:, 1] + h[1]
    fu = (u / cw) % 1.0; fv = (v / ch) % 1.0
    w = vert & (fu > .22) & (fu < .78) & (fv > .3) & (fv < .78)
    lit = ((np.floor(u / cw) * 7 + np.floor(v / ch) * 13) % 5) < tp.get('lit', 2)
    base[w & ~lit] = tp.get('wcol', hexc('#7fb4e6'))
    base[w & lit] = tp.get('lcol', hexc('#ffe9a0'))
    return base

def checker_fn(c1, c2, size=2.0):
    c1 = hexc(c1); c2 = hexc(c2)
    def f(x, z):
        k = ((np.floor(x / size) + np.floor(z / size)) % 2 == 0)
        return np.where(k[:, None], c1[None], c2[None]).astype(f32)
    return f

def road_fn(grass='#8fd36a', road='#5b6270', line='#f5e6a0', rw=6.0):
    g = hexc(grass); r = hexc(road); l = hexc(line)
    def f(x, z):
        col = np.broadcast_to(g[None], (len(x), 3)).copy()
        inr = np.abs(x) < rw
        col[inr] = r
        dash = inr & (np.abs(x) < .12) & ((np.floor(z / 2.5) % 2) == 0)
        col[dash] = l
        gs = (~inr) & (((np.floor(x / 3) + np.floor(z / 3)) % 2) == 0)
        col[gs] = col[gs] * .94
        return col
    return f

# ------------------------------------------------------------------
class Char:
    def __init__(s, name='x', skin='peach', hair='#6b3a22', hstyle='short', shirt='#f4a7c0', sleeve=None,
                 pants='#37578c', shoes='#f2c94c', kind=None, c2=None, accessory=None, scale=1.0, brow='#2a1a14', collar=False):
        s.__dict__.update(locals()); del s.__dict__['s']
        s.skinc = hexc(SK.get(skin, skin)); s.hairc = hexc(hair); s.shirtc = hexc(shirt)
        s.sleevec = hexc(sleeve or shirt); s.pantsc = hexc(pants); s.shoec = hexc(shoes)
        s.c2c = hexc(c2) if c2 else None

class Pose:
    def __init__(s, **k):
        s.p = (0, 0, 0); s.yaw = 0.; s.lean = 0.; s.roll = 0.; s.armL = (0., 0.); s.armR = (0., 0.)
        s.legL = 0.; s.legR = 0.; s.head = (0., 0., 0.); s.expr = {}; s.sc = 1.0; s.hop = 0.; s.crown = False
        s.cape = False; s.feethat = None; s.lie = 0.; s.prop = None; s.torsoyaw = 0.
        s.__dict__.update(k)

def draw_char(S, ch, po, lod=0):
    sc = ch.scale * po.sc
    P0 = np.array(po.p, f32)
    R0 = Ry(po.yaw) @ Rz(po.roll) @ Rx(po.lean + po.lie)
    def W(local, R=None):
        return P0 + (np.asarray(local, f32) * sc) @ R0.T, (R0 if R is None else R0 @ R)
    ident0 = S.nid; S.nid += 1
    # blob shadow
    if S.cam.pos[1] < 400:
        S.blobs.append((P0[0] + S.sun[0] * -.25 * sc, P0[2] + S.sun[2] * -.25 * sc, .85 * sc, .5))
    ex = po.expr
    hop = po.hop
    def bx(lc, h, color, r=.1, R=None, tex=None, tp=None, rim=0.0):
        c, RR = W(lc + np.array([0, hop, 0], f32), R)
        S.box(c, np.asarray(h, f32) * sc, RR, color, r=r * sc, tex=tex, tp=tp, ident=ident0, rim=rim)
    hip = np.array([0, .9, 0], f32)
    # legs
    legs = ((-1, po.legL), (1, po.legR)) if lod < 2 else ()
    if lod == 2:
        bx(np.array([0, .46, 0]), [.5, .46, .26], ch.pantsc, .1)
    for sx, ang in legs:
        R = Rx(ang)
        piv = np.array([sx * .26, .92, 0], f32)
        c = piv + R @ np.array([0, -.44, 0], f32)
        bx(c, [.23, .46, .26], ch.pantsc, .1 if lod == 0 else .06, R)
        if lod == 0:
            cs = piv + R @ np.array([0, -.82, .04], f32)
            bx(cs, [.24, .13, .3], ch.shoec, .08, R)
        if po.feethat is not None and lod < 2:
            cs = piv + R @ np.array([0, -.86, .06], f32)
            bx(cs, [.27, .1, .33], po.feethat, .07, R)
            bx(cs + R @ np.array([0, .13, 0], f32), [.07, .07, .07], '#ffffff', .07, R)
    # torso
    Rt = Ry(po.torsoyaw)
    ttex = shirt_tex if ch.kind else None
    tp = {'kind': ch.kind, 'c2': ch.c2c, 'per': .2}
    bx(np.array([0, 1.4, 0]), [.5, .5, .27], ch.shirtc, .12, Rt, tex=ttex, tp=tp)
    if lod == 0 and ch.kind == 'buttons':
        pass
    # arms
    for sx, (pit, rol) in (((-1, po.armL), (1, po.armR)) if lod < 2 else ()):
        R = Rt @ Rz(rol * sx * -1) @ Rx(pit)
        piv = np.array([sx * .7, 1.76, 0], f32)
        c1 = piv + R @ np.array([0, -.2, 0], f32)
        sl = ch.sleevec
        bx(c1, [.2, .22, .26], sl, .1, R, tex=(vstripes_tex if ch.kind == 'stripes' else None), tp={'c2': ch.c2c, 'per': .2} )
        c2 = piv + R @ np.array([0, -.6, 0], f32)
        if lod == 0: bx(c2, [.19, .2, .22], ch.skinc, .09, R)
        else: bx(c1 + R @ np.array([0, -.2, 0], f32), [.2, .42, .26], sl, .06, R)
    # prop in right hand
    if po.prop and lod == 0:
        R = Rt @ Rz(po.armR[1] * -1) @ Rx(po.armR[0])
        piv = np.array([.7, 1.76, 0], f32)
        hand = piv + R @ np.array([0, -.62, .1], f32)
        if po.prop == 'cane':
            bx(hand + np.array([0, -.35, 0], f32), [.05, .6, .05], '#7a4a24', .03)
            bx(hand + np.array([0, .3, 0], f32), [.09, .06, .06], '#7a4a24', .03)
        elif po.prop == 'gavel':
            bx(hand + R @ np.array([0, .12, 0], f32), [.05, .26, .05], '#6b4423', .03, R)
            bx(hand + R @ np.array([0, .42, 0], f32), [.28, .13, .15], '#8a5a2b', .05, R)
        elif po.prop == 'bell':
            bx(hand + R @ np.array([0, .2, 0], f32), [.18, .2, .18], '#ffd23f', .1, R, rim=.2)
    # head
    hy, hp, hr = po.head
    Rh = Ry(hy) @ Rx(hp) @ Rz(hr) @ Rt
    neck = np.array([0, 1.95, 0], f32)
    hc = neck + Rh @ np.array([0, .42, 0], f32)
    hh = np.array([.40, .38, .38], f32)
    glass = ch.accessory == 'otto'
    tpf = {'expr': ex, 'glasses': glass, 'browcol': ch.hairc * .6 if ch.accessory == 'pepper' else None, 'blush': ex.get('blush')}
    if tpf['browcol'] is None: tpf['browcol'] = np.array([.12, .08, .08], f32)
    if ch.accessory == 'pepper': tpf['browcol'] = hexc('#b8b8c0')
    bx(hc, hh, ch.skinc, .22 if lod == 0 else .12, Rh, tex=face_tex if lod < 2 else None, tp=tpf)
    # hair
    hs = ch.hstyle
    def hb(off, h, col, r=.1):
        bx(hc + Rh @ np.asarray(off, f32), h, col, r, Rh)
    hc_col = ch.hairc
    if hs != 'none' and lod == 2:
        hb([0, .44, -.04], [.43, .13, .40], hc_col, .06)
    elif hs != 'none':
        if hs in ('short', 'spike', 'sweep', 'bun', 'bunblond', 'wig', 'cap', 'gray'):
            hb([0, .44, -.04], [.43, .13, .40], hc_col, .1)       # top
            hb([0, .08, -.33], [.41, .38, .09], hc_col, .08)          # back
            hb([-.42, .2, -.08], [.05, .2, .3], hc_col, .03); hb([.42, .2, -.08], [.05, .2, .3], hc_col, .03)
        if hs in ('short', 'bun', 'bunblond', 'gray'):
            hb([0, .53, .2], [.38, .06, .16], hc_col, .05)
        if hs == 'spike':
            hb([0, .62, .1], [.40, .12, .28], hc_col, .1)
        if hs == 'sweep':
            hb([.05, .58, .0], [.46, .12, .42], hc_col, .12)
        if hs in ('bun', 'bunblond', 'gray'):
            hb([0, .78, -.14], [.17, .17, .17], hc_col, .17)
        if hs == 'wig':
            hb([0, .72, -.04], [.52, .24, .5], hc_col, .2); hb([-.5, .1, -.05], [.14, .5, .3], hc_col, .12); hb([.5, .1, -.05], [.14, .5, .3], hc_col, .12)
            for sx in (-1, 1): hb([sx * .5, -.3, -.05], [.14, .12, .22], hc_col, .12)
    if ch.accessory == 'otto':
        hb([0, .64, -.03], [.46, .17, .43], '#3fae5a', .15)
        hb([0, .50, -.03], [.47, .05, .44], '#2f8f47', .04)
        hb([0, .96, -.03], [.14, .14, .14], '#ff9a2e', .14)
    if ch.accessory == 'cap':
        hb([0, .55, -.03], [.43, .13, .41], '#d94a3a', .1)
        hb([0, .48, -.46], [.30, .04, .17], '#d94a3a', .03)
    if po.crown:
        crown = '#ffd23f'
        hb([0, .80 if ch.accessory != 'otto' else 1.10, 0], [.32, .1, .3], crown, .05)
        for dx in (-.24, 0, .24):
            hb([dx, .96 if ch.accessory != 'otto' else 1.26, 0], [.07, .1, .07], crown, .03)
    if po.cape:
        c, RR = W(np.array([0, 1.15, -.34 - hop * 0]), None)
        S.box(c, np.array([.62, .95, .05], f32) * sc, RR @ Rx(.08), hexc('#c8232c'), r=.04 * sc, ident=ident0)
        c, RR = W(np.array([0, 1.95, -.2]), None)
        S.box(c, np.array([.76, .08, .22], f32) * sc, RR, hexc('#f4f0ea'), r=.04 * sc, ident=ident0)
    if ch.collar:
        c, RR = W(np.array([0, 1.94, .0]), None)
        S.box(c, np.array([.3, .06, .22], f32) * sc, RR, hexc('#ffffff'), r=.03 * sc, ident=ident0)

# ------------------------------------------------------------------
def cast():
    C = {}
    C['girl'] = Char('girl', 'peach', '#4a2c1e', 'bun', '#f6a9c3', None, '#37578c', '#f2c94c')
    C['ginger'] = Char('ginger', 'peach', '#f08a3c', 'spike', '#52b6ac', None, '#4f5b66', '#a8643a', kind='stripes', c2='#bfeee8')
    C['kid'] = Char('kid', 'peach', '#5b3a24', 'short', '#243556', None, '#b9b9bd', '#4a3a34', scale=.82)
    C['red'] = Char('red', 'dark', '#6b4528', 'short', '#e45a45', None, '#f4f4f6', '#3f5fae', kind='buttons', collar=True)
    C['blond'] = Char('blond', 'peach', '#f7c846', 'bunblond', '#ff9440', None, '#f6e7bf', '#3a5ea8', kind='hoodie')
    C['black'] = Char('black', 'peach', '#161616', 'sweep', '#c9a1e0', None, '#2b3050', '#7a4a2a')
    C['otto'] = Char('otto', 'peach', '#6b3a22', 'short', '#3b4a7a', None, '#3d3f4d', '#c8522e', accessory='otto')
    C['pepper'] = Char('pepper', 'pale', '#c8c8d0', 'gray', '#f09ab4', None, '#7f6a8a', '#5a4a52', accessory='pepper', scale=.9)
    C['timmy'] = Char('timmy', 'peach', '#6b3a22', 'short', '#2f4fa0', None, '#8a6a4a', '#d94a3a', kind='stripes', c2='#f0f0f0', accessory='cap', scale=.62)
    C['judge'] = Char('judge', 'tan', '#f4f4f8', 'wig', '#1b1b22', None, '#1b1b22', '#111111', collar=True, scale=1.05)
    return C

CROWD_KEYS = ['girl', 'ginger', 'kid', 'red', 'blond', 'black']


def img_tex(p, ax, sg, base, h, tp):
    im = tp['img']; fmask = (ax == tp.get('axis', 2)) & (sg == tp.get('sgn', 1))
    if not fmask.any(): return base
    ih, iw = im.shape[:2]
    if tp.get('axis', 2) == 2:
        u = p[:, 0] / h[0]; v = p[:, 1] / h[1]
    else:
        u = p[:, 2] / h[2]; v = p[:, 1] / h[1]
    px = np.clip(((u + 1) * .5 * iw).astype(int), 0, iw - 1); py = np.clip(((1 - v) * .5 * ih).astype(int), 0, ih - 1)
    col = im[py, px]
    a = col[:, 3:4] if col.shape[1] == 4 else 1.0
    rgb = col[:, :3]
    base = np.where(fmask[:, None], base * (1 - a) + rgb * a, base)
    return base


# ================= v3 override: smooth round characters =================
import char as _C
_MAP = {'girl': 'c6', 'ginger': 'c2', 'kid': 'kid', 'red': 'c5', 'blond': 'c4', 'black': 'c3',
        'otto': 'otto', 'pepper': 'pepper', 'timmy': 'timmy', 'judge': 'judge'}
K_SCALE = 1.29
def draw_char(S, ch, po, lod=0):
    name = getattr(po, 'vname', None) or _MAP.get(ch.name, 'c1')
    e = dict(po.expr or {})
    ex = dict(open=e.get('open', 1.0), brow=e.get('brow', 0.0), mouth=e.get('mouth', 0.0), smile=e.get('smile', 0.3),
              pupil=e.get('pupil', 1.0), cheek=e.get('blush', 0))
    if e.get('big', 0) > .3: ex['open'] = max(ex['open'], 1.2); ex['pupil'] = min(ex['pupil'], .8)
    if ex['open'] < .12: ex['open'] = 0
    if ex['mouth'] > .5 and ex['smile'] > .5: ex['cheek'] = 1
    def adir(pit, rol, sx):
        d = Rz(rol * sx * -1) @ Rx(pit) @ np.array([0, -1, 0], f32)
        return d
    p = dict(pos=tuple(po.p), yaw=po.yaw, lean=po.lean + po.lie, roll=po.roll, sc=po.sc * K_SCALE * (ch.scale / max(_C.CAST.get(name, {}).get('scale', 1.0), .1)) ** 0 ,
             legL=-po.legL, legR=-po.legR, kneeL=max(0, po.legL) * .5, kneeR=max(0, po.legR) * .5,
             armdirL=adir(po.armL[0], po.armL[1], -1), armdirR=adir(po.armR[0], po.armR[1], 1), elbow=.15,
             head=tuple(po.head), torso=(po.torsoyaw, 0), bob=po.hop / K_SCALE, crown=po.crown, cape=po.cape,
             expr='neutral', ex=ex, look=tuple(e.get('look', (0, 0))), feethat=po.feethat)
    if po.prop in ('gavel', 'bell'): p['prop'] = po.prop
    if po.lie: p['bob'] = 0
    _C.build(S.rs, name, p, lod=lod)
