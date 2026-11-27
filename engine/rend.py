import numpy as np, math, cv2, json
from world import *
import os as _os
_RS = float(_os.environ.get('RSCALE', '1'))
W_, H_ = int(720 * _RS) // 2 * 2, int(1280 * _RS) // 2 * 2
C = cast()
TIM = json.load(open('/home/claude/timing.json'))
SH = TIM['shots']; DUR = TIM['dur']
order = sorted(SH.items(), key=lambda x: x[1])
SHOTS = {}
def shot(name):
    def d(f): SHOTS[name] = f; return f
    return d

def K(u, *keys, ease_=True):
    n = len(keys) - 1
    if n == 0: pos, tg, fov = keys[0]; return pos, tg, fov
    x = min(max(u, 0), .99999) * n; i = int(x); k = x - i
    if ease_: k = ease(k) if n == 1 else k
    a, b = keys[i], keys[i + 1]
    pos = tuple(lerp(a[0][j], b[0][j], k) for j in range(3))
    tg = tuple(lerp(a[1][j], b[1][j], k) for j in range(3))
    return pos, tg, lerp(a[2], b[2], k)

def sc(cam3, env='day', roll=0.0, shake=0.0, lt=0.0, tod=None, **kw):
    pos, tg, fov = cam3
    pos = np.array(pos, f32); tg = np.array(tg, f32)
    if shake:
        pos = pos + np.array([math.sin(lt * 53) * shake, math.cos(lt * 47) * shake, math.sin(lt * 61) * shake * .5], f32)
        roll += math.sin(lt * 37) * shake * .06
    cam = Cam(pos, tg, fov, roll)
    e = dict(ENV[env]) if isinstance(env, str) else dict(env)
    e.update(kw)
    return Scene(W_, H_, cam, **e)

def out(S, gfn=None, **kw):
    if gfn is not False:
        S.draw_ground(gfn or plaza_fn())
    im = S.finish(**kw)
    if _RS != 1:
        im = cv2.resize(im, (720, 1280), interpolation=cv2.INTER_CUBIC)
        try:
            S.W, S.H = 720, 1280
        except Exception: pass
    return im

def Q(S, key, pos, anim='idle', lt=0, e='neutral', ph=0, sp=1.0, lod=0, ak=None, **kw):
    a = A(anim, lt, ph=ph, sp=sp, **(ak or {}))
    po = mkpose(pos, a, ex(e) if isinstance(e, str) else e, **kw)
    draw_char(S, C[key], po, lod=lod)
    return po

def render(name_or_fn, t):
    pass
