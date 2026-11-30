"""sets_c2.py (full doc: /home/claude/c2e1/SETS_API.md) — richer low-poly environments for Compte 2 / Origin Story ep1.  (set designer module)

USAGE
    import sys; sys.path.insert(0, '/home/claude/c2e1')
    from c2lib import *
    from sets_c2 import *
    S = night_scene(CAM_OFFICE['main'])          # or sc(cam, NIGHT / DAY2) + light helper
    office2(S, t)                                # build the set (t = seconds, drives blinking / cars / flicker)
    blocky(S, 'steve', (0, 0, .8), 0, REST)
    img = out(S, office_floor2(t), dof=(8, .08))  # always pass the matching ground fn

CONVENTIONS (all sets): y up, floor / street / lawn at y = 0, characters ~2.75 units tall,
camera faces -z by default (sets are built to be seen from +z).  See SETS_API.md for full doc.

  office2(S, t, variant='main'|'late'|'celebration', lamp=1., fg_desk=False, mascot=True, screens=None, city=True)
      ground: office_floor2(t, variant)  env: NIGHT (+ night_light, done by night_scene)
      window wall z=-3 (opening x[-4.5,4.5] y[.9,7.5]); free zone x[-3,3] z[-.5,2.5].
      fg_desk=True adds a foreground desk + mascot at z~3.9 (reference 'mascot on desk' framing).
  celebration(S, t)              == office2(S, t, 'celebration')  (confetti, streamers, balloons, banner)
  pizzeria_ext2(S, t)            ground: street_ground(t)   env: NIGHT_STREET (use street_light(S))
      facade plane z=-4.5 (front face z=-4), sidewalk z[-4,1.6], road z>1.9; free x[-3,3] z[-2.5,1.4].
  pizzeria_int(S, t)             ground: pizzeria_floor()   env: WARM_INT (use warm_light(S))
      counter z~-2.4, oven back wall z=-4.2; free x[-3,3] z[-.5,2.5].
  zoo2(S, t, elephants=False)    ground: zoo_ground2(t)     env: DAY2 (use day_light(S))
      fence z=2.6, enclosure z<2.6, path z[3,5.6]; free x[-3,1] z[3,5]; elephant spot (1.3,0,-2.5).
  google_hq(S, t)                ground: campus_ground()    env: NIGHT_CAMPUS
      building front face z=-6, lawn, path along x=0 toward camera; free x[-3,3] z[-1,4].

Props usable anywhere: crt_monitor, keyboard, mug, pizza_stack, plant, mascot, desk_lamp, office_chair,
pc_tower, server_rack, bookshelf, whiteboard, palm, lowtree, bush, rock, car2005, street_lamp2, trash_can.
CAMS: dict of ready-made camera tuples per set (CAMS['office2']['main'] ...).
"""
import sys, math, random, os
sys.path.insert(0, '/home/claude/c2e1')
from c2lib import *
import r3, world
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

PI = math.pi
f32 = np.float32
_FD = '/usr/share/fonts/truetype/google-fonts/ofl/'
F_BLACK = _FD + 'archivoblack/ArchivoBlack-Regular.ttf'
F_HAND = _FD + 'comicrelief/ComicRelief-Bold.ttf'
F_COND = _FD + 'anton/Anton-Regular.ttf'
F_MONO = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'
_FC = {}
def fnt(path, sz):
    k = (path, sz)
    if k not in _FC: _FC[k] = ImageFont.truetype(path, sz)
    return _FC[k]

# ====================================================================== environments / lights
NIGHT_STREET = dict(sky=('#060a20', '#1c2a64'), sun=(-.45, .6, .66), sun_col='#ffd2a8', amb_col='#5a6ab8', fog=.0, fogc='#0a1030')
NIGHT_CAMPUS = dict(sky=('#050920', '#24306e'), sun=(.45, .6, .66), sun_col='#cfe0ff', amb_col='#5a6ab8', fog=.0, fogc='#0a1030')
WARM_INT = dict(sky=('#1a0e0a', '#3a1e14'), sun=(-.4, .7, .6), sun_col='#ffe0b0', amb_col='#c08a6a', fog=0.0, fogc='#20100a')
DAY2 = dict(sky=('#4aa6ff', '#e6f6ff'), sun=(-.5, .75, .45), sun_col='#fff2dc', amb_col='#9ab4d8', fog=.004, fogc='#d4ecff')

def street_light(S):
    """night exterior: warm key from street lamps/shop, cool navy fill"""
    S.L.sun_col = r3.hexc('#ffc890') * 1.05
    S.L.fill = r3.hexc('#4a5aa8') * .7
    S.L.bounce = r3.hexc('#3a2a40') * .35
def warm_light(S):
    S.L.sun_col = r3.hexc('#ffd6a0') * 1.15
    S.L.fill = r3.hexc('#b07a5a') * .75
    S.L.bounce = r3.hexc('#8a4a2a') * .4
def day_light(S):
    S.L.sun_col = r3.hexc('#fff0d8') * 1.3
    S.L.fill = r3.hexc('#9ab8e8') * .62
def campus_light(S):
    S.L.sun_col = r3.hexc('#bcd0ff') * .8
    S.L.fill = r3.hexc('#4a5aa8') * .75
    S.L.bounce = r3.hexc('#2a3a50') * .35

def scene2(cam, env, roll=0.0, shake=0.0, lt=0.0):
    """sc() + the right light rig for one of the env dicts above (NIGHT -> night_light)."""
    S = sc(cam, env, roll=roll, shake=shake, lt=lt)
    if env is NIGHT: night_light(S)
    elif env is NIGHT_STREET: street_light(S)
    elif env is WARM_INT: warm_light(S)
    elif env is DAY2: day_light(S)
    elif env is NIGHT_CAMPUS: campus_light(S)
    return S

# ====================================================================== primitive helpers
def _hash(a, b, s=0.0):
    x = np.sin(a * 12.9898 + b * 78.233 + s * 37.719) * 43758.5453
    return x - np.floor(x)
def hsh(*a):
    x = math.sin(sum((i + 1) * 17.13 * v for i, v in enumerate(a)) + 3.1) * 43758.5453
    return x - math.floor(x)

def _faces(n, R):
    nl = n @ R
    ax = np.abs(nl).argmax(1)
    sg = np.sign(nl[np.arange(len(nl)), ax])
    return ax, sg
_FACE = {'+z': (2, 1), '-z': (2, -1), '+x': (0, 1), '-x': (0, -1), '+y': (1, 1), '-y': (1, -1)}
def _uv(lp, sz, face):
    a, s = face
    if a == 2: u = lp[:, 0] / sz[0] * s; v = lp[:, 1] / sz[1]
    elif a == 0: u = -lp[:, 2] / sz[2] * s; v = lp[:, 1] / sz[1]
    else: u = lp[:, 0] / sz[0]; v = -lp[:, 2] / sz[2] * s
    return u, v

def tx_img(lp, n, col, tp, sz):
    """image texture on one (or several) box faces. tp: img (H,W,4 float), R, faces=['+z'], shade (emissive facet)"""
    ax, sg = _faces(n, tp['R'])
    im = tp['img']; ih, iw = im.shape[:2]
    for fc in tp.get('faces', ('+z',)):
        a, s = _FACE[fc]
        m = (ax == a) & (sg == s)
        if not m.any(): continue
        u, v = _uv(lp[m], sz, (a, s))
        px = np.clip(((u + 1) * .5 * iw).astype(int), 0, iw - 1); py = np.clip(((1 - v) * .5 * ih).astype(int), 0, ih - 1)
        c = im[py, px]
        al = c[:, 3:4]
        col[m] = col[m] * (1 - al) + c[:, :3] * al
    if 'shade' in tp: col = col * _eshade(n, tp['shade'])[:, None]
    return col

_LD = r3.norm((-.45, .55, .7))
def _eshade(n, k):
    """fake faceted shading for emissive (self-lit) prims"""
    return (1 - k) + k * (.45 + .55 * np.clip(n @ _LD, 0, 1) + .15 * np.clip(n[:, 1], 0, 1))

def mat(col, gl=.12, em=0.0, tex=None, tp=None, R=None):
    tp = dict(tp or {}); tp['R'] = np.eye(3, dtype=f32) if R is None else np.asarray(R, f32)
    return r3.Mat(col, gl, em, tex, 0, tp)
def tbox(S, c, h, col, img, R=None, faces=('+z',), gl=.12, em=0.0, shade=None):
    """textured box: img = float RGBA array (from pil2f / timg cache)"""
    tp = dict(img=img, faces=faces)
    if shade is not None: tp['shade'] = shade
    S.rs.box(V(*c), V(*h), mat(col, gl, em, tx_img, tp, R), R)
def box(S, c, h, col, gl=.12, em=0.0, R=None):
    S.rs.box(V(*c), V(*h), M(col, gl, em), R)

def pil2f(im): return np.asarray(im.convert('RGBA'), np.float32) / 255.
_TI = {}
def timg(key, maker):
    """cached PIL image -> float RGBA"""
    if key not in _TI: _TI[key] = pil2f(maker())
    return _TI[key]

def nc(S, fn):
    """draw fn() without shadow casting (background, walls: also faster)"""
    no_cast(S, fn)

# ---------------------------------------------------------------------- procedural facade texture
_WINC = np.array([[1, .82, .5], [.62, .86, 1], [1, .93, .75], [.5, .95, 1], [1, .7, .42]], f32)
def tx_facade(lp, n, col, tp, sz):
    """lit-window grid on side faces; roof on top. tp: cell=(w,h), p=lit prob, seed, t, shade, blink, glass, roof, tint"""
    R = tp['R']; ax, sg = _faces(n, R)
    side = ax != 1
    u = np.where(ax == 0, lp[:, 2] * -sg, lp[:, 0] * sg) + np.where(ax == 0, 0, 0)
    u = u + np.where(ax == 0, sz[0] * 0 + 50 * (sg + 2), 0)
    v = lp[:, 1] + sz[1]
    cw, ch = tp.get('cell', (.9, 1.1))
    fu = u / cw; fv = v / ch
    iu = np.floor(fu); iv = np.floor(fv); fu -= iu; fv -= iv
    mx, my = tp.get('margin', (.22, .25))
    top = 2 * sz[1] - tp.get('topm', ch * .5)
    win = side & (fu > mx) & (fu < 1 - mx) & (fv > my) & (fv < 1 - my) & (v < top) & (v > tp.get('base', ch * .5))
    seed = tp.get('seed', 0.0)
    h = _hash(iu + ax * 31, iv, seed)
    lit = h < tp.get('p', .45)
    t = tp.get('t', 0.0); bl = tp.get('blink', 0.0)
    if bl:
        ph = np.floor(t * .7 + h * 13.0)
        flip = _hash(iu + 7, iv + 3, seed + ph) < bl
        lit = lit ^ flip
    wc = _WINC[(h * 997).astype(int) % len(_WINC)] * (.7 + .45 * _hash(iu, iv, seed + 5))[:, None]
    wc = wc * tp.get('wk', 1.0)
    # some windows have a blind / curtain band
    cur = _hash(iu, iv, seed + 9) < .25
    wc = np.where((cur & (fv > .5))[:, None], wc * .55, wc)
    glass = r3.hexc(tp.get('glass', '#0c1430'))
    sh = _eshade(n, tp.get('shade', .55))[:, None]
    out = col * sh
    out = np.where((win & lit)[:, None], wc, out)
    out = np.where((win & ~lit)[:, None], glass[None] * (.8 + .4 * sh), out)
    if 'roof' in tp:
        out = np.where((ax == 1)[:, None] & (sg > 0)[:, None], r3.hexc(tp['roof'])[None] * sh, out)
    return out

def building(S, c, h, col, seed=0, t=0.0, p=.45, cell=(.9, 1.1), em=1.0, blink=.03, R=None, roof=None, wk=1.0, glass='#0c1430', shade=.55, margin=(.22, .25), base=None, topm=None):
    """box building with procedural lit-window facade (emissive, faceted fake shading). c=center, h=half extents."""
    tp = dict(cell=cell, p=p, seed=float(seed), t=t, blink=blink, shade=shade, wk=wk, glass=glass, margin=margin)
    if base is not None: tp['base'] = base
    if topm is not None: tp['topm'] = topm
    if roof: tp['roof'] = roof
    S.rs.box(V(*c), V(*h), mat(col, .05, em, tx_facade, tp, R), R)

# ---------------------------------------------------------------------- procedural misc textures
def tx_keys(lp, n, col, tp, sz):
    ax, sg = _faces(n, tp['R'])
    m = (ax == 1) & (sg > 0)
    u = (lp[:, 0] + sz[0]) / (2 * sz[0]) * tp.get('nx', 15); v = (lp[:, 2] + sz[2]) / (2 * sz[2]) * tp.get('nz', 5)
    fu = u - np.floor(u); fv = v - np.floor(v)
    key = (fu > .12) & (fu < .88) & (fv > .14) & (fv < .86)
    kc = r3.hexc(tp.get('key', '#f0ece0'))
    col = np.where((m & key)[:, None], kc[None], col * np.where(m, .55, 1.0)[:, None])
    return col
def tx_stripes(lp, n, col, tp, sz):
    """stripes along local x: tp cols=[hex..], w=stripe width"""
    w = tp.get('w', .3); cs = np.array([r3.hexc(c) for c in tp['cols']], f32)
    i = (np.floor((lp[:, tp.get('axis', 0)] + 50) / w).astype(int)) % len(cs)
    return cs[i] * (col / np.maximum(col.max(1, keepdims=True), 1e-3))
def tx_check(lp, n, col, tp, sz):
    w = tp.get('w', .25); a = r3.hexc(tp.get('a', '#d82a2a')); b = r3.hexc(tp.get('b', '#f6f0e4'))
    a1, a2 = tp.get('ax', (0, 2))
    k = ((np.floor((lp[:, a1] + 50) / w) + np.floor((lp[:, a2] + 50) / w)) % 2) == 0
    return np.where(k[:, None], a[None], b[None])
def tx_brick(lp, n, col, tp, sz):
    """bricks on side faces, tp: bw, bh, mortar"""
    R = tp['R']; ax, sg = _faces(n, R)
    u = np.where(ax == 0, lp[:, 2], lp[:, 0]); v = lp[:, 1] + 50
    bw, bh = tp.get('bw', .5), tp.get('bh', .22)
    row = np.floor(v / bh); uu = u / bw + row * .5
    fu = uu - np.floor(uu); fv = v / bh - row
    mort = (fu < .06) | (fv < .1)
    var = .85 + .3 * _hash(np.floor(uu), row, 2.0)
    mc = r3.hexc(tp.get('mortar', '#2a1a22'))
    out = np.where(mort[:, None], mc[None], col * var[:, None])
    return np.where((ax == 1)[:, None], col, out)

def tx_pool(lp, n, col, tp, sz):
    """warm radial light pool on a top face (fake lamp light). tp: c=(x,z) local, r, k, warm"""
    cx, cz = tp.get('c', (0., 0.)); r = tp.get('r', .8)
    d2 = ((lp[:, 0] - cx) ** 2 + (lp[:, 2] - cz) ** 2) / (r * r)
    g = np.exp(-d2) * tp.get('k', 1.0)
    w = r3.hexc(tp.get('warm', '#ffb060'))
    base = col
    if 'grain' in tp:
        gr = .9 + .2 * _hash(np.floor((lp[:, 2] + 9) / .12), 1.0, 3.0)
        base = col * gr[:, None]
    return base * (1 + g[:, None] * w[None] * 1.6)

# ====================================================================== 2D content (screens, boards, posters)
def _code_img(t=0.0, seed=1, w=320, h=240):
    rng = random.Random(seed)
    im = Image.new('RGB', (w, h), (14, 18, 34)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, w, 16), fill=(40, 48, 80)); d.text((6, 1), 'upload.php', font=fnt(F_MONO, 11), fill=(200, 210, 240))
    for i, c in enumerate(((255, 95, 86), (255, 189, 46), (39, 201, 63))): d.ellipse((w - 50 + i * 15, 4, w - 41 + i * 15, 13), fill=c)
    cols = [(120, 200, 255), (255, 160, 90), (150, 230, 140), (230, 230, 240), (220, 130, 255)]
    off = int(t * 3)
    y = 22
    for i in range(14):
        rr = random.Random(seed * 100 + i + off)
        x = 8 + rr.randint(0, 3) * 14
        d.text((2, y), '%2d' % (i + 1 + off), font=fnt(F_MONO, 10), fill=(70, 80, 110))
        x += 18
        for k in range(rr.randint(1, 4)):
            ln = rr.randint(14, 60)
            if x + ln > w - 6: break
            d.rectangle((x, y + 3, x + ln, y + 9), fill=cols[rr.randrange(len(cols))])
            x += ln + 7
        y += 15
    if (t * 2) % 1 < .55: d.rectangle((40, y - 12, 46, y - 2), fill=(255, 255, 255))
    return im
def _site_img(t=0.0, w=320, h=240):
    im = Image.new('RGB', (w, h), (236, 238, 244)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, w, 30), fill=(200, 40, 50)); d.text((10, 5), 'VIDEO UPLOAD  beta', font=fnt(F_BLACK, 15), fill=(255, 255, 255))
    d.rectangle((10, 40, 200, 160), fill=(20, 20, 26))
    d.polygon([(90, 80), (90, 122), (128, 101)], fill=(255, 255, 255))
    pr = (t * .15) % 1
    d.rectangle((10, 162, 200, 168), fill=(90, 90, 100)); d.rectangle((10, 162, 10 + 190 * pr, 168), fill=(220, 40, 50))
    for i in range(4):
        y = 40 + i * 32
        d.rectangle((212, y, 250, y + 26), fill=(120 + 30 * i, 140, 180 - 20 * i)); d.rectangle((256, y + 4, 310, y + 9), fill=(70, 80, 110)); d.rectangle((256, y + 15, 290, y + 19), fill=(150, 155, 170))
    d.rectangle((10, 178, 160, 186), fill=(40, 40, 60)); d.rectangle((10, 194, 120, 200), fill=(150, 150, 170))
    d.rounded_rectangle((10, 210, 90, 232), 6, fill=(255, 200, 40)); d.text((22, 212), 'UPLOAD', font=fnt(F_BLACK, 12), fill=(40, 30, 10))
    return im
def _chat_img(t=0.0, w=320, h=240):
    im = Image.new('RGB', (w, h), (28, 60, 120)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, w, 18), fill=(10, 30, 90)); d.text((6, 2), 'Messenger', font=fnt(F_BLACK, 11), fill=(255, 255, 255))
    d.rectangle((6, 24, w - 6, h - 40), fill=(245, 248, 255))
    rng = random.Random(4)
    n = 3 + int(t * .8) % 5
    for i in range(n):
        y = 30 + i * 24; me = i % 2
        ww = rng.randint(80, 200)
        x0 = w - 14 - ww if me else 14
        d.rounded_rectangle((x0, y, x0 + ww, y + 18), 6, fill=(90, 170, 255) if me else (210, 215, 230))
    d.rectangle((6, h - 34, w - 70, h - 8), fill=(255, 255, 255)); d.rectangle((w - 64, h - 34, w - 6, h - 8), fill=(255, 190, 40))
    return im
def _boot_img(t=0.0, w=320, h=240):
    im = Image.new('RGB', (w, h), (8, 10, 20)); d = ImageDraw.Draw(im)
    for i in range(9):
        d.text((8, 8 + i * 18), ['> server start', '  port 80 ... OK', '  db ......... OK', '  videos: 1', '> encode flv', '  [##########] 100%', '> uptime 00:42', '  users online: 3', '> _'][i], font=fnt(F_MONO, 12), fill=(90, 255, 140))
    return im
SCREENS = dict(code=_code_img, site=_site_img, chat=_chat_img, term=_boot_img)
def screen_tex(kind, t=0.0, seed=1):
    step = int(t * 2)
    key = ('scr', kind, step, seed)
    if key not in _TI:
        if len(_TI) > 400: [_TI.pop(k) for k in [k for k in _TI if k[0] == 'scr'][:200]]
        fn = SCREENS[kind]
        im = fn(step / 2, seed) if kind == 'code' else fn(step / 2)
        # scanlines + vignette (CRT)
        a = np.asarray(im, np.float32)
        a[::3] *= .82
        _TI[key] = np.dstack([a / 255., np.ones(a.shape[:2], np.float32)])
    return _TI[key]

def _whiteboard_img():
    w, h = 640, 400
    im = Image.new('RGB', (w, h), (240, 242, 246)); d = ImageDraw.Draw(im)
    fh = fnt(F_HAND, 34); fs = fnt(F_HAND, 24)
    d.text((30, 20), 'UPLOAD > SHARE > WATCH', font=fh, fill=(30, 70, 200))
    for i, (x, lab, c) in enumerate(((40, 'film', (220, 40, 50)), (250, 'site', (30, 140, 60)), (460, 'world!', (30, 70, 200)))):
        d.rounded_rectangle((x, 90, x + 140, 170), 12, outline=c, width=5); d.text((x + 30, 110), lab, font=fs, fill=c)
        if i < 2: d.line((x + 145, 130, x + 205, 130), fill=(40, 40, 40), width=5); d.polygon([(x + 205, 120), (x + 220, 130), (x + 205, 140)], fill=(40, 40, 40))
    d.text((40, 200), 'TODO:', font=fh, fill=(220, 40, 50))
    for i, s in enumerate(('- video player (flash)', '- servers $$$', '- name??', '- pizza')):
        d.text((60, 245 + i * 34), s, font=fs, fill=(40, 40, 50))
    d.line((430, 230, 600, 230), fill=(30, 140, 60), width=4)
    for i in range(6): d.line((440 + i * 28, 370 - (i * i) * 4, 440 + (i + 1) * 28, 370 - ((i + 1) ** 2) * 4), fill=(30, 140, 60), width=5)
    d.text((470, 330), 'users', font=fnt(F_HAND, 18), fill=(30, 140, 60))
    return im
def _poster_img():
    w, h = 300, 420
    im = Image.new('RGB', (w, h), (20, 16, 40)); d = ImageDraw.Draw(im)
    for i in range(12): d.rectangle((0, 260 + i * 14, w, 268 + i * 14), fill=(255, 90 + i * 12, 60))
    d.ellipse((60, 120, 240, 300), fill=(255, 200, 60))
    for i in range(7): d.rectangle((0, 210 + i * 18, w, 216 + i * 18), fill=(20, 16, 40))
    d.polygon([(0, 420), (90, 300), (150, 360), (220, 280), (300, 350), (300, 420)], fill=(40, 30, 90))
    d.text((w / 2, 50), 'DREAM', font=fnt(F_BLACK, 52), fill=(255, 255, 255), anchor='mm')
    d.text((w / 2, 100), 'BIG', font=fnt(F_BLACK, 40), fill=(90, 230, 255), anchor='mm')
    return im
def _calendar_img():
    w, h = 220, 260
    im = Image.new('RGB', (w, h), (250, 250, 245)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, w, 60), fill=(210, 40, 50)); d.text((w / 2, 30), 'FEB 2005', font=fnt(F_BLACK, 28), fill=(255, 255, 255), anchor='mm')
    for r in range(5):
        for c in range(7):
            x, y = 10 + c * 29, 70 + r * 36
            d.rectangle((x, y, x + 25, y + 30), outline=(190, 190, 200), width=1)
            if (r, c) == (1, 1): d.ellipse((x - 3, y - 3, x + 28, y + 33), outline=(220, 40, 50), width=3)
    return im
def _pizzabox_img():
    w, h = 256, 256
    im = Image.new('RGB', (w, h), (214, 176, 120)); d = ImageDraw.Draw(im)
    d.ellipse((40, 40, 216, 216), outline=(190, 40, 40), width=8)
    d.text((128, 115), 'PIZZA', font=fnt(F_BLACK, 40), fill=(190, 40, 40), anchor='mm')
    d.text((128, 158), 'HOT & FRESH', font=fnt(F_BLACK, 16), fill=(190, 40, 40), anchor='mm')
    return im
def _menu_img(dark=True):
    w, h = 420, 520
    im = Image.new('RGB', (w, h), (26, 30, 28) if dark else (250, 240, 220)); d = ImageDraw.Draw(im)
    fg = (250, 250, 240) if dark else (60, 30, 20)
    d.text((w / 2, 50), 'MENU', font=fnt(F_HAND, 60), fill=(255, 200, 70), anchor='mm')
    items = (('MARGHERITA', '8.50'), ('PEPPERONI', '9.90'), ('VEGGIE', '9.50'), ('4 CHEESE', '10.50'), ('CALZONE', '9.00'), ('SODA', '1.50'))
    for i, (a, b) in enumerate(items):
        y = 120 + i * 62
        d.text((30, y), a, font=fnt(F_HAND, 34), fill=fg); d.text((w - 30, y), '$' + b, font=fnt(F_HAND, 34), fill=(255, 140, 90), anchor='ra')
    return im
def _sign_img(txt, size, bg, fg, font=F_BLACK, fs=80, border=None, sub=None, subcol=None):
    w, h = size
    im = Image.new('RGB', size, bg); d = ImageDraw.Draw(im)
    if border: d.rectangle((6, 6, w - 7, h - 7), outline=border, width=10)
    f = fnt(font, fs)
    while f.getlength(txt) > w * .88: fs -= 4; f = fnt(font, fs)
    d.text((w / 2, h / 2 - (h * .12 if sub else 0)), txt, font=f, fill=fg, anchor='mm')
    if sub: d.text((w / 2, h * .78), sub, font=fnt(font, int(fs * .35)), fill=subcol or fg, anchor='mm')
    return im
def _upwin_img(i=0):
    """upstairs office window seen from the street: cyan screen glow, ceiling light, blocky silhouettes"""
    w, h = 230, 270
    y = np.linspace(0, 1, h)[:, None, None]
    top = np.array([60, 200, 240]); bot = np.array([20, 70, 120])
    a = (top * (1 - y) + bot * y) * np.ones((1, w, 1))
    im = Image.fromarray(a.astype(np.uint8)); d = ImageDraw.Draw(im)
    d.ellipse((60, -40, 170, 40), fill=(200, 250, 255))
    sil = (14, 40, 70)
    if i == 0:
        d.rectangle((30, 120, 100, 270), fill=sil); d.rectangle((40, 60, 95, 118), fill=sil)
        d.rectangle((130, 170, 215, 230), fill=(170, 240, 255)); d.rectangle((120, 230, 230, 270), fill=sil)
    elif i == 1:
        d.rectangle((120, 130, 190, 270), fill=sil); d.rectangle((128, 70, 182, 128), fill=sil)
        d.rectangle((20, 180, 100, 240), fill=(170, 240, 255)); d.rectangle((10, 240, 110, 270), fill=sil)
        d.rectangle((180, 150, 230, 210), fill=sil)
    else:
        d.rectangle((0, 200, 230, 270), fill=sil); d.rectangle((90, 160, 150, 200), fill=(120, 200, 230))
    return im.filter(ImageFilter.GaussianBlur(1.2))
def _neon_img(txt, col=(255, 70, 110), size=(512, 160), fs=110, on=1.0):
    w, h = size
    base = Image.new('RGB', size, (18, 6, 14)); lay = Image.new('RGB', size, (0, 0, 0)); d = ImageDraw.Draw(lay)
    d.text((w / 2, h / 2), txt, font=fnt(F_BLACK, fs), fill=col, anchor='mm')
    g = lay.filter(ImageFilter.GaussianBlur(10))
    a = np.asarray(base, np.float32) + (np.asarray(g, np.float32) * 1.4 + np.asarray(lay, np.float32) * .9) * on
    core = np.asarray(lay, np.float32).max(2) > 40
    a[core] = a[core] * (1 - .5 * on) + 255 * .5 * on
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

# ====================================================================== props
def crt_monitor(S, p, yaw=0.0, kind='code', t=0.0, seed=1, s=1.0, notes=True, col='#d8d0b8'):
    """beige 2005 CRT standing on surface point p (x, y_surface, z), screen faces +z rotated by yaw"""
    R = Ry(yaw); O = V(*p)
    def P(x, y, z): return O + R @ (V(x, y, z) * s)
    box(S, P(0, .04, -.05), V(.26, .04, .2) * s, col, .2, R=R)
    box(S, P(0, .11, -.08), V(.1, .05, .1) * s, col, .2, R=R)
    box(S, P(0, .5, -.28), V(.32, .27, .24) * s, _shade(col, .9), .15, R=R)          # tube back
    box(S, P(0, .5, -.02), V(.42, .35, .07) * s, col, .25, R=R)                       # bezel
    tbox(S, P(0, .53, .055), V(.34, .26, .012) * s, '#ffffff', screen_tex(kind, t, seed), R=R, em=1.0)
    box(S, P(.3, .2, .055), V(.03, .015, .01) * s, '#50ff80', em=.9 if (t * 1.3 + seed) % 3 > .2 else 0, R=R)   # power led
    if notes:
        rng = random.Random(seed * 7)
        for i in range(rng.randint(1, 3)):
            cc = rng.choice(('#ffe45a', '#ff8ac0', '#7ae8ff', '#b4ff7a'))
            sx = rng.choice((-1, 1))
            box(S, P(sx * (.38 + rng.uniform(-.02, .02)), .72 - i * .14, .08), V(.065, .065, .006) * s, cc, .05, R=R @ Rz(rng.uniform(-.25, .25)))
def lcd_monitor(S, p, yaw=0.0, kind='site', t=0.0, seed=2, s=1.0):
    R = Ry(yaw); O = V(*p)
    def P(x, y, z): return O + R @ (V(x, y, z) * s)
    box(S, P(0, .02, -.05), V(.2, .02, .14) * s, '#2a2a32', .4, R=R)
    box(S, P(0, .25, -.1), V(.04, .22, .03) * s, '#2a2a32', .4, R=R)
    box(S, P(0, .55, -.05), V(.46, .3, .03) * s, '#1a1a22', .5, R=R)
    tbox(S, P(0, .56, -.017), V(.42, .26, .01) * s, '#ffffff', screen_tex(kind, t, seed), R=R, em=1.0)
def keyboard(S, p, yaw=0.0, col='#d8d0b8', s=1.0):
    R = Ry(yaw)
    S.rs.box(V(*p) + V(0, .025 * s, 0), V(.36, .025, .12) * s, mat(col, .2, 0, tx_keys, dict(key='#eeeadc'), R), R)
def mouse(S, p, yaw=0.0, col='#e0dccc'):
    R = Ry(yaw)
    box(S, V(*p) + R @ V(0, .005, 0), V(.16, .005, .13), '#2a3a6a', .1, R=R)
    box(S, V(*p) + R @ V(0, .03, 0), V(.04, .025, .06), col, .3, R=R)
def mug(S, p, col='#f2f2f2', yaw=0.0, steam=False, t=0.0):
    R = Ry(yaw); P = V(*p)
    box(S, P + V(0, .1, 0), V(.075, .1, .075), col, .3, R=R)
    box(S, P + R @ V(.095, .1, 0), V(.025, .055, .02), col, .3, R=R)
    box(S, P + V(0, .195, 0), V(.06, .006, .06), '#3a1e10', .4, R=R)
def papers(S, p, n=4, seed=3, s=1.0):
    rng = random.Random(seed)
    for i in range(n):
        box(S, V(p[0] + rng.uniform(-.15, .15), p[1] + .006 + i * .007, p[2] + rng.uniform(-.1, .1)), V(.2, .004, .27) * s, rng.choice(('#f4f4f0', '#ecece6', '#fff8d8')), .05, R=Ry(rng.uniform(-.5, .5)))
def pizza_box(S, p, yaw=0.0, open_=0.0, s=1.0, pizza=True, slices=6):
    R = Ry(yaw); O = V(*p); kraft = '#d6b078'
    img = timg('pizzabox', _pizzabox_img)
    if open_ <= 0:
        tbox(S, O + V(0, .04 * s, 0), V(.42, .04, .42) * s, kraft, img, R=R, faces=('+y',))
        return
    box(S, O + V(0, .03 * s, 0), V(.42, .03, .42) * s, kraft, R=R)
    if pizza:
        S.rs.box(O + V(0, .07 * s, 0), V(.34, .012, .34) * s, M('#e0a84a', .2), R @ Ry(.4))
        S.rs.ell(O + V(0, .075 * s, 0), V(.33, .02, .33) * s, M('#f2c84a', .3), R)
        rng = random.Random(5)
        for i in range(slices + 2):
            a = i * 2.4; r = .1 + .12 * ((i * .37) % 1)
            box(S, O + R @ V(math.cos(a) * r, .095, math.sin(a) * r) * s, V(.04, .008, .04) * s, '#c0302a', .3, R=R @ Ry(a))
    lid = R @ Rx(-open_ * 1.9)
    hinge = O + R @ V(0, .06, -.42) * s
    tbox(S, hinge + lid @ V(0, 0, .42) * s, V(.42, .02, .42) * s, kraft, img, R=lid, faces=('-y',))
def pizza_stack(S, p, n=4, yaw=0.0, seed=2):
    rng = random.Random(seed)
    for i in range(n):
        pizza_box(S, (p[0] + rng.uniform(-.05, .05), p[1] + i * .085, p[2] + rng.uniform(-.05, .05)), yaw + rng.uniform(-.25, .25))
def plant(S, p, s=1.0, seed=1, pot='#c8643a', leaf='#3f9a4a'):
    rng = random.Random(seed); O = V(*p)
    box(S, O + V(0, .28 * s, 0), V(.26, .28, .26) * s, pot, .2, R=Ry(.3))
    box(S, O + V(0, .58 * s, 0), V(.29, .04, .29) * s, _shade(pot, .8), .2, R=Ry(.3))
    box(S, O + V(0, .58 * s, 0), V(.24, .03, .24) * s, '#3a2618', R=Ry(.3))
    for i in range(11):
        a = i * 2.39 + rng.uniform(-.2, .2); tilt = rng.uniform(.25, .9); L = rng.uniform(.5, .95) * s
        Rl = Ry(a) @ Rx(tilt)
        c = O + V(0, .6 * s, 0) + Rl @ V(0, L * .5, 0)
        box(S, c, V(.13 * s, L * .5, .025 * s), _shade(leaf, rng.uniform(.8, 1.2)), .2, R=Rl)
def mascot(S, p, yaw=0.0, t=0.0, s=1.0, col='#e5482a', blink=None, wave=0.0):
    """original red blocky mascot (cube body, two black square eyes, antenna with yellow bulb, stubby limbs).
    p = point on the surface it stands on.  Total height ~0.75*s."""
    R = Ry(yaw); O = V(*p)
    bob = .015 * math.sin(t * 3.0)
    def P(x, y, z): return O + R @ (V(x, y + bob / s, z) * s)
    for sx in (-1, 1):
        box(S, P(sx * .12, .05, .02), V(.07, .05, .09) * s, _shade(col, .7), .2, R=R)                 # feet
    box(S, P(0, .34, 0), V(.27, .24, .22) * s, col, .25, R=R)                                         # body
    box(S, P(0, .34, .0), V(.275, .06, .225) * s, _shade(col, .85), .2, R=R)                          # belt band (facet)
    bl = blink if blink is not None else (1.0 if (t * .9 + .3) % 3.2 < .12 else 0.0)
    for sx in (-1, 1):
        box(S, P(sx * .1, .42, .222), V(.05, .06 * max(1 - bl, .12), .01) * s, '#121018', .5, R=R)    # eyes
        box(S, P(sx * .1 + .02, .45, .232), V(.012, .012, .004) * s, '#ffffff', em=.8, R=R)
        aw = wave * math.sin(t * 10) * .6 if sx > 0 else 0
        Ra = R @ Rz(sx * (.25 + (1.8 * wave if sx > 0 else 0)) + aw)
        box(S, P(sx * .3, .3, 0) + Ra @ V(0, -.0, 0) * s, V(.04, .1, .06) * s, _shade(col, .85), .2, R=Ra)   # arms
    box(S, P(0, .26, .222), V(.06, .015, .01) * s, '#5a1420', .3, R=R)                                # mouth
    S.rs.cap(P(0, .58, -.05), P(.03, .7, -.05), .012 * s, M('#202028', .4))
    S.rs.ell(P(.03, .72, -.05), V(.035, .035, .035) * s, M('#ffd84a', .3, .6 + .4 * (math.sin(t * 4) > 0)))
def desk_lamp(S, p, yaw=0.0, on=1.0, col='#2a2c3a'):
    R = Ry(yaw); O = V(*p)
    def P(x, y, z): return O + R @ V(x, y, z)
    box(S, P(0, .03, 0), V(.14, .03, .14), col, .4, R=R)
    S.rs.cap(P(0, .05, 0), P(.08, .55, -.05), .022, M(col, .5))
    S.rs.cap(P(.08, .55, -.05), P(.32, .62, .05), .022, M(col, .5))
    Rh = R @ Rz(-.6)
    box(S, P(.36, .58, .07), V(.14, .08, .1), '#e8a040', .4, R=Rh)
    S.rs.ell(P(.4, .5, .08), V(.07, .04, .07), M('#fff0c0', .2, 1.4 * on), Rh)
    if on > .05:                                             # v3: warm pool + small cone on the desk
        add_light(S, P(.45, .35, .1), '#ffc070', 1.1 * on, 1.8)
        add_beam(S, P(.42, .46, .09), P(.6, -.02, .15), .06, .45, '#ffd090', .7 * on)
def office_chair(S, p, yaw=0.0, col='#22252e', seat='#2c3a6a'):
    R = Ry(yaw); O = V(*p)
    def P(x, y, z): return O + R @ V(x, y, z)
    for k in range(5):
        a = k / 5 * 2 * PI
        box(S, P(math.cos(a) * .22, .06, math.sin(a) * .22), V(.22, .025, .04), col, .4, R=R @ Ry(-a))
        box(S, P(math.cos(a) * .42, .04, math.sin(a) * .42), V(.04, .04, .04), '#101014', .3, R=R)
    box(S, P(0, .36, 0), V(.045, .28, .045), '#8a8a96', .7, R=R)
    box(S, P(0, .68, 0), V(.36, .07, .34), seat, .15, R=R)
    box(S, P(0, 1.2, .32), V(.33, .42, .06), seat, .15, R=R @ Rx(-.08))
    box(S, P(0, .85, .3), V(.05, .18, .03), col, .3, R=R)
    for sx in (-1, 1):
        box(S, P(sx * .38, .9, 0), V(.04, .03, .22), col, .3, R=R)
        box(S, P(sx * .38, .8, 0), V(.025, .1, .025), col, .3, R=R)
def pc_tower(S, p, yaw=0.0, t=0.0, col='#d8d0b8', seed=1):
    R = Ry(yaw); O = V(*p)
    def P(x, y, z): return O + R @ V(x, y, z)
    box(S, P(0, .42, 0), V(.17, .42, .42), col, .2, R=R)
    for i in range(3): box(S, P(0, .7 - i * .1, .422), V(.13, .035, .005), _shade(col, .85), .2, R=R)
    box(S, P(.0, .25, .425), V(.03, .03, .005), '#40ff80', em=1.0 if math.sin(t * 9 + seed) > -.3 else .1, R=R)
    box(S, P(.07, .25, .425), V(.02, .02, .005), '#ff9030', em=1.0 if hsh(int(t * 12), seed) > .5 else .05, R=R)
def server_rack(S, p, yaw=0.0, t=0.0, units=7):
    R = Ry(yaw); O = V(*p)
    def P(x, y, z): return O + R @ V(x, y, z)
    box(S, P(0, 1.2, 0), V(.42, 1.2, .45), '#15161c', .5, R=R)
    for u in range(units):
        y = .3 + u * .3
        box(S, P(0, y, .45), V(.38, .12, .01), '#2a2c36', .5, R=R)
        for k in range(6):
            on = hsh(u, k, int(t * 8 + u * 3 + k)) > .45
            c = ('#40ff80', '#40c8ff', '#ffb030')[(u + k) % 3]
            box(S, P(-.3 + k * .05, y + .05, .462), V(.012, .012, .006), c, em=1.0 if on else .08, R=R)
        box(S, P(.2, y - .03, .462), V(.12, .02, .005), '#0a0a0e', R=R)
def bookshelf(S, p, yaw=0.0, w=1.0, h=2.3, rows=4, seed=4, col='#5a3a26'):
    """bookshelf standing at p, back against -z (local), front toward +z"""
    R = Ry(yaw); O = V(*p); rng = random.Random(seed)
    def P(x, y, z): return O + R @ V(x, y, z)
    d = .32
    box(S, P(0, h, -d + .02), V(w, h, .02), _shade(col, .7), R=R)
    for sx in (-1, 1): box(S, P(sx * w, h, 0), V(.05, h, d), col, .2, R=R)
    for r in range(rows + 1):
        y = .08 + r * (2 * h - .16) / rows
        box(S, P(0, y, 0), V(w, .04, d), col, .2, R=R)
    bc = ['#c83a3a', '#3a6ad8', '#e8b84a', '#3a9a5a', '#e8e0d0', '#8a3ac8', '#2a2a3a', '#e87a3a', '#4ac8c8']
    for r in range(rows):
        y0 = .12 + r * (2 * h - .16) / rows; sh = (2 * h - .16) / rows - .1
        x = -w + .08
        while x < w - .12:
            if rng.random() < .12:
                # lying stack / gap / box item
                if rng.random() < .5:
                    for k in range(rng.randint(2, 4)):
                        box(S, P(x + .14, y0 + .03 + k * .06, 0), V(.14, .028, .2), rng.choice(bc), .2, R=R)
                    x += .32
                else: x += .2
                continue
            bw = rng.uniform(.035, .07); bh = sh * rng.uniform(.55, .95)
            tilt = rng.uniform(-.12, .12) if rng.random() < .15 else 0
            box(S, P(x + bw, y0 + bh / 2, rng.uniform(-.03, .03)), V(bw, bh / 2, rng.uniform(.16, .22)), rng.choice(bc), .2, R=R @ Rz(tilt))
            x += 2 * bw + .01
def whiteboard(S, p, yaw=0.0, w=1.6, h=1.0):
    R = Ry(yaw); O = V(*p)
    box(S, O, V(w + .06, h + .06, .03), '#b8bcc8', .6, R=R)
    tbox(S, O + R @ V(0, 0, .02), V(w, h, .02), '#ffffff', timg('wb', _whiteboard_img), R=R, gl=.4, em=.25)
    box(S, O + R @ V(0, -h - .08, .08), V(w * .8, .025, .07), '#b8bcc8', .6, R=R)
    for i, c in enumerate(('#d82a2a', '#2a5ad8', '#2a9a4a')):
        box(S, O + R @ V(-.4 + i * .18, -h - .05, .1), V(.07, .015, .015), c, .4, R=R)
def framed(S, p, img, w, h, yaw=0.0, frame='#141420', em=.15):
    R = Ry(yaw); O = V(*p)
    box(S, O, V(w + .05, h + .05, .025), frame, .4, R=R)
    tbox(S, O + R @ V(0, 0, .02), V(w, h, .01), '#ffffff', img, R=R, em=em)
def wall_clock2(S, p, yaw=0.0, hh=2, mm=10, s=1.0):
    """round wall clock facing +z (rotated by yaw), p = center"""
    R = Ry(yaw); O = V(*p)
    S.rs.ell(O, V(.34, .34, .05) * s, M('#20222c', .5), R)
    S.rs.ell(O + R @ V(0, 0, .025 * s), V(.29, .29, .04) * s, M('#f4f0e4', .2, .2), R)
    for k in range(12):
        a = k / 12 * 2 * PI
        box(S, O + R @ V(math.sin(a) * .23 * s, math.cos(a) * .23 * s, .065 * s), V(.012, .03, .005) * s, '#202028', R=R @ Rz(-a))
    for ang, L, wd in (((hh % 12 + mm / 60) / 12 * 2 * PI, .13, .018), (mm / 60 * 2 * PI, .2, .012)):
        Rh = R @ Rz(-ang)
        box(S, O + R @ V(0, 0, .07 * s) + Rh @ V(0, L / 2 * s, 0), V(wd, L / 2, .005) * s, '#202028', R=Rh)
def radiator(S, p, w=1.4, col='#c8ccd4'):
    O = V(*p); n = int(w / .12)
    for i in range(n): box(S, O + V(-w / 2 + (i + .5) * w / n, .5, 0), V(.045, .32, .06), col, .4)
    box(S, O + V(0, .2, 0), V(w / 2, .03, .05), col, .4); box(S, O + V(0, .82, 0), V(w / 2, .03, .05), col, .4)
def trash_bin(S, p, col='#3a3e4a', paper=True, seed=3):
    O = V(*p)
    box(S, O + V(0, .25, 0), V(.2, .25, .2), col, .3, R=Ry(.3))
    if paper:
        rng = random.Random(seed)
        for i in range(4): S.rs.ell(O + V(rng.uniform(-.12, .12), .5 + rng.uniform(0, .06), rng.uniform(-.12, .12)), V(.07, .07, .07), M('#f0f0ea', .1))
        S.rs.ell(O + V(.35, .06, .2), V(.07, .06, .07), M('#f0f0ea', .1))
def cable(S, a, b, sag=.3, col='#141418', r=.012, n=5):
    a = V(*a); b = V(*b); prev = a
    for i in range(1, n + 1):
        k = i / n; q = a + (b - a) * k; q = q - V(0, sag * 4 * k * (1 - k), 0)
        S.rs.cap(prev, q, r, M(col, .3)); prev = q
def mini_fridge(S, p, yaw=0.0):
    R = Ry(yaw); O = V(*p)
    box(S, O + R @ V(0, .55, 0), V(.36, .55, .34), '#e8e8ec', .4, R=R)
    box(S, O + R @ V(.25, .75, .35), V(.025, .15, .02), '#8a8a96', .6, R=R)
    for i, c in enumerate(('#2a8aff', '#ff3a3a', '#2ac85a')):
        box(S, O + R @ V(-.2 + i * .14, 1.18, 0), V(.045, .08, .045), c, .5, R=R)
def ceiling_lamp(S, p, on=1.0, drop=1.4, beam=1.0):
    O = V(*p)
    S.rs.cap(O, O - V(0, drop, 0), .015, M('#101014', .3))
    q = O - V(0, drop, 0)
    box(S, q - V(0, .15, 0), V(.38, .16, .38), '#1e2230', .5, R=Ry(.785))
    S.rs.ell(q - V(0, .3, 0), V(.16, .07, .16), M('#fff0c8', .2, 1.3 * on))
    if on > .05 and beam:                                    # v3: visible light cone down to the floor
        add_beam(S, q - V(0, .32, 0), V(q[0], 0, q[2]), .3, 2.0, '#ffe2b0', .5 * on * beam)

def _shade(h, k):
    c = np.clip(r3.hexc(h) * k, 0, 1)
    return '#%02x%02x%02x' % tuple(int(x * 255) for x in c)

# ---------------------------------------------------------------------- city outside the window
def city_outside(S, t=0.0, z0=-20.0, wide=1.0, far_plate='city2', cars=True, plane=True, seed=11):
    """parallax night city: far plate + 3 rows of 3D lit towers + elevated road with car light streaks + bokeh.
    Everything is no_cast (cheap). Rows: near low roofs (z~-20..-24, top <4), mid towers (z -38..-55), far (z -70..-90)."""
    rng = random.Random(seed)
    def _draw():
        if far_plate:
            pl = far_plate if os.path.exists('/home/claude/c2e1/plates/%s.png' % far_plate) else 'city'
            S.rs.box(V(0, 36, -125), V(105, 70, .05), mat('#ffffff', 0, 1.0, tx_img, dict(img=pimg(pl), faces=('+z',))))
        # far tower row
        x = -70 * wide
        while x < 70 * wide:
            w = rng.uniform(2.5, 5.0); h = rng.uniform(10, 26); z = rng.uniform(-92, -72)
            col = rng.choice(('#141c44', '#18204c', '#101838', '#1c2450'))
            building(S, (x + w, h, z), (w, h, rng.uniform(2, 4)), col, seed=rng.random() * 50, t=t, p=rng.uniform(.25, .5), cell=(.9, 1.1), shade=.35, wk=.8, roof='#0a0f26')
            if h > 20:
                S.rs.ell(V(x + w, 2 * h + .8, z), V(.35, .35, .35), M('#ff3030', .2, 1.0 if math.sin(t * 3 + x) > 0 else .15))
                box(S, (x + w, 2 * h + .4, z), (.1, .4, .1), '#0a0f26')
            x += 2 * w + rng.uniform(.3, 3.0)
        # mid row
        x = -45 * wide
        while x < 45 * wide:
            w = rng.uniform(1.8, 3.6); h = rng.uniform(5, 15); z = rng.uniform(-56, -38)
            col = rng.choice(('#0e1434', '#121a40', '#161e48'))
            building(S, (x + w, h, z), (w, h, rng.uniform(1.5, 3)), col, seed=rng.random() * 50, t=t, p=rng.uniform(.35, .6), cell=(.75, .9), shade=.45, roof='#0a0e22')
            if rng.random() < .4:   # roof box / water tank
                box(S, (x + w + rng.uniform(-.6, .6), 2 * h + .5, z), (.5, .5, .5), '#0a0e22')
            x += 2 * w + rng.uniform(.2, 2.0)
        # near row: low buildings across the street (roofs just above the sill line)
        x = -24 * wide
        while x < 24 * wide:
            w = rng.uniform(1.4, 2.8); h = rng.uniform(1.0, 2.2); z = z0 - rng.uniform(0, 3.0)
            col = rng.choice(('#1a2048', '#20264e', '#161a3a'))
            building(S, (x + w, h, z), (w, h, 1.5), col, seed=rng.random() * 50, t=t, p=.5, cell=(.6, .7), shade=.6, roof='#121634', wk=1.0)
            if rng.random() < .6: box(S, (x + w * .5, 2 * h + .18, z), (.35, .18, .3), '#2a3050')
            if rng.random() < .3:   # water tower
                box(S, (x + w * 1.3, 2 * h + .9, z - .3), (.35, .45, .35), '#3a2a2a', R=Ry(.785))
                for sx in (-1, 1): box(S, (x + w * 1.3 + sx * .25, 2 * h + .25, z - .3), (.03, .25, .03), '#1a1a22')
            x += 2 * w + rng.uniform(.0, 1.0)
        # elevated road with traffic streaks
        if cars:
            zr = z0 - 9.0
            box(S, (0, 2.6, zr), (80, .14, .8), '#0c1028')
            box(S, (0, 2.85, zr + .75), (80, .1, .04), '#1a2040')
            for i in range(-12, 13, 3): box(S, (i * 4.0, 1.3, zr), (.22, 1.3, .35), '#0a0d22')
            for k in range(18):
                lane = k % 2; sp = (8 + 4 * hsh(k, 1)) * (1 if lane else -1)
                xx = ((hsh(k, 2) * 100 + t * sp) % 100) - 50
                c = '#fff4d8' if lane else '#ff3a3a'
                box(S, (xx, 2.85, zr + (.35 if lane else -.35)), (1.1, .04, .05), c, em=1.0)
        # bokeh street lights (round emissive dots get blurred by DOF)
        for k in range(30):
            xx = rng.uniform(-35, 35); zz = rng.uniform(-36, -24); yy = rng.uniform(1.5, 5)
            c = rng.choice(('#ffb060', '#ffd890', '#80d8ff', '#ff8060'))
            S.rs.ell(V(xx, yy, zz), V(.22, .22, .22), M(c, .1, 1.0))
        if plane:
            px = -60 + (t * 3.0) % 120
            S.rs.ell(V(px, 34, -100), V(.35, .35, .35), M('#ff4040' if (t * 1.5) % 1 < .5 else '#ffffff', .1, 1.0 if (t * 1.5) % 1 < .15 or (t * 1.5) % 1 > .5 else .2))
    nc(S, _draw)

# ====================================================================== 1. OFFICE (night, 2005)
def office2(S, t=0.0, variant='main', lamp=1.0, fg_desk=False, mascot_on=True, screens=None, city=True, beams=1.0):
    """Founders' office above the pizzeria, night.  Back wall z=-3, window x[-4.5,4.5] y[.9,7.5].
    Free zone for characters: x[-3,3] z[-.5,2.5].  Desks under the window (z -2.7..-1.4), top y=1.05.
    variant: 'main' | 'late' (darker, single lamp) | 'celebration' (party deco)."""
    scr = screens or ('code', 'site', 'term', 'chat')
    if city: city_outside(S, t)
    wc = '#1a2042'; wc2 = '#141a38'
    # ---------------- shell (no shadow casting, cheaper)
    def shell():
        box(S, (0, .45, -3), (9, .45, .15), wc)                                     # below window
        box(S, (0, 9.25, -3), (9, 1.75, .15), wc)                                   # above window
        box(S, (-6.75, 5, -3), (2.25, 5, .15), wc); box(S, (6.75, 5, -3), (2.25, 5, .15), wc)
        box(S, (-9, 5, 2), (.15, 5, 5.2), wc2); box(S, (9, 5, 2), (.15, 5, 5.2), wc2)
        box(S, (0, 10.6, 2), (9.2, .15, 5.2), '#10142c')                             # ceiling
        # skirting + crown
        box(S, (0, .12, -2.83), (9, .12, .03), '#0e1228', .3)
        box(S, (0, 10.35, -2.83), (9, .1, .05), '#0e1228', .3)
        # window frame: sill, header, jambs, mullions, transom
        mc = '#0b0e20'
        box(S, (0, .93, -2.72), (4.75, .06, .3), '#2a3054', .3)                         # sill
        box(S, (0, 7.55, -2.9), (4.7, .12, .12), mc, .4)
        for x in (-4.55, 4.55): box(S, (x, 4.2, -2.9), (.12, 3.4, .12), mc, .4)
        for x in (-1.5, 1.5): box(S, (x, 4.2, -2.92), (.08, 3.3, .1), mc, .45)
        for x in (-3.0, 3.0): box(S, (x, 4.2, -2.95), (.04, 3.3, .05), mc, .45)          # thin sub-mullions
        box(S, (0, 4.6, -2.92), (4.6, .07, .1), mc, .45)                                 # transom
        box(S, (0, 6.5, -2.95), (4.6, .035, .05), mc, .45)
        # latch handles
        for x in (-1.35, 1.65): box(S, (x, 2.6, -2.82), (.03, .12, .03), '#8a8ea0', .8)
        # blinds rolled at the top of the left pane
        for i in range(7): box(S, (-3.0, 7.35 - i * .085, -2.8), (1.45, .02, .04), '#c8c4b4', .3, R=Rx(.5))
        box(S, (-3.0, 7.43, -2.8), (1.5, .06, .06), '#a8a498', .3)
        S.rs.cap(V(-1.8, 6.8, -2.76), V(-1.8, 4.9, -2.76), .01, M('#d8d4c8'))
        S.rs.ell(V(-1.8, 4.85, -2.76), V(.03, .05, .03), M('#d8d4c8'))
        # outlets / switch
        for x in (-3.6, 2.3): box(S, (x, .5, -2.83), (.07, .1, .01), '#d8d4c8', .3)
        box(S, (-4.9, 2.4, -2.83), (.06, .1, .01), '#d8d4c8', .3)
    nc(S, shell)
    # ---------------- wall decor (left / right wall pieces)
    whiteboard(S, (-6.6, 3.7, -2.8), 0, 1.45, .9)
    framed(S, (-6.4, 6.6, -2.83), timg('poster', _poster_img), .55, .77)
    framed(S, (6.0, 6.8, -2.83), timg('cal', _calendar_img), .34, .4, frame='#e8e4d8', em=.1)
    wall_clock2(S, (5.2, 7.0, -2.85), 0, 2, 47)
    for i, (x, y, c) in enumerate(((-5.6, 5.3, '#ffe45a'), (-5.35, 5.2, '#ff8ac0'), (-7.7, 5.25, '#7ae8ff'))):
        box(S, (x, y, -2.83), (.11, .11, .006), c, R=Rz(.1 * (i - 1)))
    bookshelf(S, (6.6, 0, -2.5), 0, .95, 2.2, 4)
    radiator(S, (0, 0, -2.72), 1.6)
    # ---------------- desks under the window
    def desk(x0, x1, z=-2.05, d=.65, top='#3b2a22', leg='#16161c', pool=None):
        cx = (x0 + x1) / 2; hw = (x1 - x0) / 2
        tp = dict(grain=1)
        if pool: tp.update(c=(pool[0] - cx, pool[1] - z), r=pool[2], k=pool[3])
        S.rs.box(V(cx, 1.02, z), V(hw, .045, d), mat(top, .3, 0, tx_pool, tp), None)
        box(S, (cx, .96, z + d - .03), (hw - .02, .03, .02), _shade(top, .7))
        for dx in (-hw + .08, hw - .08):
            box(S, (cx + dx, .5, z), (.05, .48, d - .06), leg, .3)
        box(S, (cx, .55, z - d + .08), (hw - .1, .35, .02), leg, .2)                    # modesty panel
    lk = lamp * (.35 if variant == 'late' else 1.0)
    desk(-4.4, -.9, pool=(-3.6, -1.95, 1.4, 1.1 * lamp))
    desk(.9, 4.4, pool=(3.3, -1.9, 1.0, .35 * lk))
    # left desk: CRT, keyboard, lamp, mug, mascot, papers
    crt_monitor(S, (-2.5, 1.065, -2.25), .12, scr[0], t, 1)
    keyboard(S, (-2.45, 1.065, -1.65), .08); mouse(S, (-1.85, 1.065, -1.62), .1)
    desk_lamp(S, (-3.9, 1.065, -2.25), .5, lamp)
    mug(S, (-3.35, 1.065, -1.65), '#f2f2f2'); mug(S, (-1.55, 1.065, -2.4), '#e8402a', 1.2)
    papers(S, (-3.4, 1.065, -2.2), 3)
    if mascot_on: mascot(S, (-1.45, 1.065, -1.85), -.25, t)
    pc_tower(S, (-3.8, 0, -2.1), 0, t, seed=1)
    cable(S, (-2.55, 1.3, -2.55), (-3.7, .6, -2.5), .25); cable(S, (-2.4, 1.2, -2.55), (-2.0, .1, -2.6), .1)
    office_chair(S, (-2.4, 0, -.95), PI * .92)
    # right desk: LCD + CRT, keyboard, plant, pizza box, papers
    crt_monitor(S, (2.0, 1.065, -2.25), -.1, scr[1], t, 2)
    lcd_monitor(S, (3.4, 1.065, -2.3), -.25, scr[2], t, 3)
    keyboard(S, (2.1, 1.065, -1.65), -.06); mouse(S, (2.7, 1.065, -1.6), -.2)
    pizza_box(S, (3.6, 1.065, -1.75), .3, open_=.85)
    mug(S, (1.2, 1.065, -1.7), '#3a7ad8', -.6)
    plant(S, (4.05, 1.065, -2.45), .45, seed=3)
    papers(S, (1.25, 1.065, -2.35), 4, seed=7)
    pc_tower(S, (3.9, 0, -2.0), 0, t, seed=2)
    cable(S, (2.0, 1.3, -2.55), (3.8, .6, -2.5), .25)
    office_chair(S, (2.3, 0, -1.0), PI * 1.06, seat='#6a2a2a')
    # ---------------- floor props outside the free zone
    plant(S, (-5.3, 0, -2.2), 1.5, seed=1)
    trash_bin(S, (-4.7, 0, -1.0))
    pizza_stack(S, (5.0, 0, -1.4), 5, .2)
    server_rack(S, (8.3, 0, -1.2), -PI / 2, t)
    mini_fridge(S, (-8.4, 0, -1.0), PI / 2)
    ceiling_lamp(S, (1.5, 10.5, .5), lamp, 2.2)
    if beams:                                                # v3: cool moonlight shafts from the window
        for x, k in ((-3.0, .16), (0.0, .22), (3.0, .16)):
            add_beam(S, (x, 6.2, -2.9), (x + .8, 0.0, 1.2), .9, 1.7, '#7ab0ff', k * beams)
    if variant == 'celebration': _party(S, t)
    if fg_desk:
        # foreground desk with mascot + mug (reference framing): keep camera above y~2.3
        S.rs.box(V(0, 1.02, 4.1), V(3.2, .05, .55), mat('#2e2220', .3, 0, tx_pool, dict(c=(-1.6, 0), r=1.4, k=.6 * lamp, grain=1)), None)
        box(S, (0, .5, 4.1), (3.1, .48, .5), '#141620', .2)
        mascot(S, (-.9, 1.07, 4.05), .1, t, 1.25)
        mug(S, (1.4, 1.07, 4.0), '#f2f2f2', -.4)
        keyboard(S, (.6, 1.07, 4.15), 0, '#2a2c36')

def _party(S, t):
    """celebration deco: banner, streamers, balloons, confetti (falling, animated by t)"""
    img = timg('banner', lambda: _sign_img('WE DID IT!', (900, 160), (255, 210, 60), (200, 30, 60), F_BLACK, 110, border=(200, 30, 60)))
    tbox(S, (0, 8.3, -2.8), (2.6, .45, .04), '#ffffff', img, em=.55)
    rng = random.Random(9)
    cols = ['#ff4a6b', '#ffd23f', '#4aa8ff', '#6bff9a', '#c06bff', '#ff8a3a']
    # streamers: zig-zag chains under the ceiling, from wall to wall
    for k in range(4):
        y0 = 9.4 - k * .25; c = cols[k % len(cols)]; z = -2.6 + k * .9
        prev = None
        for i in range(17):
            x = -8 + i * 1.0; y = y0 - .6 * math.sin(i / 16 * PI) - (.12 if i % 2 else 0)
            q = V(x, y, z + .2 * math.sin(i + k))
            if prev is not None: box(S, (prev + q) / 2, (np.linalg.norm(q - prev) / 2, .03, .09), c, .2, R=Rz(math.atan2(q[1] - prev[1], q[0] - prev[0])))
            prev = q
    # balloons tied to desks / chairs (visible behind the characters in the main view), gently bobbing
    for i, (x, z, y) in enumerate(((-2.6, -1.9, 3.6), (-2.1, -2.3, 4.1), (-3.2, -2.1, 4.4), (2.5, -2.0, 3.8), (3.1, -2.3, 4.3), (2.0, -2.4, 4.6),
                                   (-.7, -2.5, 3.3), (.6, -2.5, 3.5), (-4.3, -1.2, 4.0), (4.4, -1.1, 4.2))):
        b = .08 * math.sin(t * 1.6 + i)
        P = V(x + .05 * math.sin(t * 1.1 + i), y + b, z); c = cols[i % len(cols)]
        S.rs.ell(P, V(.34, .42, .34), M(c, .7))
        S.rs.ell(P + V(-.11, .15, .27), V(.06, .09, .04), M('#ffffff', .2, .6))
        box(S, P - V(0, .45, 0), (.05, .04, .05), c, .3)
        S.rs.cap(P - V(0, .46, 0), V(x, 1.07, z + .1), .008, M('#e8e8e8'))
    # streamers across the window (zig-zag chains) + bunting flags
    for k in range(2):
        prev = None; c = cols[(k + 2) % len(cols)]
        for i in range(19):
            x = -4.5 + i * .5; y = 6.3 - .5 * math.sin(i / 18 * PI) - k * .35 - (.1 if i % 2 else 0)
            q = V(x, y, -2.55 + k * .1)
            if prev is not None: box(S, (prev + q) / 2, (np.linalg.norm(q - prev) / 2 + .02, .03, .02), c, .2, em=.2, R=Rz(math.atan2(q[1] - prev[1], q[0] - prev[0])))
            prev = q
    for i in range(16):
        x = -4.2 + i * .56; y = 7.05 - .35 * math.sin(i / 15 * PI)
        S.rs.box(V(x, y - .17, -2.6), V(.17, .17, .01), M(cols[i % len(cols)], .2, .25), Rz(PI / 4))
    # confetti: falling flakes over the whole room (looped in time)
    for i in range(90):
        x = rng.uniform(-5.5, 5.5); z = rng.uniform(-2.4, 4.0); sp = rng.uniform(.7, 1.3)
        y = 9.0 - ((t * 1.1 * sp + rng.uniform(0, 9)) % 9.0)
        R = Rx(t * 5 * sp + i) @ Ry(t * 3 + i * 2)
        box(S, (x + .3 * math.sin(t * 2 + i), y, z), (.07, .012, .045), cols[i % len(cols)], .3, em=.35, R=R)
    # party hat on the mascot spot + cake on the right desk
    S.rs.cap(V(1.6, 1.07, -1.95), V(1.6, 1.35, -1.95), .22, M('#f6d6e8', .3))
    S.rs.cap(V(1.6, 1.36, -1.95), V(1.6, 1.4, -1.95), .23, M('#ff7aa8', .4))
    for k in range(3): S.rs.cap(V(1.5 + k * .1, 1.42, -1.95), V(1.5 + k * .1, 1.58, -1.95), .015, M('#ffffff', .2)); S.rs.ell(V(1.5 + k * .1, 1.62 + .01 * math.sin(t * 20 + k), -1.95), V(.02, .035, .02), M('#ffc040', .1, 1.2))
    S.rs.cap(V(-1.45, 1.86, -1.9), V(-1.45, 2.15, -1.9), .001, M('#ffffff'))
    # cone hat on mascot (stack of shrinking boxes = faceted cone)
    for k in range(5):
        box(S, (-1.45, 1.88 + k * .06, -1.88), (.12 - k * .022, .03, .12 - k * .022), cols[k % 3], .3, R=Ry(.3))

def celebration(S, t=0.0, **kw):
    """ending: office2 with confetti / streamers / balloons / banner"""
    office2(S, t, 'celebration', **kw)

def office_floor2(t=0.0, variant='main', lamp=1.0):
    """dark wood planks + rug + warm lamp pool; outside the window: dark city ground with street-light dots"""
    a = r3.hexc('#2a2232'); b = r3.hexc('#241e2c'); gap = r3.hexc('#120e18')
    rugA = r3.hexc('#3a2a5a'); rugB = r3.hexc('#7a3a4a'); rugC = r3.hexc('#d8a24a')
    warm = r3.hexc('#ffb060'); outc = r3.hexc('#0a0e24'); st = r3.hexc('#ffb060')
    lk = lamp * (.6 if variant == 'late' else 1.0)
    def f(x, z):
        row = np.floor(z / .42)
        off = _hash(row, 3.0, 1.0) * 2.0
        pl = np.floor((x + off) / 2.2)
        var = .85 + .3 * _hash(pl, row, 2.0)
        col = np.where((_hash(pl, row, 5.0) > .5)[:, None], a[None], b[None]) * var[:, None]
        fz = z / .42 - row; fx = (x + off) / 2.2 - pl
        col = np.where(((fz < .06) | (fx < .012))[:, None], gap[None], col)
        # rug (centered in the free zone)
        rx = np.abs(x) / 4.2; rz = np.abs(z - 1.0) / 2.2
        inr = (rx < 1) & (rz < 1)
        bord = inr & ((rx > .9) | (rz > .84))
        band = inr & ~bord & (((rx > .8) & (rx < .84)) | ((rz > .72) & (rz < .76)))
        diam = inr & ~bord & ((np.abs((np.abs(x) % 1.4) - .7) + np.abs((z % 1.4) - .7)) < .25)
        col = np.where(inr[:, None], rugA[None] * (.95 + .1 * _hash(np.floor(x * 9), np.floor(z * 9), 4.0))[:, None], col)
        col = np.where(bord[:, None], rugB[None], col)
        col = np.where((band | diam)[:, None], rugC[None] * .8, col)
        # warm pool under desk lamp + soft screen glow strips
        g = np.exp(-((x + 3.4) ** 2 / 3.0 + (z + 1.3) ** 2 / 2.0)) * 1.1 * lk
        g2 = np.exp(-((x - 2.4) ** 2 / 2.5 + (z + 1.2) ** 2 / 1.2)) * .35
        col = col * (1 + g[:, None] * warm[None] * 1.5 + g2[:, None] * r3.hexc('#60b0ff')[None])
        # outside (beyond window wall): city floor with streets + lights
        outm = z < -3.05
        sx = (np.abs((x % 6.0) - 3) < .12) | (np.abs((z % 5.0) - 2.5) < .12)
        dots = ((np.abs((x % 2.0) - 1) < .08) & (np.abs((z % 5.0) - 2.5) < .25))
        oc = np.where(sx[:, None], outc[None] * 1.6, outc[None])
        oc = np.where(dots[:, None], st[None] * 2.0, oc)
        return np.where(outm[:, None], oc, col).astype(np.float32)
    return f

# ====================================================================== 2. PIZZERIA exterior (night street)
def car2005(S, p, yaw=0.0, col='#3a6ad8', lights=0.0, s=1.0):
    """chunky 2005 sedan, p = ground point under its center, length along local x"""
    R = Ry(yaw); O = V(*p)
    def P(x, y, z): return O + R @ (V(x, y, z) * s)
    box(S, P(0, .62, 0), V(1.55, .32, .72) * s, col, .55, R=R)                     # body
    box(S, P(-.1, 1.1, 0), V(.85, .22, .64) * s, col, .55, R=R)                     # cabin
    box(S, P(-.1, 1.1, 0), V(.8, .17, .655) * s, '#1a2440', .9, R=R)                # windows band
    box(S, P(.62, 1.08, 0), V(.12, .17, .6) * s, '#1a2440', .9, R=R @ Rz(.55))      # windshield
    box(S, P(-.9, 1.08, 0), V(.1, .16, .6) * s, '#1a2440', .9, R=R @ Rz(-.55))
    box(S, P(-.1, 1.1, 0), V(.04, .2, .66) * s, col, .5, R=R)                        # B pillar
    for sx in (-1, 1):
        for sz in (-1, 1):
            box(S, P(sx * 1.0, .32, sz * .66), V(.3, .3, .1) * s, '#141418', .2, R=R)
            box(S, P(sx * 1.0, .32, sz * .7), V(.15, .15, .05) * s, '#9aa0b0', .7, R=R)
        box(S, P(sx * 1.56, .55, 0), V(.04, .08, .66) * s, '#b8bcc8', .8, R=R)       # bumpers
    for sz in (-1, 1):
        box(S, P(1.56, .72, sz * .5), V(.03, .07, .13) * s, '#fff6d8', .3, em=.4 + .6 * lights, R=R)
        box(S, P(-1.56, .72, sz * .5), V(.03, .06, .12) * s, '#ff2a2a', .3, em=.3 + .7 * lights, R=R)
    box(S, P(.6, .95, .74), V(.08, .04, .04) * s, col, .5, R=R)                     # mirror
def street_lamp2(S, x, z, h=5.0, on=1.0, arm=1.0):
    S.rs.box(V(x, .15, z), V(.18, .15, .18), M('#1a2028', .5))
    S.rs.cap(V(x, 0, z), V(x, h, z), .07, M('#1e2630', .6))
    S.rs.cap(V(x, h, z), V(x + arm * .9, h + .3, z), .05, M('#1e2630', .6))
    box(S, (x + arm * 1.0, h + .22, z), (.32, .09, .2), '#1e2630', .6)
    S.rs.ell(V(x + arm * 1.0, h + .1, z), V(.26, .07, .15), M('#ffe0a0', .2, 1.3 * on))
def trash_can(S, p, col='#2a5a3a'):
    O = V(*p)
    box(S, O + V(0, .5, 0), V(.32, .5, .32), col, .3, R=Ry(.2))
    box(S, O + V(0, 1.03, 0), V(.36, .04, .36), _shade(col, .7), .4, R=Ry(.2))
    S.rs.ell(O + V(.1, 1.1, .05), V(.1, .06, .1), M('#e8e0c8'))
def hydrant(S, p):
    O = V(*p)
    box(S, O + V(0, .3, 0), V(.12, .3, .12), '#d82a2a', .4)
    box(S, O + V(0, .62, 0), V(.09, .05, .09), '#d82a2a', .4)
    box(S, O + V(0, .38, 0), V(.2, .05, .05), '#d82a2a', .4)
def menu_aframe(S, p, yaw=0.0):
    R = Ry(yaw); O = V(*p)
    img = timg('menu', lambda: _menu_img(True))
    for sg in (1, -1):
        Rl = R @ Ry(PI if sg < 0 else 0) @ Rx(-.22)
        c = O + R @ V(0, .62, .13 * sg)
        tbox(S, c, V(.42, .58, .03), '#4a3020', img, R=Rl, em=.2)
        box(S, c, (.47, .63, .025), '#6a4428', .3, R=Rl)

def _awning(S, x0, x1, y, z, depth=1.1, cols=('#e8322f', '#f6f0e4'), n=None):
    n = n or int((x1 - x0) / .55); w = (x1 - x0) / n
    for i in range(n):
        box(S, (x0 + (i + .5) * w, y, z + depth / 2), (w / 2, .06, depth / 2 + .05), cols[i % 2], .25, R=Rx(-.38))
        box(S, (x0 + (i + .5) * w, y - .43, z + depth + .02), (w / 2, .16, .03), cols[i % 2], .25)   # valance
    box(S, (x0 - .02, y - .2, z + depth / 2), (.04, .25, depth / 2), '#5a1a1a', .3)
    box(S, (x1 + .02, y - .2, z + depth / 2), (.04, .25, depth / 2), '#5a1a1a', .3)

def customer(S, p, yaw=0.0, col='#3a6ad8', skin='#e8b48f', hair='#3a2416', sit=True, t=0.0, ph=0.0):
    """simplified far blocky customer (no face details)"""
    R = Ry(yaw); O = V(*p); bob = .02 * math.sin(t * 2 + ph)
    def P(x, y, z): return O + R @ V(x, y + bob, z)
    by = 1.0 if sit else 1.4
    box(S, P(0, by + .4, 0), V(.32, .4, .2), col, .1, R=R)
    box(S, P(0, by + 1.15, 0), V(.28, .3, .26), skin, .1, R=R @ Ry(.3 * math.sin(t * .7 + ph)))
    box(S, P(0, by + 1.42, -.03), V(.3, .09, .28), hair, .1, R=R)
    box(S, P(.36, by + .45, .2), V(.08, .25, .08), skin, .1, R=R @ Rx(-1.0 - .3 * math.sin(t * 3 + ph)))

def pizzeria_ext2(S, t=0.0, sign_on=1.0, office_lit=1.0):
    """night street: 2-floor building, pizzeria downstairs, founders' office upstairs (cyan).
    Facade front face z=-4. Sidewalk z[-4, 1.6] (curb at 1.6-1.9), road z>1.9.
    Free for characters: x[-3,3] z[-2.5,1.4].  Cam e.g. ((0,1.6,15),(0,4.2,-4),50)."""
    # ---- background: sky plate + far city towers
    def bg():
        pl = 'city2' if os.path.exists('/home/claude/c2e1/plates/city2.png') else 'city'
        S.rs.box(V(0, 26, -80), V(70, 46, .05), mat('#ffffff', 0, 1.0, tx_img, dict(img=pimg(pl), faces=('+z',))))
        rng = random.Random(21); x = -40
        while x < 40:
            w = rng.uniform(2.5, 5); h = rng.uniform(10, 26); z = rng.uniform(-45, -28)
            building(S, (x + w, h, z), (w, h, 3), rng.choice(('#141c44', '#18204c', '#101838')), seed=rng.random() * 40, t=t, p=.35, cell=(1.3, 1.5), shade=.4, wk=.8)
            x += 2 * w + rng.uniform(.5, 3)
        for k in range(18):
            S.rs.ell(V(rng.uniform(-30, 30), rng.uniform(1, 5), rng.uniform(-26, -12)), V(.2, .2, .2), M(rng.choice(('#ffb060', '#ffd890', '#80d8ff')), .1, 1.0))
    nc(S, bg)
    # ---- main building: brick shell with openings (shop x[-5,2.4] y[.5,3.6], door x[2.7,4.6] y[0,3.4])
    brick = lambda: mat('#6a3438', .1, 0, tx_brick, dict(bw=.55, bh=.24, mortar='#3a1e24'))
    def main_b():
        zc, zd = -4.6, .6                                                                  # front face z=-4.0
        S.rs.box(V(0, 6.9, zc), V(5.6, 2.7, zd), brick())                                 # upper floor y[4.2,9.6]
        S.rs.box(V(-5.3, 2.1, zc), V(.3, 2.1, zd), brick())                               # left pier
        S.rs.box(V(2.55, 2.1, zc), V(.15, 2.1, zd), brick())                              # pier between shop / door
        S.rs.box(V(5.1, 2.1, zc), V(.5, 2.1, zd), brick())                                # right pier
        S.rs.box(V(-1.3, 3.9, zc), V(3.7, .3, zd), brick())                               # lintel over shop
        S.rs.box(V(3.65, 3.8, zc), V(.95, .4, zd), brick())                               # lintel over door
        box(S, (0, 9.75, -4.45), (5.85, .18, .75), '#2a1a22', .3)                         # cornice
        for i in range(12): box(S, (-5.5 + i * 1.0, 9.45, -3.92), (.18, .12, .1), '#3a2228', .3)   # dentils
        box(S, (0, 4.25, -3.95), (5.7, .12, .1), '#2a1a22', .3)                            # floor band
        for x in (-5.7, 5.7): box(S, (x, 4.8, -4.4), (.18, 4.8, .5), '#4a2a30', .3)      # pilasters
    nc(S, main_b)
    # ---- shop interior (recessed, warm) visible through the shop opening
    def shop():
        box(S, (-1.3, 2.1, -6.3), (3.8, 2.1, .1), '#ffcf86', .2, em=.95)                 # lit back wall
        box(S, (-1.3, 3.95, -6.0), (3.8, .08, 1.0), '#c89060', .2, em=.6)                # ceiling strip
        for x in (-5.05, 2.45): box(S, (x, 2.1, -5.6), (.05, 2.1, .7), '#e0a870', .2, em=.7)
        # oven glow arch
        box(S, (-3.6, 1.6, -6.15), (.9, .8, .1), '#5a2414', .3, em=.3)
        box(S, (-3.6, 1.45, -6.05), (.6, .42, .02), '#ff6a1a', .2, em=1.0 + .25 * math.sin(t * 9) * math.sin(t * 5.3))
        # interior counter + menu boards
        box(S, (-.6, .7, -5.7), (1.6, .7, .3), '#a83a2a', .3, em=.25); box(S, (-.6, 1.43, -5.7), (1.65, .04, .35), '#f4ece0', .4, em=.4)
        for i, x in enumerate((-2.0, 0.0, 1.8)):
            box(S, (x, 3.0, -6.18), (.75, .38, .02), '#2a2a2a', .2, em=.3)
            for k in range(4): box(S, (x - .2, 3.2 - k * .15, -6.15), (.4, .025, .01), '#f6f0dc', em=.8)
        # tables in the window
        for x in (-3.4, .9): box(S, (x, 1.0, -4.6), (.55, .04, .4), '#d82a2a', .2, em=.3); box(S, (x, .5, -4.6), (.05, .5, .05), '#1a1a20')
        for i, (x, z, yaw, c, sit) in enumerate(((-2.6, -5.2, .3, '#3a8a5a', False), (.2, -4.9, .5, '#d8a03a', True), (1.6, -4.9, -.5, '#8a3ac8', True), (-.9, -5.9, 0.0, '#ffffff', False))):
            customer(S, (x, 0, z), yaw, c, sit=sit, t=t, ph=i)
        box(S, (-.9, 3.05, -5.85), (.26, .1, .26), '#ffffff', .2)                          # chef hat
    nc(S, shop)
    # window frames + mullions of the shop front
    def frames():
        fc = '#1a1a22'
        for x in (-4.95, -1.3, 2.35): box(S, (x, 2.0, -4.0), (.08, 1.6, .08), fc, .4)
        box(S, (-1.3, 3.55, -4.0), (3.7, .08, .1), fc, .4)
        box(S, (-1.3, .25, -4.1), (3.7, .25, .1), '#3a1a20', .3)                          # stall riser
        box(S, (-1.3, .52, -3.95), (3.75, .04, .15), '#8a8a96', .5)                       # ledge
        box(S, (-1.3, 2.9, -4.0), (3.7, .035, .03), fc, .4)
        # door (recessed) with lit glass top
        box(S, (3.65, 1.65, -4.4), (.95, 1.65, .06), '#3a1e18', .3)
        box(S, (3.65, 2.3, -4.33), (.68, .7, .02), '#ffcf86', .2, em=.9)
        box(S, (3.65, 1.5, -4.32), (.75, .04, .04), '#1a1a22', .4)
        box(S, (3.0, 1.35, -4.28), (.04, .18, .04), '#d8c070', .8)
        box(S, (3.65, .06, -4.0), (.95, .06, .45), '#4a4a56', .3)                           # step
    frames()
    # OPEN sign in window + neon PIZZA sign (flicker)
    fl = sign_on * (0.25 if (hsh(int(t * 14)) > .93) else 1.0)
    tbox(S, (1.4, 2.4, -4.02), (.45, .17, .02), '#ffffff', timg('open', lambda: _neon_img('OPEN', (90, 230, 255), (320, 120), 80)), em=1.0)
    nimg = timg(('pz', fl > .5), lambda: _neon_img('PIZZA', (255, 70, 110), (520, 160), 116, 1.0 if fl > .5 else .2))
    nc(S, lambda: tbox(S, (-.6, 4.95, -3.85), (2.0, .55, .05), '#ffffff', nimg, em=1.0))
    box(S, (-.6, 4.95, -3.92), (2.1, .62, .04), '#140810', .3)
    for x in (-2.0, .8): S.rs.cap(V(x, 5.5, -3.88), V(x, 5.8, -3.95), .02, M('#202028'))
    _awning(S, -5.0, 2.4, 3.85, -4.0, 1.2)
    # ---- upstairs: office windows (cyan) with silhouettes; third one dimmer with half blind
    for i, x in enumerate((-3.6, -.6, 2.4)):
        lit = office_lit if i < 2 else office_lit * .55
        tbox(S, (x, 6.8, -3.97), (1.15, 1.35, .04), '#ffffff', timg(('upwin', i), lambda i=i: _upwin_img(i)), em=.95 * lit + .05)
        fc = '#20141a'
        for sx in (-1, 1): box(S, (x + sx * 1.2, 6.8, -3.9), (.07, 1.42, .06), fc, .3)
        for sy in (-1, 1): box(S, (x, 6.8 + sy * 1.38, -3.9), (1.27, .07, .06), fc, .3)
        box(S, (x, 6.8, -3.9), (.05, 1.35, .04), fc, .3); box(S, (x, 6.95, -3.9), (1.15, .05, .04), fc, .3)
        box(S, (x, 5.32, -3.75), (1.35, .07, .25), '#8a5a4a', .3)                         # sill
        if i == 2: box(S, (x, 7.6, -3.92), (1.1, .5, .02), '#c8c4b4', .3)                # half blind
    # small AC unit under the right window
    box(S, (2.4, 5.0, -3.6), (.5, .3, .35), '#b8bcc8', .4)
    # house number + mail slot + wall lamps
    for x in (-5.2, 4.95):
        box(S, (x, 3.2, -3.85), (.1, .18, .1), '#1a1a22', .5)
        S.rs.ell(V(x, 3.05, -3.8), V(.12, .14, .12), M('#ffd890', .2, 1.2))
    # ---- neighbours
    def nb():
        building(S, (-10.4, 6.2, -5.4), (4.6, 6.2, 1.4), '#202a48', seed=3, t=t, p=.5, cell=(1.3, 1.6), shade=.5, roof='#1a2230')
        box(S, (-10.4, 12.5, -5.2), (4.8, .2, 1.6), '#1a2230', .3)
        building(S, (10.6, 4.4, -5.0), (4.8, 4.4, 1.0), '#3a3040', seed=4, t=t, p=.4, cell=(1.4, 1.5), shade=.5, roof='#2a2018', margin=(.2, .3))
        box(S, (10.6, 1.3, -3.95), (3.5, 1.1, .05), '#2a3a4a', .6)                       # dark shop window (closed)
        box(S, (10.6, 2.8, -3.9), (3.9, .4, .1), '#1a2a3a', .3)
        for k in range(10): box(S, (6.5 + k * .8, .75, -3.97), (.38, .7, .03), '#4a5560' if k % 2 else '#3a4450', .6)   # roller shutter look
    nc(S, nb)
    # ---- sidewalk props
    street_lamp2(S, 5.4, 1.0, 5.2)
    street_lamp2(S, -9.0, 1.0, 5.2)
    trash_can(S, (-4.6, 0, .6))
    hydrant(S, (6.6, 0, 1.0))
    menu_aframe(S, (-3.9, 0, -2.2), .35)
    car2005(S, (-6.5, 0, 3.2), 0, '#3a6ad8', 0)
    car2005(S, (9.0, 0, 3.0), PI, '#c8c4bc', 0, .95)
    # curb
    nc(S, lambda: box(S, (0, .08, 1.75), (30, .08, .15), '#7a7e8a', .2))
    # moving car light streak on the far lane
    xx = ((t * 9) % 60) - 30
    box(S, (xx, .6, 7.5), (1.0, .05, .04), '#ff3030', em=1.0)

def street_ground(t=0.0):
    """sidewalk tiles z<1.6, curb, asphalt road z>1.9 with dashed lane, warm pool under lamps / shop"""
    tileA = r3.hexc('#4a4e62'); tileB = r3.hexc('#44485c'); seam = r3.hexc('#2e3142')
    asp = r3.hexc('#22253a'); lane = r3.hexc('#d8c060'); warm = r3.hexc('#ffb060'); cy = r3.hexc('#5ad8ff')
    def f(x, z):
        sw = z < 1.6
        ix = np.floor(x / 1.0); iz = np.floor(z / 1.0)
        tc = np.where(((ix + iz) % 2 == 0)[:, None], tileA[None], tileB[None]) * (.92 + .16 * _hash(ix, iz, 7.0))[:, None]
        sm = ((x - ix) < .04) | ((z - iz) < .04)
        tc = np.where(sm[:, None], seam[None], tc)
        rc = asp[None] * (.9 + .15 * _hash(np.floor(x * 3), np.floor(z * 3), 1.0))[:, None]
        ln = (np.abs(z - 7.0) < .08) & (((x + 50) % 3.0) < 1.6)
        rc = np.where(ln[:, None], lane[None], rc)
        col = np.where(sw[:, None], tc, rc)
        # warm light from the shop window + lamps, cyan spill from upstairs
        g = np.exp(-((x + 1.0) ** 2 / 14 + (z + 2.6) ** 2 / 4)) * 1.0
        g += np.exp(-((x - 6.4) ** 2 / 3 + (z - 1.0) ** 2 / 4)) * .9 + np.exp(-((x + 8.0) ** 2 / 3 + (z - 1.0) ** 2 / 4)) * .9
        col = col * (1 + g[:, None] * warm[None] * .9)
        # shop interior floor (seen through the shop opening): warm checker
        ins = z < -4.05
        ck = ((np.floor(x / .6) + np.floor(z / .6)) % 2 == 0)
        ic = np.where(ck[:, None], r3.hexc('#f4dcb0')[None], r3.hexc('#7a3a2a')[None]) * 1.5
        col = np.where(ins[:, None], ic, col)
        return col.astype(np.float32)
    return f

# ====================================================================== 3. PIZZERIA interior
def pizza(S, p, r=.42, yaw=0.0, slices_missing=0):
    O = V(*p); R = Ry(yaw)
    S.rs.box(O + V(0, .02, 0), V(r * 1.1, .015, r * 1.1), M('#c8ccd4', .7), R)               # tray
    S.rs.ell(O + V(0, .05, 0), V(r, .04, r), M('#d89a40', .3), R)                              # crust
    S.rs.ell(O + V(0, .075, 0), V(r * .86, .025, r * .86), M('#f4c84a', .35), R)                # cheese
    rng = random.Random(3)
    for i in range(9):
        a = i * 2.4; rr = r * (.2 + .55 * ((i * .37) % 1))
        S.rs.ell(O + R @ V(math.cos(a) * rr, .1, math.sin(a) * rr), V(.07, .012, .07), M('#c0302a', .3), R)
    for i in range(4):
        a = i * 1.7 + .5
        box(S, O + R @ V(math.cos(a) * r * .5, .1, math.sin(a) * r * .5), (.05, .01, .02), '#3a8a3a', .2, R=R @ Ry(a))
def bistro_table(S, p, cloth=True, seed=1, t=0.0):
    O = V(*p)
    box(S, O + V(0, .03, 0), V(.35, .03, .35), '#1a1a20', .4)
    box(S, O + V(0, .5, 0), V(.05, .5, .05), '#1a1a20', .4)
    if cloth:
        S.rs.box(O + V(0, 1.02, 0), V(.72, .04, .72), mat('#ffffff', .2, 0, tx_check, dict(w=.18)), None)
        S.rs.box(O + V(0, .85, 0), V(.74, .15, .74), mat('#ffffff', .2, 0, tx_check, dict(w=.18)), Ry(0))
    else: box(S, O + V(0, 1.02, 0), V(.72, .04, .72), '#6a4428', .3)
    for k, (dx, dz) in enumerate(((-1.0, 0), (1.0, 0))):
        Q = O + V(dx, 0, dz)
        box(S, Q + V(0, .62, 0), V(.3, .04, .3), '#8a3a2a', .3)
        for sx in (-1, 1):
            for sz in (-1, 1): box(S, Q + V(sx * .24, .3, sz * .24), V(.03, .3, .03), '#2a1a14', .3)
        box(S, Q + V(dx * .27, 1.1, 0), V(.03, .45, .28), '#8a3a2a', .3)
    # bottle + candle
    box(S, O + V(.25, 1.25, -.2), (.05, .18, .05), '#2a6a3a', .8)
    S.rs.cap(O + V(-.2, 1.06, .15), O + V(-.2, 1.2, .15), .04, M('#f4f0e0', .2))
    S.rs.ell(O + V(-.2, 1.27 + .01 * math.sin(t * 17 + seed), .15), V(.025, .045, .025), M('#ffb030', .1, 1.3))
def pizzeria_int(S, t=0.0, open_sign=1.0):
    """warm interior. Back wall z=-4.3 (oven + menu board), counter z~-2.4 (top y=1.45), side walls x=±7.
    Free zone x[-3,3] z[-.5,2.5].  Cam e.g. ((0,2.6,9),(0,2.4,-3),44)."""
    wall = '#b8502e'; wall2 = '#e8d2a8'
    def shell():
        # back wall: lower tiles (green/cream) + upper warm plaster
        S.rs.box(V(0, 1.2, -4.4), V(8, 1.2, .1), mat('#ffffff', .3, 0, tx_check, dict(w=.3, a='#2a6a4a', b='#efe6cc', ax=(0, 1))))
        box(S, (0, 6.2, -4.4), (8, 3.8, .1), wall2, .1)
        box(S, (0, 2.45, -4.28), (8, .06, .04), '#7a3a22', .3)
        for x in (-7.2, 7.2): box(S, (x, 5, 0), (.15, 5, 5), wall, .1)
        box(S, (0, 10, 0), (8, .1, 5), '#4a2418')
        for x in range(-6, 7, 3): box(S, (x, 9.7, 0), (.15, .25, 5), '#3a1a10', .3)  # ceiling beams
    nc(S, shell)
    # oven (brick block + stepped dome) with fire glow, right of the counter
    ox = 3.6
    def oven():
        S.rs.box(V(ox, 1.6, -3.7), V(1.5, 1.6, .6), mat('#9a4a2a', .1, 0, tx_brick, dict(bw=.4, bh=.18, mortar='#4a2418')))
        for k in range(4): box(S, (ox, 3.3 + k * .28, -3.75), (1.4 - k * .3, .15, .55 - k * .08), _shade('#8a4026', 1 - .05 * k), .1)
        box(S, (ox, 5.6, -3.95), (.25, 1.6, .25), '#6a3020', .2)                             # chimney
        box(S, (ox, 1.75, -3.08), (.8, .55, .03), '#1a0a06')
        box(S, (ox, 2.35, -3.06), (.9, .07, .05), '#c87a3a', .3)                             # arch lintel
        fl = .9 + .3 * math.sin(t * 11) * math.sin(t * 7.3)
        box(S, (ox, 1.5, -3.06), (.65, .3, .02), '#ff6a1a', .2, em=fl)
        for k in range(3): S.rs.ell(V(ox - .3 + k * .3, 1.45 + .05 * math.sin(t * 13 + k), -3.04), V(.1, .18 + .05 * math.sin(t * 9 + k * 2), .02), M('#ffc040', .1, 1.3))
        box(S, (ox, 1.0, -2.98), (1.0, .06, .14), '#6a3020', .2)
        for k in range(5): box(S, (ox + 1.2, .2 + k * .16, -2.7 + (k % 2) * .05), (.35, .07, .1), '#7a5030', .1, R=Ry(.1 * k))   # firewood
        S.rs.cap(V(5.4, .2, -2.9), V(5.2, 3.0, -3.1), .04, M('#8a6038', .3))                    # peel
        box(S, (5.43, .45, -2.88), (.35, .4, .02), '#c8a070', .3, R=Rz(-.07))
    oven()
    # menu board + neon name above the counter
    mx = -.9
    tbox(S, (mx, 4.75, -4.25), (1.9, 1.15, .05), '#2a2a2a', timg('menu_d', lambda: _menu_img(True)), em=.45)
    box(S, (mx, 4.75, -4.3), (2.0, 1.25, .04), '#5a3a20', .3)
    tbox(S, (mx, 6.55, -4.25), (2.3, .45, .05), '#ffffff', timg('pz_name', lambda: _neon_img('PIZZA NAPOLI', (255, 80, 90), (720, 150), 96)), em=1.0)
    # wall shelf with tomato cans / jars left of the menu
    box(S, (-4.6, 3.3, -4.15), (1.0, .04, .2), '#6a4428', .3)
    for k in range(6):
        c = ('#d83a2a', '#e8c040', '#3a8a3a')[k % 3]
        S.rs.cap(V(-5.4 + k * .3, 3.35, -4.12), V(-5.4 + k * .3, 3.62, -4.12), .1, M(c, .5))
    box(S, (-4.6, 4.3, -4.15), (1.0, .04, .2), '#6a4428', .3)
    for k in range(4): box(S, (-5.3 + k * .45, 4.55, -4.12), (.16, .22, .14), ('#f4e6c8', '#c8402a')[k % 2], .4)
    # string lights
    for i in range(22):
        x = -7 + i * .66; y = 8.0 - .4 * math.sin(i / 21 * PI)
        S.rs.ell(V(x, y, -4.0), V(.07, .09, .07), M(('#ffd060', '#ff6040', '#80ff90', '#60c0ff')[i % 4], .2, .7 + .4 * (math.sin(t * 3 + i) > 0)))
    # counter (front faces +z, striped) with register, pizzas, glass display, shakers
    cx = -.8
    def counter_():
        box(S, (cx, .72, -2.45), (2.8, .72, .55), '#c8402a', .2)
        S.rs.box(V(cx, .72, -1.88), V(2.75, .66, .02), mat('#ffffff', .2, 0, tx_stripes, dict(cols=['#d8402a', '#f4ecd8'], w=.35)), None)
        box(S, (cx, 1.48, -2.45), (2.9, .05, .62), '#efe8dc', .5)
        box(S, (cx + 1.6, 1.75, -2.5), (.9, .25, .45), '#c8e8f0', .8, em=.15)                # glass display
        for k in range(3): pizza(S, (cx + 1.1 + k * .5, 1.53, -2.5), .2, k)
    counter_()
    pizza(S, (cx - .6, 1.53, -2.25), .5)
    box(S, (cx - 2.3, 1.75, -2.5), (.35, .22, .3), '#2a2a32', .5)                               # register
    box(S, (cx - 2.3, 2.0, -2.35), (.25, .1, .02), '#40ff80', em=.8)
    pizza_stack(S, (cx + .55, 1.53, -2.65), 3, .3, 5)
    box(S, (cx - 1.5, 1.62, -2.6), (.08, .12, .08), '#e8402a', .4); box(S, (cx - 1.32, 1.62, -2.6), (.08, .12, .08), '#f4e060', .4)   # shakers
    for k in range(3): box(S, (cx - 1.0 + k * .05, 1.56 + k * .02, -2.0), (.12, .01, .12), '#ffffff', .1, R=Ry(.3 * k))   # napkins
    # tables at the sides
    bistro_table(S, (-5.3, 0, .6), seed=1, t=t)
    bistro_table(S, (5.3, 0, .8), seed=2, t=t)
    pizza(S, (5.3, 1.07, .8), .35)
    # wall frames + clock + plant + OPEN sign
    framed(S, (-6.95, 4.2, 1.0), timg('poster', _poster_img), .5, .7, yaw=PI / 2)
    framed(S, (-3.1, 5.6, -4.27), timg('poster', _poster_img), .32, .45, frame='#5a3a20')
    tbox(S, (2.0, 5.2, -4.25), (.6, .23, .04), '#ffffff', timg('open', lambda: _neon_img('OPEN', (90, 230, 255), (320, 120), 80)), em=open_sign)
    wall_clock2(S, (1.9, 6.6, -4.28), 0, 9, 30, .9)
    plant(S, (6.3, 0, -3.3), 1.2, seed=5)
    # hanging pendant lamps
    for x in (-3.5, 0, 3.5): ceiling_lamp(S, (x, 10, 2.5), 1.0, 2.9)

def pizzeria_floor():
    a = r3.hexc('#1e1a1e'); b = r3.hexc('#efe6d4'); warm = r3.hexc('#ffb060')
    def f(x, z):
        k = ((np.floor(x / .9) + np.floor(z / .9)) % 2) == 0
        col = np.where(k[:, None], a[None], b[None])
        g = np.exp(-((x - 3.6) ** 2 / 3 + (z + 2.6) ** 2 / 2)) * .8
        col = col * (1 + g[:, None] * warm[None] * .8)
        return col.astype(np.float32)
    return f

# ====================================================================== 4. ZOO (day, 2005)
def rock(S, p, s=1.0, seed=1, col='#a89a86'):
    rng = random.Random(seed); O = V(*p)
    for k in range(3):
        sz = V(rng.uniform(.6, 1.0), rng.uniform(.45, .8), rng.uniform(.6, 1.0)) * s
        R = Ry(rng.uniform(0, 3)) @ Rx(rng.uniform(-.3, .3)) @ Rz(rng.uniform(-.3, .3))
        box(S, O + V(rng.uniform(-.5, .5) * s, sz[1] * .7, rng.uniform(-.4, .4) * s), sz, _shade(col, rng.uniform(.85, 1.1)), .05, R=R)
def lowtree(S, x, z, s=1.0, seed=1, leaf='#3f9a4a'):
    """chunky voxel-ish tree: trunk + core canopy block + smaller offset blocks (y-rotated only, crisp silhouette)"""
    rng = random.Random(seed)
    box(S, (x, 1.0 * s, z), (.18 * s, 1.0 * s, .18 * s), '#6a4428', .1, R=Ry(.4))
    box(S, (x, 2.7 * s, z), (.85 * s, .65 * s, .85 * s), _shade(leaf, .95), .05, R=Ry(rng.uniform(0, 1.5)))
    for k in range(5):
        a = k / 5 * 2 * PI + rng.uniform(-.3, .3)
        c = (x + math.cos(a) * .6 * s, (2.45 + rng.uniform(-.2, .7)) * s, z + math.sin(a) * .6 * s)
        ss = rng.uniform(.35, .5) * s
        box(S, c, (ss, ss * .8, ss), _shade(leaf, rng.uniform(.85, 1.18)), .05, R=Ry(rng.uniform(0, 1.5)))
    box(S, (x, 3.5 * s, z), (.5 * s, .3 * s, .5 * s), _shade(leaf, 1.15), .05, R=Ry(rng.uniform(0, 1.5)))
def palm(S, x, z, h=6.0, seed=1, t=0.0):
    rng = random.Random(seed); lean = rng.uniform(-.25, .25)
    prev = V(x, 0, z); n = 7
    for i in range(1, n + 1):
        k = i / n
        q = V(x + lean * h * k * k, h * k, z + .3 * lean * h * k * k)
        S.rs.box((prev + q) / 2, V(.17 - .05 * k, h / n / 2 + .04, .17 - .05 * k), M(_shade('#8a6a44', .9 + .15 * (i % 2)), .05), Ry(i * .5) @ Rz(-lean * k * 1.2))
        prev = q
    top = prev
    for f in range(8):
        a = f / 8 * 2 * PI + rng.uniform(-.2, .2); sw = .06 * math.sin(t * 1.3 + f)
        R = Ry(a) @ Rz(.0) @ Rx(.55 + sw + (f % 2) * .25)
        for seg in range(2):
            Rs = R @ Rx(.35 * seg)
            c = top + R @ V(0, 0, .8) + Rs @ V(0, 0, .8 * seg) if seg else top + R @ V(0, 0, .8)
            box(S, c, (.32 - .08 * seg, .03, .82), _shade('#3aa24a', .9 + .1 * seg), .1, R=Rs)
    S.rs.ell(top - V(0, .15, 0), V(.28, .22, .28), M('#6a4a2a', .1))
def bush(S, p, s=1.0, seed=1, col='#4cae4a', flowers=False):
    rng = random.Random(seed); O = V(*p)
    for k in range(4):
        ss = rng.uniform(.32, .5) * s
        R = Ry(rng.uniform(0, 3)) @ Rx(rng.uniform(.3, .8)) @ Rz(rng.uniform(.3, .8))
        box(S, O + V(rng.uniform(-.45, .45) * s, ss * .9, rng.uniform(-.35, .35) * s), (ss, ss * .8, ss), _shade(col, rng.uniform(.85, 1.15)), .05, R=R)
    if flowers:
        for k in range(5): box(S, O + V(rng.uniform(-.5, .5) * s, rng.uniform(.55, .9) * s, rng.uniform(-.1, .45) * s), (.07, .07, .07), rng.choice(('#ff5a8a', '#ffd23f', '#ffffff')), .2, R=Ry(k) @ Rx(.6))
def fence_wood(S, x0, x1, z, h=1.25, step=1.1):
    n = int((x1 - x0) / step)
    for i in range(n + 1):
        x = x0 + i * step
        box(S, (x, h / 2, z), (.08, h / 2 + .05, .08), '#7a5432', .1)
        box(S, (x, h + .08, z), (.1, .05, .1), '#6a4428', .1)
    for y in (.45, .95):
        box(S, ((x0 + x1) / 2, y, z + .05), ((x1 - x0) / 2, .06, .04), '#8a6038', .1)
def visitor(S, p, yaw=0.0, col='#ff6f9e', t=0.0, ph=0.0, kid=False):
    s = .72 if kid else 1.0
    customer(S, (p[0], 0, p[2]), yaw, col, '#e8b48f', '#3a2416', sit=False, t=t, ph=ph) if not kid else None
    if kid:
        R = Ry(yaw); O = V(*p)
        box(S, O + R @ V(0, .9, 0), V(.25, .3, .16), col, .1, R=R); box(S, O + R @ V(0, .3, 0), V(.2, .3, .12), '#3a4a8a', .1, R=R)
        box(S, O + R @ V(0, 1.45, 0), V(.22, .24, .2), '#d7a07a', .1, R=R)
    else:
        R = Ry(yaw); O = V(*p)
        for sx in (-1, 1): box(S, O + R @ V(sx * .15, .45, 0), V(.12, .45, .13), '#3a3a50', .1, R=R)
def zoo_sign(S, p, yaw=0.0):
    R = Ry(yaw); O = V(*p)
    img = timg('zoo_sign', lambda: _sign_img('SAN DIEGO ZOO', (900, 220), (46, 110, 58), (255, 246, 208), F_BLACK, 100, border=(250, 200, 60)))
    for sx in (-1, 1):
        box(S, O + R @ V(sx * 2.3, 1.7, 0), V(.3, 1.7, .3), '#8a6038', .1, R=R)
        box(S, O + R @ V(sx * 2.3, 3.5, 0), V(.38, .12, .38), '#6a4428', .1, R=R)
        rock(S, tuple(O + R @ V(sx * 2.3, 0, .3)), .55, seed=7 + sx)
    tbox(S, O + R @ V(0, 3.05, .05), V(2.5, .6, .12), '#2e6e3a', img, R=R, gl=.2, em=.15)
    # little animal silhouettes on top
    box(S, O + R @ V(-1.2, 3.85, .05), V(.35, .2, .06), '#f0b030', .2, R=R); box(S, O + R @ V(-.85, 4.05, .05), V(.12, .2, .06), '#f0b030', .2, R=R)
    box(S, O + R @ V(1.1, 3.9, .05), V(.45, .25, .06), '#8c92a6', .2, R=R); box(S, O + R @ V(1.6, 3.85, .05), V(.12, .3, .06), '#8c92a6', .2, R=R)
def zoo2(S, t=0.0, elephants=False, sign=True):
    """San Diego Zoo 2005, sunny. Visitor path z[3,5.6]; wooden fence z=2.6; enclosure z<2.6 (dirt, pool, rocks).
    Free: x[-3,1] z[3,5]. Elephant spot (1.3,0,-2.5) (pass elephants=True to draw the cshots elephants for tests)."""
    # far hills + sky deco (no shadows)
    def far():
        # faceted ridges: boxes rotated 45deg around their long axis (triangular roof profile), sunk in the ground
        for i, (x, z, w, h, c, a) in enumerate(((-34, -70, 22, 11, '#6aa85a', .2), (-8, -78, 26, 14, '#5f9e55', -.1), (22, -72, 24, 12, '#73b062', .15),
                                                 (46, -66, 18, 9, '#6aa85a', -.3), (-18, -52, 14, 6, '#7cbb66', -.2), (12, -50, 12, 5, '#84c26c', .25), (34, -48, 10, 5, '#7cbb66', 0))):
            R = Ry(a) @ Rz(PI / 4)
            box(S, (x, 0, z), (h, h, w), c, .02, R=Ry(a + PI / 2) @ Rz(PI / 4) @ Rx(0))
            box(S, (x + w * .35, 0, z + 3), (h * .7, h * .7, w * .5), _shade(c, 1.1), .02, R=Ry(a + PI / 2 + .4) @ Rz(PI / 4))
        rng = random.Random(4)
        for k in range(26):
            x = rng.uniform(-45, 45); z = rng.uniform(-40, -22)
            lowtree(S, x, z, rng.uniform(1.0, 1.8), seed=k, leaf=rng.choice(('#3f9a4a', '#4cae55', '#358a42')))
        for k in range(4):
            cx = -30 + k * 20 + (t * .4) % 10; cy = 26 + 3 * (k % 2)
            for j in range(3): S.rs.ell(V(cx + j * 1.6, cy + (j == 1) * .8, -80), V(2.0, 1.2, 1.0), M('#ffffff', .0, .9))
        # distant visitors on a far path (right)
        cols = ('#ff6f9e', '#ffcf33', '#3d6fd8', '#e04a3a', '#2f9e6a', '#ffffff')
        for k in range(7):
            x = 9 + k * 1.3 + .4 * math.sin(t * .5 + k); z = 4.0 + (k % 3) * .6
            visitor(S, (x, 0, z), -PI / 2 + .3 * (k % 2), cols[k % len(cols)], t, k, kid=(k % 3 == 2))
    nc(S, far)
    # enclosure: back rock wall, rocks, pool, logs, hay
    def encl():
        for i, x in enumerate(range(-14, 16, 3)):
            rock(S, (x + 1.2 * math.sin(i), 0, -9.5 - (i % 3)), 2.2 + .5 * (i % 2), seed=20 + i, col='#b8a88e')
        for i, (x, z, s) in enumerate(((-4.5, -4.8, 1.0), (-2.2, -6.2, 1.4), (4.6, -6.5, 1.3), (6.2, -3.5, .9), (-6.5, -2.5, .8), (2.6, .6, .5))):
            rock(S, (x, 0, z), s, seed=40 + i)
        # pool rim stones
        for k in range(16):
            a = k / 16 * 2 * PI
            box(S, (-3.2 + math.cos(a) * 2.25, .12, -1.6 + math.sin(a) * 1.35), (.35, .14, .25), _shade('#b4a690', .9 + .2 * (k % 2)), .1, R=Ry(-a))
        # logs
        for k, (x, z, a) in enumerate(((4.5, -1.0, .4), (5.2, -1.8, -.3))):
            S.rs.cap(V(x - math.cos(a), .25, z - math.sin(a)), V(x + math.cos(a), .25, z + math.sin(a)), .25, M('#7a5432', .1))
        # hay pile
        for k in range(6): box(S, (-6.8 + (k % 3) * .35, .15 + (k // 3) * .2, .4 + (k % 2) * .2), (.4, .12, .3), '#e8c860', .05, R=Ry(k))
        lowtree(S, -6.5, -6.5, 1.3, 3); lowtree(S, 8.0, -8.0, 1.5, 4); lowtree(S, -11.0, -3.0, 1.4, 8)
        palm(S, 6.8, -1.2, 7.0, 1, t); palm(S, -8.5, -6.5, 8.0, 2, t)
    encl()
    # visitor side: fence, path border, bushes, palms, benches, sign
    fence_wood(S, -9.0, 9.0, 2.6)
    for i, x in enumerate((-8.0, -6.6, 4.2, 6.0, 8.6)):
        bush(S, (x, 0, 2.15), .9, seed=i, flowers=(i % 2 == 0))
    palm(S, 3.6, 7.2, 6.5, 3, t); palm(S, -10.5, 6.0, 7.2, 4, t)
    bush(S, (-9.6, 0, 4.4), 1.1, 6, flowers=True); bush(S, (5.6, 0, 6.6), 1.0, 7); bush(S, (2.4, 0, 6.4), .8, 9, flowers=True)
    # path-side stones + trash bin + lamp
    for k in range(10): box(S, (-9 + k * 2.1, .06, 2.95), (.25, .07, .15), '#c8bca4', .1, R=Ry(.3 * k))
    box(S, (3.0, .45, 5.9), (.25, .45, .25), '#2a7a4a', .3); box(S, (3.0, .93, 5.9), (.28, .04, .28), '#1a5a34', .3)
    # bench
    for x in (5.2,):
        box(S, (x, .55, 6.3), (.9, .05, .25), '#a06a3a', .2); box(S, (x, .95, 6.55), (.9, .2, .04), '#a06a3a', .2)
        for sx in (-1, 1): box(S, (x + sx * .75, .28, 6.35), (.05, .28, .22), '#2a2a30', .4)
    if sign: zoo_sign(S, (-5.2, 0, 1.4), .25)
    # info plaque at the fence
    img = timg('ele_plaque', lambda: _sign_img('ELEPHANTS', (512, 200), (250, 240, 210), (60, 40, 20), F_BLACK, 70, border=(120, 80, 40), sub='Elephas maximus', subcol=(120, 80, 40)))
    box(S, (-1.0, .6, 2.85), (.05, .6, .05), '#5a3a20')
    tbox(S, (-1.0, 1.25, 2.9), (.55, .22, .04), '#f4ecd0', img, R=Rx(-.5), em=.1)
    if elephants:
        from cshots import elephant
        elephant(S, (1.3, 0, -2.5), -.5, t)
        elephant(S, (4.6, 0, -5.5), -.9, t + 1.3, .85)

def zoo_ground2(t=0.0):
    """grass outside, sandy path z[3,5.6], dirt in the enclosure (z<2.6) with a water pool at (-3.2,-1.6)"""
    g1 = r3.hexc('#8fcf6a'); g2 = r3.hexc('#82c25e'); path = r3.hexc('#d4b880'); path2 = r3.hexc('#c8ac76')
    dirt = r3.hexc('#c9a678'); dirt2 = r3.hexc('#bd9a6c'); water = r3.hexc('#3aa8d8'); water2 = r3.hexc('#8ad8f4'); mud = r3.hexc('#8a6a4a')
    def f(x, z):
        ix = np.floor(x / 1.3); iz = np.floor(z / 1.3)
        gr = np.where(((ix + iz) % 2 == 0)[:, None], g1[None], g2[None]) * (.94 + .12 * _hash(ix, iz, 3.0))[:, None]
        # path with stone edges
        pw = (z > 3.0 + .25 * np.sin(x * .3)) & (z < 5.6 + .2 * np.sin(x * .25 + 1))
        pt = np.where(((np.floor(x / .7) + np.floor(z / .7)) % 2 == 0)[:, None], path[None], path2[None])
        col = np.where(pw[:, None], pt, gr)
        # enclosure dirt with grass tufts patches
        en = z < 2.55
        dk = _hash(np.floor(x / 1.7), np.floor(z / 1.7), 9.0)
        dc = np.where((dk > .5)[:, None], dirt[None], dirt2[None])
        dc = np.where((dk > .9)[:, None], g2[None] * .9, dc)
        col = np.where(en[:, None], dc, col)
        # pool
        d = ((x + 3.2) / 2.0) ** 2 + ((z + 1.6) / 1.15) ** 2
        rip = np.sin(x * 3 + t * 2) * np.sin(z * 4 - t * 1.5)
        wc = np.where((rip > .55)[:, None], water2[None], water[None])
        col = np.where((d < 1.0)[:, None], wc, col)
        col = np.where(((d >= 1.0) & (d < 1.35))[:, None], mud[None], col)
        return col.astype(np.float32)
    return f

# ====================================================================== 5. TECH CAMPUS (night, 2006)
def google_hq(S, t=0.0, sign_txt='GOOGLE'):
    """night campus: colourful low-poly glass building, front face z=-6; plain-text sign; lawn, path, lamps,
    bikes, umbrellas. Free: x[-3,3] z[-1,4].  Cam e.g. ((0,2.4,12),(0,3.6,-6),48)."""
    def bg():
        pl = 'city2' if os.path.exists('/home/claude/c2e1/plates/city2.png') else 'city'
        S.rs.box(V(0, 26, -90), V(80, 46, .05), mat('#ffffff', 0, .8, tx_img, dict(img=pimg(pl), faces=('+z',))))
        rng = random.Random(31)
        for k in range(30):
            x = rng.uniform(-60, 60); z = rng.uniform(-45, -25)
            lowtree(S, x, z, rng.uniform(1.4, 2.2), seed=k, leaf='#1e3a3a')
    nc(S, bg)
    # main building: 3 stacked glass floors with lit office windows, coloured fins
    def bld():
        for fl in range(3):
            y = 1.6 + fl * 3.0
            building(S, (0, y, -8.5), (10, 1.5, 2.5), '#2a3a6a', seed=50 + fl, t=t, p=.6, cell=(.8, 3.0), margin=(.07, .1), shade=.4, glass='#1a2a58', wk=.85, base=0.0, topm=0.0)
            box(S, (0, y - 1.5, -6.0), (10.1, .1, .12), '#e8ecf4', .4)
        box(S, (0, 9.2, -8.5), (10.4, .2, 2.7), '#e8ecf4', .3)
        cols = ('#3a7ae8', '#e85a3a', '#f0c23a', '#3ab45a', '#a05ae8')     # playful primary fins (generic)
        for i in range(-10, 11, 2):
            box(S, (i, 4.6, -5.9), (.1, 4.6, .14), cols[(i // 2) % 5], .3, em=.25)
        # entrance canopy + doors
        box(S, (0, 3.4, -4.8), (2.6, .12, 1.4), '#e8ecf4', .3)
        for sx in (-1, 1): box(S, (sx * 2.4, 1.7, -3.6), (.1, 1.7, .1), '#c8ccd8', .6)
        box(S, (0, 1.4, -5.95), (1.6, 1.4, .05), '#ffe8b0', .2, em=.9)
        box(S, (0, 1.4, -5.9), (.04, 1.4, .04), '#202430', .5)
    nc(S, bld)
    # sign: plain white text on a dark roof panel (text only, no logo)
    img = timg(('campus_sign', sign_txt), lambda: _sign_img(sign_txt, (1000, 200), (14, 18, 40), (245, 248, 255), F_BLACK, 130))
    box(S, (0, 10.4, -7.5), (4.3, .95, .1), '#0e1228', .3)
    tbox(S, (0, 10.4, -7.38), (4.1, .82, .04), '#ffffff', img, em=1.0)
    for sx in (-1, 1): box(S, (sx * 3.2, 9.7, -7.6), (.08, .45, .08), '#30344a', .4)
    # second building (side) + bridge
    nc(S, lambda: building(S, (-16, 4.5, -10), (5, 4.5, 3), '#22305a', seed=61, t=t, p=.6, cell=(1.2, 1.5), shade=.45, wk=1.0))
    nc(S, lambda: building(S, (16, 3.5, -9), (5, 3.5, 3), '#2a2850', seed=62, t=t, p=.5, cell=(1.2, 1.5), shade=.45, wk=1.0))
    # lawn deco: umbrellas, bikes, benches, lamps, low trees
    ucol = ('#e85a3a', '#f0c23a', '#3ab45a', '#3a7ae8')
    for i, (x, z) in enumerate(((-7.5, -1.5), (7.0, -1.0), (-9.5, 1.5))):
        S.rs.cap(V(x, 0, z), V(x, 2.2, z), .04, M('#d8d8e0', .6))
        for k in range(6):
            a = k / 6 * 2 * PI
            box(S, (x + math.cos(a) * .55, 2.15, z + math.sin(a) * .55), (.55, .04, .32), ucol[(i + k) % 4] if k % 2 == 0 else '#f4f4f4', .2, R=Ry(-a) @ Rz(.3))
        box(S, (x, .75, z), (.6, .04, .6), '#e8e8ee', .4); box(S, (x, .38, z), (.05, .38, .05), '#8a8a96', .5)
    for i, x in enumerate((5.0, 5.7, 6.4)):
        _bike(S, (x, 0, 3.8), PI / 2, ucol[i])
    for x in (-5.0, 5.0):
        street_lamp2(S, x, -2.8, 3.6, 1.0, 0)
    for x in (-4.6, 4.6, -11, 11): lowtree(S, x, -4.0 if abs(x) < 6 else 0.0, 1.0, seed=int(x * 3), leaf='#2a6a4a')
    for x in (-6.5, 6.5): bush(S, (x, 0, -5.2), .8, seed=int(x), col='#2a7a4a')
    # lobby seen through the entrance: colourful bean bags + screen wall
    nc(S, lambda: [box(S, (x, .35, -6.4), (.35, .3, .35), c, .3, em=.35, R=Ry(x)) for x, c in ((-1.0, '#e85a3a'), (-.2, '#3a7ae8'), (.8, '#f0c23a'))])
    # path bollard lights + flower beds + giant primary-colour blocks (sculpture)
    for z in (-1.5, 1.0, 3.5, 6.0):
        for sx in (-1, 1):
            box(S, (sx * 1.6, .28, z), (.07, .28, .07), '#8a90a4', .4)
            box(S, (sx * 1.6, .6, z), (.08, .04, .08), '#fff0c8', .2, em=1.2)
    for i, (x, z, c) in enumerate(((-6.0, 2.2, '#e85a3a'), (-5.2, 2.6, '#3a7ae8'), (-5.6, 1.6, '#f0c23a'))):
        box(S, (x, .45 + .9 * (i == 2), z), (.45, .45, .45), c, .3, R=Ry(.3 * i))
    for sx in (-1, 1):
        for k in range(7): box(S, (sx * (3.2 + k * .5), .18, -3.9 + (k % 2) * .25), (.18, .18, .18), ('#ff7aa8', '#ffd23f', '#ffffff')[k % 3], .2, R=Ry(k))
    # roof edge lights
    for i in range(-10, 11): box(S, (i, 9.45, -5.85), (.08, .05, .05), '#ffffff', em=.9 if (i + int(t * 4)) % 5 else .2)

def _bike(S, p, yaw, col):
    R = Ry(yaw); O = V(*p)
    for sx in (-1, 1):
        S.rs.cap(O + R @ V(sx * .45, .35, -.02), O + R @ V(sx * .45, .35, .02), .33, M('#1a1a20', .4))
        S.rs.cap(O + R @ V(sx * .45, .35, -.03), O + R @ V(sx * .45, .35, .03), .2, M('#3a3a48', .4))
    S.rs.cap(O + R @ V(-.45, .35, 0), O + R @ V(.1, .75, 0), .035, M(col, .5))
    S.rs.cap(O + R @ V(.1, .75, 0), O + R @ V(.45, .35, 0), .035, M(col, .5))
    S.rs.cap(O + R @ V(-.2, .75, 0), O + R @ V(.4, .8, 0), .035, M(col, .5))
    box(S, O + R @ V(-.2, .85, 0), (.12, .03, .06), '#1a1a20', .3, R=R)
    S.rs.cap(O + R @ V(.4, 1.0, -.25), O + R @ V(.4, 1.0, .25), .025, M('#1a1a20', .4))
def campus_ground():
    """lawn (stripes), central concrete path x[-1.2,1.2] to the entrance, plaza in front of the building"""
    g1 = r3.hexc('#2e6a3a'); g2 = r3.hexc('#2a6034'); pa = r3.hexc('#8a8ea0'); pb = r3.hexc('#7e8294'); warm = r3.hexc('#ffd090'); cy = r3.hexc('#80b0ff')
    def f(x, z):
        gr = np.where(((np.floor(x / 1.6)) % 2 == 0)[:, None], g1[None], g2[None])
        path = (np.abs(x) < 1.3) | (z < -2.2)
        tile = ((np.floor(x / .8) + np.floor(z / .8)) % 2 == 0)
        pc = np.where(tile[:, None], pa[None], pb[None])
        col = np.where(path[:, None], pc, gr)
        g = np.exp(-((np.abs(x) - 5.0) ** 2 / 4 + (z + 2.8) ** 2 / 4)) * .9 + np.exp(-(x ** 2 / 30 + (z + 5.5) ** 2 / 3)) * .7
        col = col * (1 + g[:, None] * warm[None] * .9)
        return col.astype(np.float32)
    return f

# ====================================================================== cameras (pos, target, fov) — tuples for sc()/cam()
CAMS = {
    'office2': dict(main=((0, 2.6, 7.5), (0, 2.4, -8), 40),          # 3 founders at (-1.5,0,.4) (0,0,.8) (1.5,0,.4)
                    wide=((0, 3.6, 12.5), (0, 3.2, -3), 52),
                    desk=((-1.0, 2.4, 2.6), (-2.2, 1.5, -2.0), 44),   # over-the-shoulder on left desk / mascot
                    side=((4.2, 2.8, 6.0), (-.5, 2.3, -1.0), 42),
                    mascot_fg=((0, 2.9, 8.6), (0, 2.2, 0), 42)),    # use with fg_desk=True
    'pizzeria_ext2': dict(main=((0, 1.6, 15.0), (0, 4.2, -4), 50), up=((1.0, 2.6, 12.5), (0, 5.6, -4), 50),
                          street=((-4.0, 2.0, 9.0), (0, 2.6, -3), 46)),
    'pizzeria_int': dict(main=((-.5, 2.6, 9.0), (-.6, 2.5, -3), 44), counter=((1.5, 2.6, 4.5), (-1.2, 1.8, -2.4), 42)),
    'zoo2': dict(main=((-2.8, 4.3, 10.8), (1.0, 2.0, -2.0), 40), walk=((-6.5, 2.0, 9.0), (-2, 2.0, 3.5), 44),
                 front=((-1.9, 2.8, 10.4), (-.4, 2.6, 3.6), 34), wide=((-4.6, 2.6, 8.6), (.2, 2.4, 1.0), 46)),
    'google_hq': dict(main=((0, 2.4, 12.0), (0, 4.2, -6), 50), low=((2.5, 1.2, 9.0), (0, 5.0, -6), 54)),
}
CAMS['celebration'] = CAMS['office2']
