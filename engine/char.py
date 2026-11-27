import math, numpy as np
from r3 import *

# ---------------- textures ----------------
def tex_rib(lp, n, col, tp, sz):
    # vertical ribs on ellipsoid (lp in unit sphere space)
    a = np.arctan2(lp[:, 0], lp[:, 2])
    k = (np.sin(a * tp.get('n', 22)) * .5 + .5)
    return col * (.86 + .14 * k)[:, None]

def tex_hstripe(lp, n, col, tp, sz):
    y = lp[:, 1] if lp.shape[1] == 3 else lp[:, 0]
    k = (np.floor((y + 3) * tp.get('f', 4)) % 2) == 0
    col[k] = tp['c2']; return col

def tex_vstripe_box(lp, n, col, tp, sz):
    k = (np.floor((lp[:, 0] + 50) * tp.get('f', 2)) % 2) == 0
    col[k] = tp['c2']; return col

def tex_plaid(lp, n, col, tp, sz):
    a = (np.floor((lp[:, 0] + 3) * 5) % 2); b = (np.floor((lp[:, 1] + 3) * 5) % 2)
    k = (a + b)
    return col * (1 - .18 * k)[:, None]

def tex_buttons(lp, n, col, tp, sz):
    m = (np.abs(lp[:, 0]) < .06) & (lp[:, 2] > .8)
    yy = (lp[:, 1] * 4) % 1
    col[m & (yy > .3) & (yy < .7)] = hexc('#ffffff'); return col

# ---------------- cast ----------------
BASE = dict(skin='#ffd0ac', top='#24345e', top_tex=None, top_tp=None, pants='#3d5a8a', shoes='#5a3a24', sole='#f2f2f2',
            hair='#6b3d24', hairstyle='short', hat=None, pom=None, glasses=False, mustache=False, beard=False,
            cap=None, wig=False, bun=False, ponytail=False, pigtails=False, cane=False, scale=1.0, girth=1.0,
            head_r=1.0, collar=None, tie=None, dress=None, gloves=None)

CAST = {
 'otto':   dict(top='#22325c', pants='#6b4a32', shoes='#8a4a26', hair='#6b3d24', hat='#3c9a4e', pom='#ff8a2a', glasses=True),
 'pepper': dict(top='#f39bb9', top_tex=tex_rib, top_tp={'n': 30}, pants='#7a5a8a', shoes='#5a4a52', hair='#e6e6ee', hairstyle='bun_gray',
                bun=True, glasses=True, cane=True, scale=.86, skin='#ffd6b8'),
 'timmy':  dict(top='#2f56b8', top_tex=tex_hstripe, top_tp={'c2': hexc('#f2f2f2'), 'f': 5}, pants='#8a6a4a', shoes='#d94a3a',
                cap='#d93a32', scale=.68, head_r=1.08),
 'judge':  dict(top='#1d1d26', pants='#1d1d26', shoes='#141414', skin='#f4c39a', hair='#f4f4f8', wig=True, collar='#ffffff',
                tie='#c8232c', scale=1.04, girth=1.08, mustache=True),
 'c9':     dict(top='#ffd35a', pants='#4a4a5a', shoes='#c8323a', hair='#b8562a', hairstyle='long', scale=.95),
 'c10':    dict(top='#3fae8a', top_tex=tex_plaid, pants='#3a3a48', shoes='#5a3a24', hair='#2a1a14', beard=True, mustache=True, girth=1.15, scale=1.05),
 'c11':    dict(top='#ff8fb0', pants='#6a8ad0', shoes='#ffffff', hair='#ffe08a', pigtails=True, scale=.72, head_r=1.08),
 'c12':    dict(top='#8a6ad0', top_tex=tex_rib, pants='#4a3a5a', shoes='#3a2a2a', hair='#d8d8de', hairstyle='bun_gray', bun=True, glasses=True, scale=.88),
 'c13':    dict(top='#4a8ad0', pants='#e0d4b8', shoes='#7a4a2a', hair='#141414', hairstyle='spiky', skin='#8a5a3a', scale=1.02),
 'c14':    dict(top='#e86a3a', top_tex=tex_hstripe, top_tp={'c2': hexc('#ffd0b0'), 'f': 4}, pants='#2a4a3a', shoes='#f2f2f2', hair='#5a3a24', cap='#2f8fd0', scale=.78),
 'c15':    dict(top='#f4f4f4', pants='#5a6a8a', shoes='#222222', hair='#3a2416', hairstyle='long', skin='#c88a5c', glasses=True),
 'c16':    dict(top='#6ac24a', pants='#5a4a3a', shoes='#a8643a', hair='#e8b860', hairstyle='short', girth=1.18, mustache=True),
 'dad':    dict(top='#3f8a3e', top_tex=tex_plaid, pants='#c9b48a', shoes='#5a3a24', hair='#6b4026', mustache=True, girth=1.12),
 'mom':    dict(top='#ffcc3a', top_tex=tex_rib, top_tp={'n': 26}, pants='#4a6ea8', shoes='#e05a6a', hair='#c8642a', ponytail=True),
 'sis':    dict(top='#ff9ec6', pants='#ff9ec6', dress=True, shoes='#ff6fa0', hair='#7a4a2a', pigtails=True, scale=.62, head_r=1.1),
 'kid':    dict(top='#243556', pants='#b9b9bd', shoes='#4a3a34', hair='#5b3a24', scale=.8, head_r=1.06),
 'c1':     dict(top='#ff6b5a', pants='#3a4a6a', shoes='#f2f2f2', hair='#2a1a14', hairstyle='short'),
 'c2':     dict(top='#5ac8b8', top_tex=tex_hstripe, top_tp={'c2': hexc('#c8f4ec'), 'f': 5}, pants='#55606a', shoes='#a8643a', hair='#f08a3c', hairstyle='spiky'),
 'c3':     dict(top='#b98ae0', pants='#2b3050', shoes='#7a4a2a', hair='#1a1a1a', hairstyle='long', skin='#f2c29a'),
 'c4':     dict(top='#ff9a3c', pants='#f6e7bf', shoes='#3a5ea8', hair='#f7c846', bun=True, hairstyle='bun'),
 'c5':     dict(top='#e85a4a', top_tex=tex_buttons, pants='#f4f4f6', shoes='#3f5fae', hair='#3a2416', skin='#a8704a', hairstyle='short'),
 'c6':     dict(top='#f6a9c3', pants='#37578c', shoes='#f2c94c', hair='#4a2c1e', bun=True, hairstyle='bun'),
 'c7':     dict(top='#ffffff', pants='#2a3a5a', shoes='#222222', hair='#8a5a3a', cap='#ffd23f', skin='#c88a5c'),
 'c8':     dict(top='#7ac8ff', pants='#5a4a3a', shoes='#d0d0d0', hair='#d8d8d8', hairstyle='bald', mustache=True, glasses=True, girth=1.1),
}
CROWD = ['c1', 'c2', 'c3', 'c4', 'c5', 'c6', 'c7', 'c8', 'c9', 'c10', 'c11', 'c12', 'c13', 'c14', 'c15', 'c16', 'dad', 'mom', 'sis']

# ---------------- expressions ----------------
EXP = {
 'neutral': dict(open=1, brow=0, mouth=0, smile=.35),
 'smile':   dict(open=1, brow=.15, mouth=0, smile=1),
 'happy':   dict(open=1, brow=.4, mouth=.55, smile=1, cheek=1),
 'laugh':   dict(open=.15, brow=.5, mouth=.85, smile=1, cheek=1),
 'shock':   dict(open=1.25, brow=1, mouth=.9, smile=0, pupil=.75),
 'worry':   dict(open=1.05, brow=.8, mouth=.15, smile=-.6, pupil=.9),
 'angry':   dict(open=.85, brow=-1, mouth=0, smile=-.7),
 'shout':   dict(open=1.0, brow=-1, mouth=1, smile=-.2),
 'smug':    dict(open=.55, brow=-.3, mouth=0, smile=1.1),
 'sleep':   dict(open=0, brow=.1, mouth=.25, smile=.2),
 'focus':   dict(open=.75, brow=-.8, mouth=0, smile=-.3),
 'squint':  dict(open=.3, brow=-.7, mouth=0, smile=-.6),
 'cry':     dict(open=.25, brow=.9, mouth=.7, smile=-.8, tears=1),
 'oops':    dict(open=1.15, brow=.8, mouth=.35, smile=-.8, pupil=.8),
 'proud':   dict(open=.85, brow=.3, mouth=.6, smile=1.2, cheek=1),
 'frozen':  dict(open=1.0, brow=-.4, mouth=0, smile=0),
}

MATS = {}
def M(col, gloss=.12, emis=0., tex=None, sss=0., tp=None):
    key = (col if isinstance(col, str) else tuple(np.round(col, 3)), gloss, emis, tex, sss, id(tp) if tp else 0)
    if key not in MATS: MATS[key] = Mat(col, gloss, emis, tex, sss, tp)
    return MATS[key]

def build(S, name, pose, lod=0):
    """append primitives of character `name` with `pose` to scene S"""
    c = dict(BASE); c.update(CAST[name])
    p = pose
    sc = c['scale'] * p.get('sc', 1.0); g = c['girth']
    P0 = np.asarray(p.get('pos', (0, 0, 0)), f32)
    R0 = Ry(p.get('yaw', 0)) @ Rz(p.get('roll', 0)) @ Rx(p.get('lean', 0))
    bob = p.get('bob', 0.)
    def W(v): return P0 + (R0 @ (np.asarray(v, f32) + V(0, bob, 0))) * sc
    def RR(R=None): return R0 if R is None else R0 @ R
    sk = M(c['skin'], .18, sss=1.)
    top = M(c['top'], .08, tex=c['top_tex'], tp=c['top_tp'])
    pants = M(c['pants'], .1); shoes = M(c['shoes'], .45); sole = M(c['sole'], .2)
    hair = M(c['hair'], .3)
    # ---- legs
    hipy = .72
    for sx, a, kn in ((-1, p.get('legL', 0), p.get('kneeL', 0)), (1, p.get('legR', 0), p.get('kneeR', 0))):
        hp = V(sx * .17 * g, hipy, 0)
        d1 = V(0, -math.cos(a), math.sin(a))
        knee = hp + d1 * .33
        a2 = a - kn
        d2 = V(0, -math.cos(a2), math.sin(a2))
        ank = knee + d2 * .3
        if c['dress'] is None:
            S.cap(W(hp), W(knee), .13 * sc * g, pants)
            S.cap(W(knee), W(ank), .12 * sc, pants)
        else:
            S.cap(W(hp), W(knee), .09 * sc, sk); S.cap(W(knee), W(ank), .085 * sc, sk)
        if lod < 2:
            fo = ank + V(0, -.04, .07)
            S.ell(W(fo), V(.14, .1, .2) * sc, shoes, RR(Rx(-a2 * .5)))
            S.ell(W(fo + V(0, -.06, 0)), V(.145, .04, .205) * sc, sole, RR(Rx(-a2 * .5)))
            if p.get('feethat') is not None:
                S.ell(W(fo + V(0, .08, 0)), V(.2, .15, .25) * sc, M(p['feethat'], .15), RR(Rx(-a2 * .5)))
                S.ell(W(fo + V(0, -.02, 0)), V(.26, .04, .3) * sc, M(p['feethat'], .15), RR(Rx(-a2 * .5)))
    # ---- torso
    if c['dress']:
        S.ell(W(V(0, .78, 0)), V(.42, .32, .38) * sc, top)
    else:
        S.ell(W(V(0, .76, 0)), V(.32 * g, .16, .25 * g) * sc, pants)
    ty = p.get('torso', (0, 0))
    Rt = Ry(ty[0]) @ Rx(ty[1])
    S.ell(W(V(0, 1.02, 0)), V(.38 * g, .4, .3 * g) * sc, top, RR(Rt))
    if c['collar'] and lod < 2:
        S.ell(W(V(0, 1.36, .05)), V(.2, .07, .16) * sc, M(c['collar'], .1), RR(Rt))
    if c['tie'] and lod < 2:
        S.ell(W(V(0, 1.18, .28)), V(.05, .14, .03) * sc, M(c['tie'], .3), RR(Rt))
    # ---- arms (shoulder: fwd, out ; elbow)
    for sx, arm in ((-1, p.get('armL', (0, .15, 0))), (1, p.get('armR', (0, .15, 0)))):
        fw, out, el = (arm + (0,))[:3]
        sh = Rt @ V(sx * .35 * g, 1.25, 0)
        d = V(sx * math.sin(out), -math.cos(out) * math.cos(fw), math.cos(out) * math.sin(fw))
        ad = p.get('armdirL' if sx < 0 else 'armdirR')
        if ad is not None: d = np.asarray(ad, f32); el = p.get('elbow', .25)
        d = d / np.linalg.norm(d)
        elb = sh + Rt @ d * .3
        # elbow bends forward/up
        d2 = d * math.cos(el) + V(0, 0, 1) * math.sin(el) if el else d
        d2 = d2 / np.linalg.norm(d2)
        wr = elb + Rt @ d2 * .26
        S.cap(W(sh), W(elb), .105 * sc, top)
        S.cap(W(elb), W(wr), .095 * sc, top)
        S.ell(W(wr + Rt @ d2 * .07), V(.1, .11, .1) * sc, M(c['gloves'], .2) if c['gloves'] else sk)
        if sx == 1 and c['cane'] and p.get('cane', True):
            hnd = wr + Rt @ d2 * .07
            S.cap(W(hnd), W(V(float(hnd[0]) + .05, .0, float(hnd[2]) + .12)), .035 * sc, M('#7a4a24', .3))
            S.cap(W(hnd + V(-.12, .04, 0)), W(hnd + V(.02, .04, 0)), .04 * sc, M('#7a4a24', .3))
        if sx == 1 and p.get('prop') and lod < 2:
            hnd = wr + Rt @ d2 * .12
            pr = p['prop']
            if pr == 'gavel':
                S.cap(W(hnd), W(hnd + d2 * -.0 + V(0, .35, 0)), .035 * sc, M('#6b4423', .3))
                S.cap(W(hnd + V(-.14, .38, 0)), W(hnd + V(.14, .38, 0)), .09 * sc, M('#8a5a2b', .35))
            elif pr == 'bell':
                S.cap(W(hnd), W(hnd + V(0, .18, 0)), .03 * sc, M('#6b4423', .3))
                S.ell(W(hnd + V(0, .34, 0)), V(.16, .17, .16) * sc, M('#ffcf33', .8))
            elif pr == 'mic':
                S.cap(W(hnd), W(hnd + V(0, .25, .05)), .04 * sc, M('#222222', .5))
                S.ell(W(hnd + V(0, .32, .06)), V(.08, .08, .08) * sc, M('#666666', .6))
            elif pr == 'shoe':
                S.ell(W(hnd + V(0, .1, .05)), V(.15, .1, .21) * sc, M(c['shoes'], .45))
    # ---- head
    hy, hpch, hr = p.get('head', (0, 0, 0))
    Rh = Rt @ Ry(hy) @ Rx(hpch) @ Rz(hr)
    hr_ = c['head_r']
    hc = V(0, 1.82 + .02, 0) + (Rt @ V(0, 0, 0))
    def H(v): return W(hc + Rh @ (np.asarray(v, f32) * hr_))
    def HR(R=None): return RR(Rh if R is None else Rh @ R)
    hs = sc * hr_
    CH = p.get('chad', 0) > .5
    if CH: _chad_head(S, c, p, H, HR, hs, sk, lod)
    else: S.ell(H(V(0, 0, 0)), V(.52, .48, .47) * hs, sk, HR())
    for sx in (-1, 1):
        S.ell(H(V(sx * .5, -.04, -.02)), V(.07, .11, .08) * hs, sk, HR())       # ears
    if lod >= 2:
        _hair(S, c, H, HR, hs, hair, lod); return
    e = EXP.get(p.get('expr', 'neutral'), EXP['neutral']).copy(); e.update(p.get('ex', {}))
    op = e.get('open', 1) * (0.05 if p.get('blink') else 1)
    look = p.get('look', (0, 0)); pup = e.get('pupil', 1)
    if not CH: S.ell(H(V(0, -.07, .47)), V(.085, .07, .065) * hs, sk, HR())               # nose
    wh = M('#ffffff', .6); ink = M('#1d1414', .7); irisc = M(p.get('iris', '#4a2c1e'), .7); hl = M('#ffffff', 0, 1.)
    for sx in (-1, 1):
        ec = V(sx * .19, .03, .37) if not CH else V(sx * .18, .06, .4)
        ry = .145 * min(op, 1.3) * (.62 if CH else 1)
        if CH:
            _chad_eye(S, c, p, H, HR, hs, sk, ec, sx, op, look, irisc, ink, hl)
        elif op > .08:
            S.ell(H(ec), V((.125 + .02 * (op > 1.1)) * (.82 if CH else 1), ry, .1) * hs, wh, HR())
            pc = ec + V(look[0] * .035, look[1] * .03, .075)
            S.ell(H(pc), V(.085 * pup * (.8 if CH else 1), min(.1 * pup, ry * .9), .04) * hs, irisc, HR())
            S.ell(H(pc + V(0, 0, .012)), V(.055 * pup * (.8 if CH else 1), min(.065 * pup, ry * .6), .036) * hs, ink, HR())
            if not p.get('dead'): S.ell(H(pc + V(.03, .035, .03)), V(.025, .025, .015) * hs, hl, HR())
        elif not CH:  # closed eye: thin dark arc
            S.cap(H(ec + V(-.09, .0, .09)), H(ec + V(.09, .0, .09)), .018 * hs, ink)
        br = e.get('brow', 0)
        yb = .215 + .04 * max(br, 0) + (.02 if op > 1.1 else 0)
        inner = yb + (.04 * br if br > 0 else .07 * br)
        outer = yb - (.02 * br if br > 0 else 0)
        bm = M(c['hair'] if c['hair'] != '#f4f4f8' else '#cfcfd6', .2)
        if CH:
            S.cap(H(V(sx * .06, .14, .5)), H(V(sx * .17, .19, .5)), .048 * hs, bm)
            S.cap(H(V(sx * .17, .19, .5)), H(V(sx * .33, .2, .43)), .036 * hs, bm)
        else:
            S.cap(H(V(sx * .07, inner, .46)), H(V(sx * .3, outer, .42)), .028 * hs, bm)
        if e.get('cheek') and not CH:
            S.ell(H(V(sx * .3, -.14, .38)), V(.09, .05, .05) * hs, M('#ff8f8f', .1, .45), HR())
        if e.get('tears') and op < .5:
            S.ell(H(V(sx * .26, -.08 - (p.get('t', 0) * 1.3 % .3), .42)), V(.04, .06, .03) * hs, M('#7fd4ff', .9, .5), HR())
    # mouth
    mo = e.get('mouth', 0); smv = e.get('smile', 0)
    if CH: pass
    elif mo > .08:
        # flat mouth painted on the face: thin discs tangent to the head surface
        def surf(x, y):
            z = .47 * math.sqrt(max(1 - (x / .52) ** 2 - (y / .48) ** 2, .02))
            ang = math.atan2(-y / .48 ** 2, z / .47 ** 2)
            return V(x, y, z), Rx(ang)
        my = -.26 - .02 * mo
        pc, Rm = surf(0, my)
        mw = .12 + .03 * max(smv, 0); mh = .025 + .085 * mo
        S.ell(H(pc + Rm @ V(0, 0, .002)), V(mw, mh, .012) * hs, M('#4a1218', .35), HR(Rm))
        if mo > .3:
            S.ell(H(pc + Rm @ V(0, mh * .62, .008)), V(mw * .7, mh * .22, .01) * hs, M('#ffffff', .4), HR(Rm))
        S.ell(H(pc + Rm @ V(0, -mh * .45, .009)), V(mw * .6, mh * .38, .01) * hs, M('#ff6f7f', .35), HR(Rm))
    else:
        # line mouth bent by smile
        pts = []
        for k in range(9):
            u = (k / 8) * 2 - 1
            yv = -.27 + smv * .055 * (u * u - 1) * -1 * -1
            pts.append(V(u * .12, yv, math.sqrt(max(.47 ** 2 - (u * .12) ** 2 - yv ** 2 * .9, .01)) + .005))
        for k in range(8):
            S.cap(H(pts[k]), H(pts[k + 1]), .02 * hs, M('#5a1a22', .3))
    _face_extras(S, c, p, e, H, HR, hs, sk, W, RR, sc, g, lod)
    if c['mustache'] and CH:
        mm = M(c['hair'] if c['hair'] != '#e6e6ee' else '#d0d0d0', .2)
        for sx in (-1, 1):
            S.cap(H(V(sx * .01, -.235, .5)), H(V(sx * .12, -.245, .47)), .03 * hs, mm)
            S.cap(H(V(sx * .12, -.245, .47)), H(V(sx * .18, -.215, .43)), .02 * hs, mm)
    elif c['mustache']:
        for sx in (-1, 1):
            S.ell(H(V(sx * .1, -.17, .45)), V(.12, .05, .05) * hs, M(c['hair'] if c['hair'] != '#e6e6ee' else '#d0d0d0', .2), HR(Rz(sx * -.25)))
    if c['glasses']:
        gm = M('#2a2020', .6)
        for sx in (-1, 1):
            ce = V(sx * .2, .03, .48); prev = None
            for k in range(17):
                a = k / 16 * 2 * math.pi
                q = ce + V(math.cos(a) * .15, math.sin(a) * .14, 0)
                if prev is not None: S.cap(H(prev), H(q), .016 * hs, gm)
                prev = q
            S.cap(H(V(sx * .35, .04, .46)), H(V(sx * .49, .06, .1)), .013 * hs, gm)
        S.cap(H(V(-.05, .05, .5)), H(V(.05, .05, .5)), .015 * hs, gm)
    _hair(S, c, H, HR, hs, hair, lod)
    if p.get('crown'):
        cm = M('#ffc928', .85)
        top_y = .62 if not c['hat'] else .98
        if c['cap']: top_y = .7
        if c['wig']: top_y = .82
        ce = V(0, top_y, -.02)
        for k in range(10):
            a1 = k / 10 * 2 * math.pi; a2 = (k + 1) / 10 * 2 * math.pi
            S.cap(H(ce + V(math.cos(a1) * .3, 0, math.sin(a1) * .3)), H(ce + V(math.cos(a2) * .3, 0, math.sin(a2) * .3)), .06 * hs, cm)
        for k in range(5):
            a = k / 5 * 2 * math.pi + .3
            S.cap(H(ce + V(math.cos(a) * .3, 0, math.sin(a) * .3)), H(ce + V(math.cos(a) * .27, .2, math.sin(a) * .27)), .045 * hs, cm)
            S.ell(H(ce + V(math.cos(a) * .27, .24, math.sin(a) * .27)), V(.05, .05, .05) * hs, M('#ff3a5a', .9))
    if p.get('cape'):
        S.ell(W(V(0, .95, -.3)), V(.5, .62, .1) * sc, M('#c8232c', .25), RR(Rx(.12)))
        S.ell(W(V(0, 1.4, -.12)), V(.5, .1, .3) * sc, M('#f6f0e6', .1), RR())

def _chad_eye(S, c, p, H, HR, hs, sk, ec, sx, op, look, irisc, ink, hl):
    """small almond eye, deep-set under a heavy lid"""
    sock = M(_shade(c['skin'], .82), .12)
    S.ell(H(ec + V(0, .01, -.02)), V(.13, .075, .06) * hs, sock, HR())          # socket shadow
    o = min(max(op, .3), 1.1)
    S.ell(H(ec + V(0, -.005, .03)), V(.105, .058 * o + .006, .04) * hs, M('#f4eee8', .4), HR())   # white (almond)
    pc = ec + V(look[0] * .025, -.004, .058)
    S.ell(H(pc), V(.055, .056 * min(1, o + .1), .012) * hs, irisc, HR())
    S.ell(H(pc + V(0, 0, .006)), V(.024, .024 * min(1, o + .1), .01) * hs, ink, HR())
    if not p.get('dead'): S.ell(H(pc + V(.014, .014, .012)), V(.009, .009, .005) * hs, hl, HR())
    S.ell(H(ec + V(0, .06, .045)), V(.11, .035, .045) * hs, sk, HR(Rz(sx * .08)))   # heavy upper lid
    S.cap(H(ec + V(-.1, .022, .07)), H(ec + V(.1, .032, .07)), .009 * hs, M('#2a1a14', .4))   # lash line
    S.cap(H(ec + V(-.07, -.05, .06)), H(ec + V(.07, -.045, .06)), .007 * hs, M(_shade(c['skin'], .75), .2))  # lower lid

def _chad_head(S, c, p, H, HR, hs, sk, lod):
    """realistic-ish 'gigachad': square wide jaw block, cheekbones, deep-set eyes, long straight nose, natural lips, cleft chin."""
    dk = M(_shade(c['skin'], .86), .12); dk2 = M(_shade(c['skin'], .7), .15)
    lipu = M('#b8706a', .3); lipl = M('#d08a80', .35)
    S.ell(H(V(0, .1, -.02)), V(.47, .5, .46) * hs, sk, HR())                 # cranium
    r = .12
    S.ell(H(V(0, -.3, .1)), V(.4, .34, .33) * hs, sk, HR())                  # filler
    for sx in (-1, 1):
        for sz in (-1, 1):
            S.cap(H(V(sx * (.4 - r), 0, .1 + sz * (.3 - r))), H(V(sx * (.36 - r), -.6 + r, .1 + sz * (.3 - r))), r * hs, sk)
        S.cap(H(V(sx * (.36 - r), -.6 + r, .1 - (.3 - r))), H(V(sx * (.36 - r), -.6 + r, .1 + (.3 - r))), r * hs, sk)
    for sz in (-1, 1):
        S.cap(H(V(-(.36 - r), -.6 + r, .1 + sz * (.3 - r))), H(V(.36 - r, -.6 + r, .1 + sz * (.3 - r))), r * hs, sk)
    for sx in (-1, 1):
        S.ell(H(V(sx * .26, -.08, .37)), V(.13, .06, .09) * hs, sk, HR(Rz(sx * .3)))   # cheekbones
    S.ell(H(V(0, -.56, .35)), V(.18, .07, .07) * hs, sk, HR())                 # chin
    if lod < 2:
        S.cap(H(V(0, -.52, .43)), H(V(0, -.62, .41)), .01 * hs, dk2)            # cleft
    S.cap(H(V(0, .08, .45)), H(V(0, -.14, .52)), .036 * hs, sk)                # long straight nose
    S.ell(H(V(0, -.16, .52)), V(.05, .04, .045) * hs, sk, HR())
    for sx in (-1, 1):
        S.ell(H(V(sx * .05, -.17, .48)), V(.035, .03, .03) * hs, sk, HR())     # nostril wings
        S.ell(H(V(sx * .035, -.19, .5)), V(.018, .01, .012) * hs, dk2, HR())
    S.ell(H(V(0, -.29, .45)), V(.11, .018, .035) * hs, lipu, HR())            # thin upper lip
    S.ell(H(V(0, -.325, .445)), V(.095, .026, .04) * hs, lipl, HR())          # fuller lower lip
    if lod < 2: S.cap(H(V(-.11, -.305, .47)), H(V(.11, -.305, .47)), .006 * hs, M('#6a2a24', .3))
    S.cap(H(V(-.3, .155, .42)), H(V(.3, .155, .42)), .05 * hs, sk)            # brow ridge

def _shade(col, k):
    h = col.lstrip('#'); r, g_, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return '#%02x%02x%02x' % tuple(int(max(0, min(255, v * k))) for v in (r, g_, b))

def _face_extras(S, c, p, e, H, HR, hs, sk, W, RR, sc, g, lod):
    """looksmaxxing face kit (all optional pose keys, default off):
    jaw: 0..1.4 square chiselled jaw ; jawcol: override colour (chocolate/cardboard) ; jawdroop: soggy sag 0..1
    mew: 0..1 sucked-in cheeks + tight lips + chin bulge ; hunter: 0..1 flat upper eyelids (hooded 'hunter eyes')
    drool: 0..1 drool drop ; pads: shoulder pads colour ; tilt: 0..1 taped-up 'canthal tilt' eyes"""
    j = p.get('jaw', 0.)
    if j > 0.01:
        jc = p.get('jawcol')
        mj = M(jc, .25) if jc else sk
        dr = p.get('jawdroop', 0.)
        dz = V(0, -.18 * dr, .04 * dr)
        # chin block + two jaw blades from ear to chin (sharp V)
        S.ell(H(V(0, -.43, .27) + dz), V(.17 + .05 * j, .075 + .03 * j, .13) * hs, mj, HR(Rx(.35 + .6 * dr)))
        for sx in (-1, 1):
            a = V(sx * .44, -.16, .02); b = V(sx * (.12 + .02 * j), -.44, .27)
            S.cap(H(a), H(b + dz), (.07 + .035 * j) * hs, mj)
            if lod < 2 and not jc:  # shadow line under the blade = definition
                S.cap(H(a + V(sx * .01, -.07, -.03)), H(b + dz + V(0, -.07, -.02)), .035 * hs, M(_shade(c['skin'], .72), .15))
    m = p.get('mew', 0.)
    if m > .01 and lod < 2:
        dk = M(_shade(c['skin'], .78), .12)
        for sx in (-1, 1):  # hollow cheeks
            S.ell(H(V(sx * .31, -.15, .36)), V(.075, .11 * m, .05) * hs, dk, HR(Rz(sx * .25)))
        # chin/tongue push bulge under the jaw
        S.ell(H(V(0, -.47, .18)), V(.16, .07 * m, .12) * hs, sk, HR())
        # pressed lips: short thick line
        S.cap(H(V(-.07, -.27, .43)), H(V(.07, -.27, .43)), .025 * hs, M('#5a1a22', .3))
    hu = p.get('hunter', 0.)
    if hu > .01 and lod < 2:
        lid = M(_shade(c['skin'], .93), .15)
        for sx in (-1, 1):
            ec = V(sx * .19, .03, .37)
            # flat lid covering the top of the eye, slight downward tilt to the inner corner
            S.ell(H(ec + V(0, .1 - .07 * hu, .03)), V(.15, .085, .11) * hs, lid, HR(Rz(sx * -.12 * hu)))
            S.cap(H(ec + V(-.13, .03 - .07 * hu + .02, .1)), H(ec + V(.13, .03 - .07 * hu + .02, .1)), .016 * hs, M('#1d1414', .6))
    if p.get('shh') and lod < 2:   # index finger vertical over sealed lips (mewing 'shh')
        S.ell(H(V(.04, -.56, .44)), V(.11, .12, .1) * hs, sk, HR())
        S.cap(H(V(.03, -.47, .53)), H(V(.02, -.2, .55)), .042 * hs, sk)
    tl = p.get('tilt', 0.)
    if tl > .01 and lod < 2:
        tape = M('#e8e2c8', .2)
        for sx in (-1, 1):
            S.cap(H(V(sx * .32, .08, .36)), H(V(sx * .5, .28 * tl + .1, .12)), .03 * hs, tape)
    dl = p.get('drool', 0.)
    if dl > .01 and lod < 2:
        dm = M('#9fe0ff', .95, .25)
        S.cap(H(V(.08, -.29, .42)), H(V(.09, -.29 - .22 * dl, .41)), .018 * hs, dm)
        S.ell(H(V(.09, -.31 - .22 * dl, .41)), V(.035, .045, .035) * hs, dm, HR())
    pc = p.get('pads')
    if pc:
        pm = M(pc, .2)
        for sx in (-1, 1):
            S.ell(W(V(sx * .62 * g, 1.36, 0)), V(.46, .2, .36) * sc, pm, RR(Rz(sx * -.2)))

def _hair(S, c, H, HR, hs, hair, lod):
    st = c['hairstyle']
    if c['hat']:
        hm = M(c['hat'], .08, tex=tex_rib, tp={'n': 26})
        S.ell(H(V(0, .4, -.07)), V(.53, .46, .48) * hs, hm, HR())
        S.ell(H(V(0, .33, -.05)), V(.565, .11, .52) * hs, M(c['hat'], .08, tex=tex_rib, tp={'n': 40}), HR())
        S.ell(H(V(0, .92, -.1)), V(.16, .16, .16) * hs, M(c['pom'], .05), HR())
        for sx in (-1, 1):
            S.ell(H(V(sx * .46, .02, -.05)), V(.09, .14, .2) * hs, hair, HR())
        return
    if c['cap']:
        cm = M(c['cap'], .2)
        S.ell(H(V(0, .22, -.03)), V(.54, .4, .51) * hs, cm, HR())
        S.ell(H(V(0, .25, -.48)), V(.3, .05, .22) * hs, cm, HR())                       # visor backwards
        for sx in (-1, 1):
            S.ell(H(V(sx * .46, .02, -.05)), V(.09, .14, .2) * hs, hair, HR())
        return
    if c['wig']:
        wm = M(c['hair'], .1)
        S.ell(H(V(0, .32, -.14)), V(.57, .4, .48) * hs, wm, HR())
        for sx in (-1, 1):
            for k in range(3):
                S.ell(H(V(sx * .56, .1 - k * .2, -.12)), V(.15, .12, .2) * hs, wm, HR())
        return
    if st == 'bald':
        for sx in (-1, 1):
            S.ell(H(V(sx * .42, .05, -.15)), V(.13, .15, .25) * hs, hair, HR())
        return
    # base cap of hair
    S.ell(H(V(0, .16, -.07)), V(.56, .45, .5) * hs, hair, HR())
    S.ell(H(V(0, .3, .2)), V(.44, .18, .26) * hs, hair, HR(Rx(.35)))                     # fringe
    if st == 'spiky':
        for k in range(5):
            a = (k - 2) * .35
            S.ell(H(V(math.sin(a) * .3, .5, .05 + math.cos(a) * .05)), V(.13, .18, .13) * hs, hair, HR(Rz(-a * .8)))
    if st == 'long':
        for sx in (-1, 1):
            S.ell(H(V(sx * .45, -.25, -.12)), V(.15, .42, .25) * hs, hair, HR())
    if st == 'bun_gray' or c['bun']:
        S.ell(H(V(0, .55, -.25)), V(.22, .2, .2) * hs, hair, HR())
    if c['ponytail']:
        S.ell(H(V(0, .3, -.48)), V(.15, .15, .15) * hs, hair, HR())
        S.ell(H(V(0, -.15, -.6)), V(.14, .4, .14) * hs, hair, HR(Rx(.35)))
    if c['pigtails']:
        for sx in (-1, 1):
            S.ell(H(V(sx * .6, .05, -.1)), V(.16, .26, .16) * hs, hair, HR(Rz(sx * .5)))
            S.ell(H(V(sx * .5, .22, -.05)), V(.06, .06, .06) * hs, M('#ff4a8a', .3), HR())

# ---------------- animation helpers ----------------
def walk(t, speed=1.0, amp=.5):
    ph = t * 2 * math.pi * 1.6 * speed
    s = math.sin(ph)
    return dict(legL=amp * s, legR=-amp * s, kneeL=max(0, -s) * .6, kneeR=max(0, s) * .6,
                armL=(-amp * s * .9, .18, .25), armR=(amp * s * .9, .18, .25),
                bob=.05 * abs(math.cos(ph)), head=(0, 0, .04 * s), torso=(.08 * s, .05))

def run(t, speed=1.0):
    ph = t * 2 * math.pi * 2.6 * speed
    s = math.sin(ph)
    return dict(legL=.9 * s, legR=-.9 * s, kneeL=max(0, -s) * 1.1 + .2, kneeR=max(0, s) * 1.1 + .2,
                armL=(-1.0 * s, .2, 1.1), armR=(1.0 * s, .2, 1.1), bob=.14 * abs(math.cos(ph)), lean=.18, torso=(.12 * s, .1))

def idle(t, ph=0.):
    s = math.sin(t * 2.2 + ph)
    return dict(bob=.015 * s, head=(.05 * math.sin(t * .9 + ph), .02 * s, 0), armL=(.03 * s, .14, .1), armR=(-.03 * s, .14, .1))

def cheer(t, ph=0.):
    s = math.sin(t * 9 + ph)
    return dict(armL=(-.2, 2.6 + .25 * s, .3), armR=(-.2, 2.6 - .25 * s, .3), bob=.16 * abs(math.sin(t * 6 + ph)), head=(0, -.15, .08 * s))

def jumpjoy(t, ph=0.):
    k = abs(math.sin(t * 5 + ph))
    return dict(armL=(-.3, 2.5, .2), armR=(-.3, 2.5, .2), bob=.45 * k, kneeL=.5 * (1 - k), kneeR=.5 * (1 - k), legL=-.2 * (1 - k), legR=-.2 * (1 - k))

def shock_pose(t):
    return dict(armL=(-.4, 1.2, .9), armR=(-.4, 1.2, .9), lean=-.12, bob=.02 * math.sin(t * 40))

def frozen(t=0):
    return dict(armL=(0, .06, 0), armR=(0, .06, 0))

def dance(t, ph=0.):
    s = math.sin(t * 7 + ph); c = math.cos(t * 7 + ph)
    return dict(armL=(-1.5 + 1.0 * s, 1.0, .6), armR=(-1.5 - 1.0 * s, 1.0, .6), legL=.4 * s, legR=-.4 * s, kneeL=.3, kneeR=.3,
                bob=.12 * abs(s), torso=(.35 * c, 0), roll=.08 * c, head=(.2 * c, 0, .12 * s))

def point(t):
    return dict(armR=(-1.5, .1, 0), armL=(0, .15, .2), bob=.01 * math.sin(t * 3))

def think(t):
    return dict(armR=(-.9, .3, 1.9), armL=(-.4, .2, 1.4), head=(.15, .1, .12), bob=.01 * math.sin(t * 2))

def climb(t, ph=0.):
    s = math.sin(t * 6 + ph)
    return dict(armL=(-2.6, .3 + .2 * s, 0), armR=(-2.6, .3 - .2 * s, 0), legL=-1.2 + .3 * s, kneeL=1.6, legR=-.2, kneeR=.4, lean=.25)

def lie(t=0):
    return dict(lean=-1.45, armL=(0, .9, 0), armR=(0, .9, 0), legL=.1, legR=-.1)

def stretch(t, ph=0.):
    s = math.sin(t * 2 + ph)
    return dict(armL=(-.1, 2.9, 0), armR=(-.1, 2.9, 0), lean=-.15 + .05 * s, head=(0, -.35, 0), bob=.03 * s)

def sitfloor(t=0):
    return dict(legL=-1.5, legR=-1.5, kneeL=0, kneeR=0, bob=-.6, armL=(-.3, .5, .3), armR=(-.3, .5, .3))
