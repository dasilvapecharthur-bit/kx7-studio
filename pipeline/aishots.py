"""AI-image cartoon shots: drop-in replacement for cshots.py (exposes frame(t), DUR).

Each shot = one AI cartoon still (portrait, >= 1024x1536) animated with smooth
camera moves, so the video looks like a real animated cartoon instead of primitives.

shots.json (in the episode folder):
  {"dur": 118.4,                       # optional, else timing.json["dur"]
   "shots": [
     {"id": "s01", "t": 0.0, "img": "img/s01.png", "move": "push"},
     {"id": "s02", "t": 3.1, "img": "img/s02.png", "move": "panL", "shake": 0.3},
     ...]}
move: push | pull | panL | panR | up | down | still | drift
shake: 0..1 (horror / impact beats), cut: "dissolve" (default) | "hard" | "flash"

Usage: cp aishots.py <ep>/cshots.py  (grender.py imports frame, DUR from cshots).
"""
import json, math, os
import numpy as np, cv2

EP = os.path.dirname(os.path.abspath(__file__))
W, H = 720, 1280
_cfg = json.load(open(os.path.join(EP, 'shots.json')))
SHOTS = sorted(_cfg['shots'], key=lambda s: s['t'])
DUR = float(_cfg.get('dur') or json.load(open(os.path.join(EP, 'timing.json')))['dur'])
DISS = .22   # cross-dissolve length (s)

_cache = {}
def _img(p):
    if p not in _cache:
        im = cv2.imread(os.path.join(EP, p), cv2.IMREAD_COLOR)
        if im is None: raise FileNotFoundError(p)
        im = cv2.cvtColor(im, cv2.COLOR_BGR2RGB)
        # cover 9:16 at 1.15x output size so moves never show borders
        sc = max(W * 1.15 / im.shape[1], H * 1.15 / im.shape[0])
        im = cv2.resize(im, (round(im.shape[1] * sc), round(im.shape[0] * sc)), interpolation=cv2.INTER_LANCZOS4)
        _cache[p] = im.astype(np.float32)
        if len(_cache) > 6: _cache.pop(next(iter(_cache)))
    return _cache[p]

def ease(x):  # smooth in-out (no robotic linear zooms)
    x = min(max(x, 0.), 1.); return x * x * x * (x * (6 * x - 15) + 10)

MOVES = {  # (zoom0, zoom1, dx0, dx1, dy0, dy1) ; dx/dy in fraction of free margin
    'push': (1.00, 1.12, 0, 0, 0, -.1), 'pull': (1.12, 1.00, 0, 0, -.1, 0),
    'panL': (1.02, 1.05, .8, -.8, 0, 0), 'panR': (1.02, 1.05, -.8, .8, 0, 0),
    'up': (1.06, 1.08, 0, 0, .6, -.6), 'down': (1.06, 1.08, 0, 0, -.6, .6),
    'still': (1.03, 1.04, 0, 0, 0, 0), 'drift': (1.04, 1.09, -.25, .25, .1, -.1),
}

def render_shot(s, lt, T):
    src = _img(s['img']); sh, sw = src.shape[:2]
    z0, z1, x0, x1, y0, y1 = MOVES.get(s.get('move', 'drift'), MOVES['drift'])
    k = ease(lt / max(T, 1e-3))
    z = z0 + (z1 - z0) * k
    # crop window size in source pixels
    cw, ch = W / z, H / z   # window keeps 9:16 (source covers 1.15x output)
    mx, my = (sw - cw) / 2, (sh - ch) / 2
    cx = sw / 2 + (x0 + (x1 - x0) * k) * mx
    cy = sh / 2 + (y0 + (y1 - y0) * k) * my
    # gentle handheld float so stills never look frozen
    cx += math.sin(lt * 1.3 + hash(s['id']) % 7) * mx * .04
    cy += math.sin(lt * 1.7) * my * .03
    sk = float(s.get('shake', 0))
    if sk:
        cx += (math.sin(lt * 53) + math.sin(lt * 31)) * 6 * sk
        cy += (math.sin(lt * 47) + math.cos(lt * 29)) * 6 * sk
    sx = W / cw
    M = np.float32([[sx, 0, W / 2 - cx * sx], [0, sx, H / 2 - cy * sx]])
    return cv2.warpAffine(src, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)

def at(t):
    i = 0
    for j, s in enumerate(SHOTS):
        if s['t'] <= t + 1e-6: i = j
    en = SHOTS[i + 1]['t'] if i + 1 < len(SHOTS) else DUR
    return i, t - SHOTS[i]['t'], en - SHOTS[i]['t']

def frame(t):
    if t > DUR - .4 and t > 5: t = 0.02   # loop: end on the opening frame
    i, lt, T = at(t)
    s = SHOTS[i]
    img = render_shot(s, lt, T)
    cut = s.get('cut', 'dissolve')
    if i and lt < DISS:
        if cut == 'dissolve':
            p = SHOTS[i - 1]; pT = s['t'] - p['t']
            a = ease(lt / DISS)
            img = img * a + render_shot(p, pT + lt, pT + DISS) * (1 - a)
        elif cut == 'flash':
            img = img + (255 - img) * (1 - lt / DISS)
    return np.clip(img, 0, 255).astype(np.uint8)
