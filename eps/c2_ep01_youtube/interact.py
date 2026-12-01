"""interact.py — v4 (Arthur 30/11): characters that TOUCH things and EACH OTHER.
  reach(nm, pos, yaw, P, side, target)     -> pose P with that arm solved (IK) so the hand lands on a world point
                                              (stir IN the pot, grab the handle, put a hand on a shoulder...).  Cached.
  hand_at(nm, P, side, pos, yaw)           -> world position of the hand for a pose (no drawing)
  Two-person moves (each returns [(nm, pos, yaw, P), ...] for guy()/person(); t = local time):
  handshake(a, b, c, t, d=None)            facing each other, right hands meet and pump
  hug(a, b, c, t)                          close embrace, heads aside, slow sway
  high_five(a, b, c, t, t0)                both right hands slap above their heads at t0
  piggyback(carrier, rider, c, t, yaw)     rider on the carrier's back, laughing (carrier bent, holding legs)
  shoulders(names, c, t, yaw)              row of 2-4 people, arms over each other's shoulders, swaying
  group_jump(names, c, t, t0, yaw)         everyone jumps for joy together (stagger .06 s), fists up
  kneel_sad(t, sob=True)                   pose: on both knees, hands on face, sobbing (single person)
  kneel_beg(t)                             pose: on knees, arms open to the sky
  money_burst(S, c, t, t0, n=60)           3D bills exploding out from behind (gravity + spin), + money_rain for a loop
  Props in hand (world-aligned): prop_in_hand(S, h, side, kind) kind = ladle|spoon|phone|cup|paper|money|box|pan|book|bag|laptop|sign
"""
import math, random, functools
import numpy as np
from c2lib import *
import c2lib as CL
import person as PM
import sets_v3 as V3
from sets_c2 import box as _box

_S0 = [None]
def _probe():
    if _S0[0] is None:
        _S0[0] = V3.scene_v3(((0, 3, 8), (0, 2, 0), 40), V3.WARM_INT)
    S = _S0[0]; S.rs.prims = []; return S
def _key(P):
    def r(v):
        if isinstance(v, tuple): return tuple(round(float(x), 3) for x in v)
        if isinstance(v, float): return round(v, 3)
        return v
    return tuple(sorted((k, r(v)) for k, v in P.items()))
@functools.lru_cache(maxsize=20000)
def _hands_local(nm, Pk):
    S = _probe(); P = dict(Pk)
    r = PM.person(S, nm, (0, 0, 0), 0.0, P, t=0.0)
    return np.array(r['hand_l'], np.float32), np.array(r['hand_r'], np.float32), np.array(r['head'], np.float32), np.array(r['chest'], np.float32)
def local_pts(nm, P):
    return _hands_local(nm, _key(P))
def _w(pos, yaw, p):
    return np.asarray(pos, np.float32) + Ry(yaw) @ p
def hand_at(nm, P, side='r', pos=(0, 0, 0), yaw=0.0):
    hl, hr, _, _ = local_pts(nm, P)
    return _w(pos, yaw, hr if side == 'r' else hl)

def reach(nm, pos, yaw, P, side, target, iters=6, elbow_pref=.6):
    """IK: change armR/armL (pitch, roll, elbow) of pose P so the hand reaches world point target."""
    key = 'armR' if side == 'r' else 'armL'
    tl = Ry(-yaw) @ (np.asarray(target, np.float32) - np.asarray(pos, np.float32))
    tl = tuple(round(float(x), 2) for x in tl)
    return dict(P, **{key: _reach_local(nm, _key({k: v for k, v in P.items() if k != key}), side, tl, elbow_pref)})
@functools.lru_cache(maxsize=20000)
def _reach_local(nm, Pk, side, tl, elbow_pref):
    base = dict(Pk); key = 'armR' if side == 'r' else 'armL'
    tl = np.array(tl, np.float32)
    x = np.array([1.2, .2, elbow_pref], np.float64)
    def f(v):
        P = dict(base); P[key] = (float(v[0]), float(v[1]), float(v[2]))
        hl, hr, _, _ = local_pts(nm, P)
        return (hr if side == 'r' else hl) - tl
    lam = 1e-2
    for it in range(14):
        e = f(x)
        if np.linalg.norm(e) < .015: break
        J = np.zeros((3, 3))
        for j in range(3):
            d = np.zeros(3); d[j] = .02
            J[:, j] = (f(x + d) - e) / .02
        dx = -np.linalg.solve(J.T @ J + lam * np.eye(3), J.T @ e)
        x = x + np.clip(dx, -.4, .4)
        x[2] = min(max(x[2], .0), 2.5); x[1] = min(max(x[1], -1.2), 1.6); x[0] = min(max(x[0], -1.0), 3.1)
    return (float(x[0]), float(x[1]), float(x[2]))

def _face(a, b): return math.atan2(b[0] - a[0], b[2] - a[2])

# ------------------------------------------------------------------ two-person moves
def handshake(a, b, c, t, d=1.25, yaw=0.0):
    """a on the left, b on the right (camera on +z when yaw=0); returns placements"""
    R = Ry(yaw); C = np.asarray(c, np.float32)
    pa = C + R @ V(-d / 2, 0, 0); pb = C + R @ V(d / 2, 0, 0)
    ya = yaw + PI / 2 - .35; yb = yaw - PI / 2 + .35          # 3/4 toward camera
    pump = .06 * math.sin(t * 10) * math.exp(-max(0, t - 1.2) * 1.5)
    meet = C + R @ V(0, 1.75 + pump, .25)
    Pa = pz(handR='grab', armL=(.15, .2, .4), head=(-.05, 0, 0), twist=.1, lean=(.05, 0.))
    Pb = pz(handR='grab', armL=(.15, .2, .4), head=(-.05, 0, 0), twist=.1, lean=(.05, 0.))
    Pa = reach(a, tuple(pa), ya, Pa, 'r', meet); Pb = reach(b, tuple(pb), yb, Pb, 'r', meet + V(0, .03, 0))
    Pa['_ia'] = 1.0; Pb['_ia'] = 1.0
    return [(a, tuple(pa), ya, Pa), (b, tuple(pb), yb, Pb)]
def hug(a, b, c, t, yaw=0.0, d=.8):
    R = Ry(yaw); C = np.asarray(c, np.float32)
    sway = .06 * math.sin(t * 2.2)
    pa = C + R @ V(-d / 2, 0, 0); pb = C + R @ V(d / 2, 0, 0)
    ya = yaw + PI / 2 - .25; yb = yaw - PI / 2 + .25
    Pa = pz(armL=(1.35, .55, 1.5), armR=(1.6, .35, 1.7), handL='open', handR='open', head=(.05, -.55, .15), torso=(.05, sway), lean=(.08, 0.), shrug=.3)
    Pb = pz(armL=(1.6, .35, 1.7), armR=(1.35, .55, 1.5), handL='open', handR='open', head=(.05, .55, -.15), torso=(.05, -sway), lean=(.08, 0.), shrug=.3)
    Pa['_ia'] = 1.0; Pb['_ia'] = 1.0
    return [(a, tuple(pa), ya, Pa), (b, tuple(pb), yb, Pb)]
def high_five(a, b, c, t, t0=.4, yaw=0.0, d=1.2):
    R = Ry(yaw); C = np.asarray(c, np.float32)
    pa = C + R @ V(-d / 2, 0, 0); pb = C + R @ V(d / 2, 0, 0)
    ya = yaw + PI / 2 - .5; yb = yaw - PI / 2 + .5
    k = ease(cl((t - (t0 - .3)) / .3))
    top = C + R @ V(0, 3.35 - .1 * k, .3)
    Pa = pz(armL=(.2, .3, .4), handR='open', head=(-.25, 0, 0), squash=-.04 * k, lean=(.05 * k, 0.))
    Pb = dict(Pa)
    Pa = pmix(Pa, reach(a, tuple(pa), ya, Pa, 'r', top), k) if k > 0 else Pa
    Pb = pmix(Pb, reach(b, tuple(pb), yb, Pb, 'r', top), k) if k > 0 else Pb
    Pa['_ia'] = 1.0; Pb['_ia'] = 1.0
    return [(a, tuple(pa), ya, Pa), (b, tuple(pb), yb, Pb)]
def high_five_flash(img, t, t0):
    """white burst at contact (2D, call after render)"""
    return img if not (0 <= t - t0 < .15) else np.clip(img.astype(np.float32) + 90 * (1 - (t - t0) / .15), 0, 255).astype(np.uint8)
def piggyback(carrier, rider, c, t, yaw=0.0):
    C = np.asarray(c, np.float32); R = Ry(yaw)
    bob = .05 * abs(math.sin(t * 6))
    Pc = pz(torso=(.42, .05 * math.sin(t * 3)), armL=(-.35, .5, 1.6), armR=(-.35, .5, 1.6), handL='grab', handR='grab', head=(-.35, 0, 0),
            legL=(-.25, .45), legR=(-.25, .45), bob=-.12 + bob, squash=.04)
    pr = C + R @ V(.38, 0, -.5)
    Pr = pz(legL=(-1.25, 1.35), legR=(-1.25, 1.35), armL=(1.25, -.2, 1.3), armR=(2.7 + .2 * math.sin(t * 9), .4, .4), handR='fist', handL='grab',
            torso=(.2, .06 * math.sin(t * 5)), head=(-.25, 0, .1), bob=.6 + bob, lean=(.1, 0.))
    Pc['_ia'] = 1.0; Pr['_ia'] = 1.0
    return [(carrier, tuple(C), yaw, Pc), (rider, tuple(pr), yaw, Pr)]
def shoulders(names, c, t, yaw=0.0, gap=1.0):
    """arms over each other's shoulders (IK onto the neighbour's far shoulder), swaying in rhythm"""
    n = len(names); C = np.asarray(c, np.float32); R = Ry(yaw); res = []
    sw = .07 * math.sin(t * 3.2)
    ps = [C + R @ V((i - (n - 1) / 2) * gap, 0, 0) for i in range(n)]
    for i, nm in enumerate(names):
        P = pz(torso=(0, sw), lean=(0., sw * .6), head=(-.1, 0, -sw), handL='open', handR='open', armL=(2.6, .45, .4), armR=(2.6, .45, .4))
        if i < n - 1: P = reach(nm, tuple(ps[i]), yaw, P, 'r', ps[i + 1] + R @ V(.35, 2.38, -.12))
        if i > 0: P = reach(nm, tuple(ps[i]), yaw, P, 'l', ps[i - 1] + R @ V(-.35, 2.38, -.12))
        P['_ia'] = 1.0; res.append((nm, tuple(ps[i]), yaw, P))
    return res
def group_jump(names, c, t, t0, yaw=0.0, gap=1.15, h=1.0):
    n = len(names); C = np.asarray(c, np.float32); R = Ry(yaw); res = []
    for i, nm in enumerate(names):
        p = C + R @ V((i - (n - 1) / 2) * gap, 0, .2 * (i % 2))
        P = padd(pmix(REST, CHEER, ease(cl((t - t0 + .2) / .25))), jump(t, t0 + .06 * i, .75, h))
        P['_ia'] = 1.0; res.append((nm, tuple(p), yaw + (-.15 + .3 * i / max(1, n - 1)), P))
    return res

# ------------------------------------------------------------------ single-person emotional poses
def kneel_sad(t, sob=True):
    s = .04 * math.sin(t * 9) if sob else 0.0
    return pz(legL=(0.05, 1.6), legR=(0.05, 1.6), footL=(1.2, 0.), footR=(1.2, 0.), bob=-.62, torso=(.35 + s, 0), head=(.45 + s, 0, .05),
              armL=(1.85, -.25, 2.35), armR=(1.85, -.25, 2.35), handL='open', handR='open', wristL=(.6, 0.), wristR=(.6, 0.), shrug=.5 + 3 * s, squash=.02)
def kneel_beg(t):
    s = .05 * math.sin(t * 4)
    return pz(legL=(0.05, 1.6), legR=(0.05, 1.6), footL=(1.2, 0.), footR=(1.2, 0.), bob=-.62, torso=(-.15, 0), head=(-.5, 0, .05 + s),
              armL=(2.4, .7, .3), armR=(2.4, .7, .3), handL='open', handR='open', shrug=.8)
def fall_back(t, t0):
    """dramatic fall on the bottom (shock) — padd-able over SHOCK"""
    k = ease(cl((t - t0) / .35))
    return dict(bob=-.75 * k, legL=(-1.3 * k, .2 * k), legR=(-1.4 * k, .1 * k), torso=(-.25 * k, 0), lean=(-.25 * k, 0.))

# ------------------------------------------------------------------ money / confetti FX (3D, lit)
def money_burst(S, c, t, t0, n=60, power=1.0, seed=3, col='#5cb85c'):
    u = t - t0
    if u < 0: return
    rng = random.Random(seed); C = np.asarray(c, np.float32)
    for i in range(n):
        a = rng.uniform(0, 2 * PI); el = rng.uniform(.5, 1.3); sp = rng.uniform(4, 8) * power
        d0 = rng.uniform(0, .25)
        uu = u - d0
        if uu < 0: continue
        vx = math.cos(a) * math.cos(el) * sp * 1.3; vz = math.sin(a) * math.cos(el) * sp * .6 - 1.0; vy = math.sin(el) * sp
        drag = math.exp(-uu * 1.4)
        x = vx * (1 - drag) / 1.4; z = vz * (1 - drag) / 1.4; y = vy * (1 - drag) / 1.4 - 2.2 * uu * uu * .5 - .6 * uu
        y = max(y + 1.8, .02)
        R = Ry(uu * rng.uniform(4, 9) + i) @ Rx(uu * rng.uniform(3, 8)) @ Rz(i)
        p = C + V(x, y - 1.8, z) + V(0, 1.8, 0)
        S.rs.pbox(V(*p), V(.2, .095, .006), M(col, .2, .05), R)
        S.rs.pbox(V(*p) + R @ V(0, 0, .007), V(.06, .06, .002), M('#2e7a3e', .2), R)
def money_rain(S, c, t, n=40, w=6.0, seed=5, col='#5cb85c'):
    rng = random.Random(seed); C = np.asarray(c, np.float32)
    for i in range(n):
        x = rng.uniform(-w / 2, w / 2); z = rng.uniform(-2.5, 1.0); ph = rng.uniform(0, 1); sp = rng.uniform(.25, .4)
        y = 7.5 - ((t * sp + ph) % 1) * 7.5
        R = Ry(t * 2 + i) @ Rx(math.sin(t * 3 + i) * .9)
        p = C + V(x + .3 * math.sin(t * 2 + i), y, z)
        S.rs.pbox(V(*p), V(.2, .095, .006), M(col, .2, .05), R)
        S.rs.pbox(V(*p) + R @ V(0, 0, .007), V(.06, .06, .002), M('#2e7a3e', .2), R)
def confetti(S, c, t, t0, n=70, seed=7):
    u = t - t0
    if u < 0: return
    rng = random.Random(seed); C = np.asarray(c, np.float32)
    cols = ('#ff3a5a', '#ffd23f', '#3ad0ff', '#7aff6a', '#ff8ad8', '#ffffff')
    for i in range(n):
        a = rng.uniform(0, 2 * PI); sp = rng.uniform(3, 6)
        x = math.cos(a) * sp * .5 * (1 - math.exp(-u * 2)); z = math.sin(a) * sp * .3 * (1 - math.exp(-u * 2))
        y = 4.2 + rng.uniform(1.5, 3) * (1 - math.exp(-u * 3)) - .9 * u * u
        if y < .02: continue
        R = Rx(u * 9 + i) @ Rz(u * 7 + i * 2)
        S.rs.pbox(V(*(C + V(x, y, z))), V(.06, .04, .004), M(cols[i % 6], .3, .25), R)

# ------------------------------------------------------------------ props in hand (attached to the hand frame)
def prop_in_hand(S, h, side='r', kind='cup', col=None, s=1.0):
    P = np.asarray(h['hand_' + side], np.float32); R = h['R_' + side]
    def at(x, y, z): return V(*(P + R @ V(x, y, z)))
    if kind in ('ladle', 'spoon'):
        S.rs.cap(at(0, .12, .02), at(0, -.75 * s, .05), .025, M(col or '#c8ccd4', .8))
        S.rs.ell(at(0, -.8 * s, .1), V(.12, .05, .12) * (1.0 if kind == 'ladle' else .6), M(col or '#c8ccd4', .8), R)
    elif kind == 'phone':
        S.rs.pbox(at(0, -.02, .05), V(.07, .13, .012), M('#16161c', .7), R)
        S.rs.pbox(at(0, -.02, .063), V(.06, .115, .002), M('#6ab0ff', .3, .9), R)
    elif kind == 'cup':
        S.rs.cvx(at(0, -.12, .07), V3._cyl(.08, .2, 10, .07), M(col or '#f2f2f2', .4), R)
    elif kind == 'paper':
        S.rs.pbox(at(0, .1, .06), V(.22, .3, .004), M(col or '#f6f4ee', .2), R)
    elif kind == 'money':
        for k in range(4): S.rs.pbox(at(.03 * k, .02 * k, .06), V(.2, .095, .006), M('#5cb85c', .2), R @ Rz(.25 * k - .3))
    elif kind == 'box':
        S.rs.pbox(at(0, -.05, .25), V(.3, .22, .22), M(col or '#c89a5a', .15), R)
    elif kind == 'pan':
        S.rs.cap(at(0, 0, .02), at(0, -.45, .05), .03, M('#2a2a30', .5))
        S.rs.cvx(at(0, -.75, .06), V3._cyl(.3, .06, 12), M('#2a2a30', .6), R @ Rx(PI / 2))
    elif kind == 'book':
        S.rs.pbox(at(0, .05, .12), V(.3, .4, .07), M(col or '#7a2a2a', .3), R)
    elif kind == 'bag':
        S.rs.pbox(at(0, -.3, .06), V(.22, .28, .08), M(col or '#f0c030', .45), R)
    elif kind == 'laptop':
        S.rs.pbox(at(0, -.02, .25), V(.36, .015, .25), M('#c8ccd4', .7), R)
        S.rs.pbox(at(0, .2, .02), V(.36, .23, .012), M('#c8ccd4', .7), R @ Rx(.25))
        S.rs.pbox(at(0, .2, .035), V(.32, .2, .002), M('#5aa0ff', .3, .9), R @ Rx(.25))
    elif kind == 'sign':
        S.rs.cap(at(0, .1, .03), at(0, -.9, .03), .03, M('#6a4428', .3))
        S.rs.pbox(at(0, .45, .03), V(.4, .3, .02), M(col or '#f4f0e4', .2), R)

# ------------------------------------------------------------------ fluidity helpers (v4.1, 01/12)
def walk(t, t0, t1, a, b, yaw_end=None, stride=.9):
    """walk from a to b between t0..t1 WITHOUT foot sliding: the leg cycle follows the distance travelled,
    starts/stops with the speed (ease), the body turns smoothly toward the path and then to yaw_end.
    -> (pos, yaw, pose)  use: p, y, P = I.walk(lt, .2, 1.4, (-2,0,1), (0,0,.5), 0.0); guy(S, nm, p, y, P=P)"""
    a = np.asarray(a, np.float32); b = np.asarray(b, np.float32)
    k = cl((t - t0) / max(t1 - t0, .01)); e = ease(k)
    pos = a + (b - a) * e
    dist = float(np.linalg.norm(b - a)) * e
    speed = 6 * k * (1 - k)                                     # derivative of smoothstep, 0..1.5
    ph = math.pi * dist / stride / 7.5                          # walkp phase driven by distance
    path_yaw = math.atan2(float(b[0] - a[0]), float(b[2] - a[2]))
    ye = path_yaw if yaw_end is None else yaw_end
    turn = ease(cl((k - .8) / .2))
    yaw = path_yaw + (((ye - path_yaw + PI) % (2 * PI)) - PI) * turn
    w = cl(speed / 1.2)
    P = pmix(REST, walkp(ph, 1.0, .5), w) if w > 0 else dict(REST)
    return tuple(pos), yaw, P
def expr_blend(t, keys, dur=.22):
    """smooth face transitions: keys [(t, 'happy'), (t1, 'shock'), ...] -> expr dict for person(expr=...)"""
    E = PM.EXPR
    cur = E.get(keys[0][1], {})
    for i in range(1, len(keys)):
        tk, ek = keys[i]
        if t < tk: break
        k = ease(cl((t - tk) / dur)); nxt = E.get(ek, {})
        mix = {}
        for key in set(cur) | set(nxt):
            x, y = cur.get(key), nxt.get(key)
            if isinstance(x, (int, float)) or isinstance(y, (int, float)):
                x = 0.0 if x is None else x; y = 0.0 if y is None else y
                if isinstance(x, tuple) or isinstance(y, tuple):
                    x = x if isinstance(x, tuple) else (x, x); y = y if isinstance(y, tuple) else (y, y)
                    mix[key] = tuple(lerp(p, q, k) for p, q in zip(x, y))
                else: mix[key] = lerp(float(x), float(y), k)
            elif isinstance(x, tuple) or isinstance(y, tuple):
                x = x or (0, 0); y = y or (0, 0); mix[key] = tuple(lerp(p, q, k) for p, q in zip(x, y))
            else:
                mix[key] = y if k > .5 else x
        cur = mix
    return cur
def settle(t, t0, amp=.08, f=3.0):
    """small overshoot/settle after a cut or a landing: padd(P, I.settle(lt, 0)) -> no frozen first frames"""
    u = t - t0
    if u < 0 or u > 1.2: return {}
    s = amp * math.exp(-u * 4) * math.sin(u * f * 2 * PI)
    return dict(bob=s * .3, torso=(s * .5, 0.), head=(s * .8, 0., 0.), hair=(s, 0.))
