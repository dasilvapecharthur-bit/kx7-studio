"""motionlib — stateless motion + set-life helpers for the 'In my town...' engine (v3 char.py / world.py / ep5 gshots.py).

Everything here is a pure function of time (frames can render in any order / in parallel).
Poses are plain char.py dicts: armL/armR=(fwd, spread, bend), legL/legR, kneeL/kneeR, head=(yaw,pitch,roll),
torso=(yaw,pitch), bob, lean, roll, look=(x,y).  Faces: pass the ex-dict to ch(..., ex=...).

    import sys; sys.path.insert(0, '/home/claude/ep8'); import motionlib as ML
"""
import math, random, sys
sys.path.insert(0, '/home/claude/v3')
import numpy as np

FPS = 30.0
TAU = 2 * math.pi

# ============================================================ 1. easing
def clamp01(x): return 0.0 if x < 0 else (1.0 if x > 1 else x)
def ease_in_cubic(x): x = clamp01(x); return x * x * x
def ease_out_cubic(x): x = clamp01(x); return 1 - (1 - x) ** 3
def ease_in_out_cubic(x):
    x = clamp01(x); return 4 * x ** 3 if x < .5 else 1 - (-2 * x + 2) ** 3 / 2
def ease_in_out_sine(x): x = clamp01(x); return .5 - .5 * math.cos(math.pi * x)
def ease_out_back(x, s=1.70158):
    """overshoots ~10% (s=1.7) then settles at 1. s=2.6 -> ~20%"""
    x = clamp01(x) - 1; return 1 + x * x * ((s + 1) * x + s)
def ease_in_back(x, s=1.70158):
    """dips below 0 first = anticipation built into one curve"""
    x = clamp01(x); return x * x * ((s + 1) * x - s)
def ease_out_elastic(x, bounces=3.0):
    x = clamp01(x)
    if x in (0.0, 1.0): return x
    return 2 ** (-10 * x) * math.sin((x * 10 - .75) * TAU / 3 * bounces / 3) + 1

def spring(dt, f=2.5, zeta=.35):
    """unit step response of a damped spring, `dt` seconds after the step (0 before).
    f = natural frequency in Hz (speed), zeta<1 overshoots (0.25 bouncy, 0.5 lively, 0.8 soft, 1 none)."""
    if dt <= 0: return 0.0
    w = TAU * f
    if zeta >= 1:
        return 1 - math.exp(-w * dt) * (1 + w * dt)
    wd = w * math.sqrt(1 - zeta * zeta)
    return 1 - math.exp(-zeta * w * dt) * (math.cos(wd * dt) + zeta * w / wd * math.sin(wd * dt))

def hit(lt, attack=.06, decay=.30):
    """accent pulse 0->1->0 starting at lt=0 (fast attack, slow ease-out decay)"""
    if lt <= 0: return 0.0
    if lt < attack: return ease_out_cubic(lt / attack)
    return max(0.0, 1 - ease_in_out_sine((lt - attack) / decay))

def arc(a, b, k, lift=.3, side=0.0):
    """point on an arc a->b (not a straight line): lifts by `lift` (world up) at mid-travel. a,b = xyz tuples"""
    a = np.asarray(a, np.float32); b = np.asarray(b, np.float32); s = 4 * k * (1 - k)
    p = a + (b - a) * k; p[1] += lift * s
    if side: d = b - a; n = np.array([-d[2], 0, d[0]], np.float32); n /= (np.linalg.norm(n) + 1e-6); p += n * side * s
    return tuple(float(v) for v in p)

# ============================================================ 2. deterministic noise
def _h(i, seed): return (math.sin(i * 127.1 + seed * 311.7) * 43758.5453) % 1.0
def noise1(t, seed=0):
    """smooth value noise in [-1,1], ~1 feature per unit of t"""
    i = math.floor(t); f = t - i; u = f * f * (3 - 2 * f)
    return (_h(i, seed) * (1 - u) + _h(i + 1, seed) * u) * 2 - 1
def fbm(t, seed=0): return .65 * noise1(t, seed) + .35 * noise1(t * 2.13 + 7.7, seed + 3)

# ============================================================ 3. pose algebra
DEF = dict(armL=(0., .15, 0.), armR=(0., .15, 0.), legL=0., legR=0., kneeL=0., kneeR=0., head=(0., 0., 0.),
           torso=(0., 0.), bob=0., lean=0., roll=0., look=(0., 0.))
_LEN = {'armL': 3, 'armR': 3, 'head': 3, 'torso': 2, 'look': 2}

def _vec(k, v):
    if k in _LEN:
        v = tuple(v) + (0.,) * (_LEN[k] - len(v)); return v[:_LEN[k]]
    return v
def _get(p, k, zero=False):
    if k in p: return _vec(k, p[k])
    d = DEF[k]
    return tuple(0. for _ in d) if (zero and isinstance(d, tuple)) else (0. if zero else d)

def pose_lerp(a, b, k):
    """blend two pose dicts (k may overshoot <0 or >1 -> extrapolates = overshoot poses)"""
    o = {}
    for key in set(a) | set(b):
        if key in DEF:
            x, y = _get(a, key), _get(b, key)
            o[key] = tuple(p + (q - p) * k for p, q in zip(x, y)) if isinstance(x, tuple) else x + (y - x) * k
        else:
            o[key] = b.get(key, a.get(key)) if k >= .5 else a.get(key, b.get(key))
    return o

def pose_add(base, *layers, w=1.0):
    """additive layers (deltas) on top of a base pose; non-DEF keys from layers overwrite"""
    o = dict(base)
    for L in layers:
        if not L: continue
        for key, v in L.items():
            if key in DEF:
                b = _get(o, key); v = _vec(key, v)
                o[key] = tuple(p + q * w for p, q in zip(b, v)) if isinstance(b, tuple) else b + v * w
            else: o[key] = v
    return o

def pose_scale(L, w):
    return {k: (tuple(x * w for x in _vec(k, v)) if k in _LEN else v * w) if k in DEF else v for k, v in L.items()}

def track(t, keys, ease_fn=ease_in_out_cubic):
    """keyed poses: keys = [(time, pose), ...] sorted. Holds first/last. Optional 3rd item = per-segment ease fn."""
    if t <= keys[0][0]: return dict(keys[0][1])
    for i in range(len(keys) - 1):
        t0, p0 = keys[i][0], keys[i][1]; t1, p1 = keys[i + 1][0], keys[i + 1][1]
        if t < t1:
            fn = keys[i + 1][2] if len(keys[i + 1]) > 2 else ease_fn
            return pose_lerp(p0, p1, fn((t - t0) / max(t1 - t0, 1e-6)))
    return dict(keys[-1][1])

# per-channel follow-through rig: (delay s, freq Hz, damping). Body leads, extremities drag behind.
RIG = {'bob': (0., 3.2, .55), 'lean': (0., 2.6, .6), 'roll': (0., 2.6, .6), 'torso': (.02, 2.6, .5),
       'legL': (0., 4.0, .8), 'legR': (0., 4.0, .8), 'kneeL': (0., 4.0, .8), 'kneeR': (0., 4.0, .8),
       'armL': (.05, 2.4, .38), 'armR': (.05, 2.4, .38), 'head': (.07, 2.1, .4), 'look': (-.05, 6.0, .9)}

def perform(t, keys, rig=RIG, energy=1.0):
    """THE fluid-motion workhorse. keys = [(time, pose), ...]; each key is a target the body springs to.
    Every channel follows with its own delay/frequency/damping -> overlap, drag, follow-through and overshoot
    for free. Eyes (look) lead the head by 50 ms. energy>1 = snappier, <1 = lazier."""
    o = {}
    allk = set()
    for _, p in keys: allk |= set(p)
    for key in allk:
        if key not in DEF:
            o[key] = [p for tt, p in keys if tt <= t and key in p][-1][key] if any(tt <= t and key in p for tt, p in keys) else keys[0][1].get(key)
            continue
        dl, f, z = rig.get(key, (0., 3., .6))
        f *= energy
        prev = _get(keys[0][1], key); acc = prev if not isinstance(prev, tuple) else list(prev)
        for tt, p in keys[1:]:
            cur = _get(p, key)
            s = spring(t - tt - dl, f, z)
            if isinstance(cur, tuple):
                for j in range(len(cur)): acc[j] += (cur[j] - prev[j]) * s
            else: acc += (cur - prev) * s
            prev = cur
        o[key] = tuple(acc) if isinstance(acc, list) else acc
    return o

def antic_action(t, t_hit, rest, antic, action, a_dur=.22, a_hold=.04, overshoot=.18, settle=.35):
    """anticipation -> action -> overshoot -> settle, all keyed on t_hit (the moment the action LANDS, e.g. a word).
    rest -> antic during [t_hit-a_dur-a_hold, t_hit-a_hold], snap to action with overshoot, settle over `settle`."""
    t0 = t_hit - a_dur - a_hold
    if t < t0: return dict(rest)
    if t < t_hit - a_hold: return pose_lerp(rest, antic, ease_in_out_cubic((t - t0) / a_dur))
    if t < t_hit - a_hold + .001: return dict(antic)
    snap = max(.08, a_hold * 2.5)                      # the action itself is FAST (2-4 frames)
    lt = t - (t_hit - a_hold)
    if lt < snap: return pose_lerp(antic, action, ease_out_cubic(lt / snap) * (1 + overshoot))
    k = 1 + overshoot * (1 - spring(lt - snap, 1 / max(settle, .05) * .5, .5))
    return pose_lerp(antic, action, k)

def crouch(k, legs=1.0):
    """squash pose for the char.py legs: bends knees by k (0..1) and lowers bob so feet stay planted.
    use as anticipation before jumps / big gestures, and as the landing recoil."""
    a = .55 * k * legs
    drop = .63 * (1 - math.cos(a))
    return dict(legL=a, legR=a, kneeL=2 * a, kneeR=2 * a, bob=-drop, lean=.10 * k)

def jump(t, t0, height=.6, air=.45, rest=None):
    """anticipation crouch -> stretch launch -> airborne arc -> squash landing -> settle (bob + knees + arms)."""
    rest = rest or {}
    lt = t - t0
    if lt < -.18: return dict(rest)
    if lt < 0:                                         # crouch + arms back
        k = ease_in_out_cubic((lt + .18) / .18)
        return pose_add(rest, crouch(.8 * k), dict(armL=(-.6 * k, .1, 0), armR=(-.6 * k, .1, 0), head=(0, .12 * k, 0)))
    if lt < air:                                       # parabola, arms fling up (stretch), legs tuck late
        u = lt / air; y = 4 * height * u * (1 - u)
        fl = ease_out_back(min(1, lt / .12))
        return pose_add(rest, dict(bob=y, armL=(-.3, 2.3 * fl, .2), armR=(-.3, 2.3 * fl, .2), kneeL=.5 * u, kneeR=.5 * u,
                                   legL=.25 * u, legR=.25 * u, head=(0, -.15 * (1 - u), 0)))
    ll = lt - air                                      # land: squash then spring back
    k = max(0., 1 - spring(ll, 2.2, .45)) if ll > .02 else 1.0
    sq = .7 * k if ll > .02 else .7 * ease_out_cubic(ll / .02)
    return pose_add(rest, crouch(sq), dict(armL=(.2 * k, 1.2 * k, .3), armR=(.2 * k, 1.2 * k, .3)))

# ============================================================ 4. idle life layers (additive)
def breathe(t, rate=.27, amp=1.0, ph=0.0):
    """inhale quicker than exhale; chest/shoulders rise, head floats. rate Hz: .22 calm, .3 normal, .5 excited."""
    x = TAU * (t * rate) + ph
    s = math.sin(x + .35 * math.sin(x))            # skewed sine: fast inhale, slow exhale
    return dict(bob=.010 * s * amp, torso=(0, -.025 * s * amp), head=(0, -.018 * s * amp, 0),
                armL=(0, .025 * s * amp, .03 * s * amp), armR=(0, .025 * s * amp, .03 * s * amp))

def weight_shift(t, period=6.5, amp=1.0, ph=0.0):
    """settle on one leg, HOLD, shift to the other (not a sine wobble). head counter-rolls to keep eyes level."""
    x = ((t / period + ph) % 1.0) * 2                 # 0..2
    tri = x if x < 1 else 2 - x
    k = (ease_in_out_cubic(clamp01((tri - .3) / .4)) * 2 - 1) * amp    # plateaus at -1 / +1
    return dict(roll=.03 * k, head=(0, 0, -.035 * k), torso=(.04 * k, 0), kneeL=.14 * max(0, k), kneeR=.14 * max(0, -k),
                bob=-.008 * abs(k), armL=(0, .03 * max(0, -k), 0), armR=(0, .03 * max(0, k), 0))

def head_drift(t, seed=0, amp=1.0):
    return dict(head=(.07 * fbm(t * .35, seed) * amp, .03 * fbm(t * .3, seed + 9) * amp, .03 * fbm(t * .27, seed + 5) * amp))

def alive(t, seed=0, energy=1.0, base=None):
    """drop-in replacement for C.idle(t): breathing + weight shift + head drift + eye darts. Pass base pose to layer onto."""
    r = random.Random(seed)
    p = pose_add(base or {}, breathe(t, .24 + .1 * energy, 1.0, r.random() * 6),
                 weight_shift(t, 5.5 + r.random() * 3, .9, r.random()),
                 head_drift(t, seed, .8 + .4 * energy))
    p['look'] = eye_darts(t, seed)
    return p

# ============================================================ 5. locomotion / dance (char.py convention)
def walk2(t, speed=1.0, amp=.5, mood=0.0, ph=0.0):
    """walk with real key poses: contact (max stride, bob mid), DOWN just after contact (lowest, knee absorbs),
    PASSING (leg under body), UP (highest, push-off). Arms lag the legs (overlap), head counter-bobs late.
    mood: +1 bouncy/happy, -1 sad/heavy."""
    cps = 1.6 * speed                                 # strides per second (one stride = 2 steps)
    ph_ = TAU * (t * cps) + ph
    s = math.sin(ph_)
    # vertical: two bounces per stride; lowest ~60deg after contact (down pose)
    v = -math.cos(2 * ph_ - 1.0)
    bob = (.035 + .025 * mood) * v - .01
    knee_load = .18 * max(0, -math.cos(2 * ph_ - .7))
    lag = .35                                         # arms ~4 frames behind
    sa = math.sin(ph_ - lag)
    return dict(legL=amp * s, legR=-amp * s,
                kneeL=max(0, -math.sin(ph_ + .5)) * .75 + knee_load * (s > 0), kneeR=max(0, math.sin(ph_ + .5)) * .75 + knee_load * (s < 0),
                armL=(-amp * .9 * sa * (1 + .3 * mood), .16, .25 + .15 * max(0, -sa)), armR=(amp * .9 * sa * (1 + .3 * mood), .16, .25 + .15 * max(0, sa)),
                bob=bob, torso=(.10 * s, .05 + .1 * max(0, -mood)), roll=.025 * math.sin(ph_ - .3),
                head=(-.05 * s, -.03 * v + .12 * max(0, -mood), -.03 * math.sin(ph_ - .9)), lean=.05 - .04 * mood)

def run2(t, speed=1.0, ph=0.0):
    """run: flight phase (both feet up) right after push-off, strong lean, arms pump with bent elbows, head steady."""
    ph_ = TAU * (t * 2.6 * speed) + ph
    s = math.sin(ph_); sa = math.sin(ph_ - .3)
    v = abs(math.sin(ph_ + .6))
    return dict(legL=.85 * s, legR=-.85 * s, kneeL=max(0, -math.sin(ph_ + .4)) * 1.3 + .25, kneeR=max(0, math.sin(ph_ + .4)) * 1.3 + .25,
                armL=(-1.0 * sa, .18, 1.25), armR=(1.0 * sa, .18, 1.25), bob=.13 * v - .03, lean=.2, torso=(.14 * s, .12),
                head=(-.08 * s, -.12, .02 * math.sin(ph_ - .8)))

def beat(t, bpm=110., off=0.0):
    """(beat index, phase 0..1 inside the beat)"""
    b = (t - off) * bpm / 60.; return int(math.floor(b)), b - math.floor(b)

def dance2(t, bpm=110., ph=0.0, style=0, off=0.0):
    """on-the-beat bounce: body HITS DOWN on the beat (fast), floats up between (slow), head lags half a beat,
    arms alternate every 2 beats with ease_out_back pops. style 0 bounce-clap, 1 side-step sway, 2 arm-wave."""
    n, f = beat(t, bpm, off)
    down = max(0., 1 - ease_out_cubic(f / .5))         # sharp hit on the beat, slow release
    up = 1 - down
    side = 1 if (n // 2) % 2 == 0 else -1
    pop = ease_out_back(min(1, f / .25), 2.2)
    hl = math.sin(TAU * ((t - off) * bpm / 120. - .25) + ph)   # head lag: half-tempo, late
    c = crouch(.45 * down)
    if style == 0:
        a = dict(armL=(-.6 + .7 * pop * (side > 0), .9 + .6 * pop * (side > 0), 1.0), armR=(-.6 + .7 * pop * (side < 0), .9 + .6 * pop * (side < 0), 1.0))
    elif style == 1:
        a = dict(armL=(.3, .5 + .2 * up, 1.2), armR=(.3, .5 + .2 * up, 1.2), roll=.07 * side * pop, torso=(.25 * side * pop, 0))
    else:
        w = math.sin(TAU * (t - off) * bpm / 120. + ph)
        a = dict(armL=(-.2, 2.3 + .4 * w, .4), armR=(-.2, 2.3 - .4 * w, .4), roll=.05 * w)
    return pose_add(c, a, dict(head=(.15 * hl, .06 * down, .1 * hl), bob=.05 * up))

def head_turn(t, t0, yaw0, yaw1, dur=.3, pitch_dip=.08):
    """head turn done right: eyes lead (look snaps first), head follows on a downward ARC (dips mid-turn),
    small overshoot. returns layer {'head','look'} + 'blink' True on the turn (pair with auto_blink(force=...))."""
    k = spring(t - t0 - .05, 1.0 / dur * .55, .55)
    y = yaw0 + (yaw1 - yaw0) * k
    mid = clamp01((t - t0) / (dur * 1.4)); dip = pitch_dip * math.sin(math.pi * mid) * (abs(yaw1 - yaw0) > .15)
    lead = clamp01((t - t0) / .06) - k
    sg = 1.0 if yaw1 >= yaw0 else -1.0
    return dict(head=(y, dip, 0), look=(float(max(-1.2, min(1.2, 3 * lead * sg))), 0.))   # +yaw turns face to +x; +look moves pupils to +x

# ============================================================ 6. face: blinks, darts, brows, lip sync
_BLINKS = {}
def _blink_times(seed, rate=1.0, dur=900.):
    key = (seed, rate)
    if key not in _BLINKS:
        r = random.Random(1000 + seed); ts = []; t = r.uniform(.3, 2.0)
        while t < dur:
            ts.append(t)
            if r.random() < .15: ts.append(t + .32)             # double blink
            t += r.uniform(2.0, 5.0) / rate                     # ~every 3.5 s (calm); rate 1.5 when talking/nervous
        _BLINKS[key] = ts
    return _BLINKS[key]

def blink_amount(t, seed=0, rate=1.0, force=()):
    """0 open .. 1 closed. close 2 frames (ease-in), hold 1, open 4 frames (ease-out) -> 7 frames at 30fps."""
    best = 0.0
    for b in list(force) + _blink_times(seed, rate):
        lt = t - b
        if lt < -0.01:
            if b > t + 1: break
            continue
        if lt < .067: v = ease_in_cubic(lt / .067) if lt >= 0 else 0
        elif lt < .1: v = 1.0
        elif lt < .23: v = 1 - ease_out_cubic((lt - .1) / .13)
        else: continue
        best = max(best, v)
    return best

def _expr_open(expr):
    try:
        import char as _C
        return _C.EXP.get(expr, _C.EXP['neutral']).get('open', 1.0)
    except Exception:
        return 1.0

def auto_blink(t, expr='neutral', ex=None, seed=0, rate=1.0, force=()):
    """returns an ex-dict (merge with your own) whose 'open' = expression openness * (1-blink).
    char.py draws a closed-eye arc once open <= .08, and the half-closed lid in between, so the blink reads.
    brows dip slightly during the blink (real blinks pull the brow). Keeps expression's own open for squints."""
    e = dict(ex or {})
    base = e.get('open', _expr_open(expr))
    b = blink_amount(t, seed, rate, force)
    if b > 0:
        e['open'] = base * (1 - b)
        if True:
            try:
                import char as _C; br = e.get('brow', _C.EXP.get(expr, {}).get('brow', 0))
            except Exception: br = e.get('brow', 0)
            e['brow'] = br - .12 * b
    return e

def eye_darts(t, seed=0, amp=.55, hold=(.35, 1.4), focus=(0., 0.)):
    """saccades: eyes hop to a new point every 0.35-1.4 s in ~2 frames, then hold perfectly still.
    returns look=(x,y) for the pose ('look' key). Keep amp<=.8 or the pupils leave the eye white."""
    r = random.Random(500 + seed); tt = 0.0; prev = focus; cur = focus
    while True:
        dt = r.uniform(*hold); nxt_ = (focus[0] + r.uniform(-amp, amp), focus[1] + r.uniform(-amp * .45, amp * .45))
        if r.random() < .4: nxt_ = focus                            # often return to the focus point
        if tt + dt > t: break
        tt += dt; prev, cur = cur, nxt_
    k = ease_out_cubic((t - tt) / .066)
    return (prev[0] + (cur[0] - prev[0]) * k, prev[1] + (cur[1] - prev[1]) * k)

def accent_times(words, t0=0., t1=1e9, top=.25):
    """pick stressed words (longest ~25% by duration, plus all-caps/'!' words) in [t0,t1). words = timing.json 'words'."""
    ws = [w for w in words if w.get('t0') is not None and t0 <= w['t0'] < t1 and len(w['w'].strip(".,!?'\"")) > 2]
    if not ws: return []
    durs = sorted(w['t1'] - w['t0'] for w in ws); thr = durs[int(len(durs) * (1 - top))] if len(durs) > 1 else 0
    return [w['t0'] for w in ws if (w['t1'] - w['t0']) >= thr or '!' in w['w'] or (w['w'].isupper() and len(w['w']) > 1)]

def accents(t, times, brow=.35, nod=.07):
    """brow raise + small head nod that LAND on stressed syllables (starts 2 frames early).
    returns (ex_delta, pose_layer). add ex_delta['brow'] to your brow, pose_add the layer."""
    k = 0.
    for a in times: k = max(k, hit(t - a + .066, .07, .32))
    return {'brow': brow * k}, dict(head=(0, nod * k, 0))

_VOICE = {}
def voice_env(path='/home/claude/ep17/voice.wav', rate=100):
    """normalized speech envelope 0..1 at `rate` Hz (cached): 20 ms RMS -> dB gate -> syllable floor -> attack 15 ms / release 45 ms."""
    if path in _VOICE: return _VOICE[path]
    import wave
    w = wave.open(path); sr = w.getframerate(); n = w.getnframes(); ch = w.getnchannels(); sw = w.getsampwidth()
    raw = w.readframes(n); w.close()
    a = np.frombuffer(raw, dtype={1: np.int8, 2: np.int16, 4: np.int32}[sw]).astype(np.float32)
    if ch > 1: a = a.reshape(-1, ch).mean(1)
    a /= float(np.iinfo({1: np.int8, 2: np.int16, 4: np.int32}[sw]).max)
    hop = sr // rate; win = int(sr * .02)
    m = len(a) // hop
    pad = np.concatenate([a, np.zeros(win, np.float32)])
    sq = np.concatenate([[0.], np.cumsum(pad.astype(np.float64) ** 2)])
    idx = np.arange(m) * hop
    rms = np.sqrt((sq[idx + win] - sq[idx]) / win)
    db = 20 * np.log10(rms + 1e-6)
    hi = np.percentile(db[db > -60], 95) if np.any(db > -60) else -10
    lo = hi - 24                                                     # 24 dB range, below = closed
    x = np.clip((db - lo) / (hi - lo), 0, 1)
    # syllable articulation: subtract a local floor (150 ms moving min, smoothed) so the jaw CLOSES between
    # syllables instead of hanging open through a whole phrase
    from numpy.lib.stride_tricks import sliding_window_view as _sw
    k = max(3, int(rate * .15) | 1); kk = max(3, int(rate * .09) | 1)
    base = _sw(np.pad(x, (k // 2, k // 2), mode='edge'), k).min(1)
    base = _sw(np.pad(base, (kk // 2, kk // 2), mode='edge'), kk).mean(1)
    y = np.clip((x - .85 * base) / (1 - .85 * base + 1e-3), 0, 1)
    x = .2 * x + .8 * y
    env = np.zeros_like(x); v = 0.0
    ka = 1 - math.exp(-1 / (rate * .015)); kr = 1 - math.exp(-1 / (rate * .045))
    for i, xi in enumerate(x):
        v += (xi - v) * (ka if xi > v else kr); env[i] = v
    _VOICE[path] = (env.astype(np.float32), rate)
    return _VOICE[path]

def talk_mouth(t_global, amp=.8, lead=.04, window=None, path='/home/claude/ep17/voice.wav', floor=.12):
    """lip-sync from voice amplitude. t_global = SHT[shot]+t (timeline seconds). mouth leads audio by `lead` s
    (reads in sync). window=(t0,t1) restricts to this character's line (outside -> closed). returns {'mouth','smile'?}."""
    if window and not (window[0] - .05 <= t_global <= window[1] + .05): return {'mouth': 0.0}
    env, rate = voice_env(path)
    f = (t_global + lead) * rate; i = int(f)
    if i < 0 or i >= len(env) - 1: return {'mouth': 0.0}
    v = float(env[i] + (env[i + 1] - env[i]) * (f - i))
    v = 0.0 if v < floor else (v - floor) / (1 - floor)
    return {'mouth': amp * v ** .8}

def talk_layer(t_global, amp=1.0, path='/home/claude/ep17/voice.wav'):
    """body that talks: head pitches/rolls a little with loudness changes (not a constant wobble)."""
    env, rate = voice_env(path)
    i = int(t_global * rate); i = max(1, min(len(env) - 2, i))
    d = float(env[i] - env[i - 6 if i >= 6 else 0])
    lv = float(env[i])
    return dict(head=(0, -.05 * amp * max(0, d) * 2, .03 * amp * lv * math.sin(t_global * 2.1)), bob=.006 * lv * amp)

# ============================================================ 7. camera
def cam_lerp(cam0, cam1, k):
    return (tuple(a + (b - a) * k for a, b in zip(cam0[0], cam1[0])), tuple(a + (b - a) * k for a, b in zip(cam0[1], cam1[1])), cam0[2] + (cam1[2] - cam0[2]) * k)

def cam_ease(u, cam0, cam1, ease_fn=ease_in_out_cubic):
    """camera move with a real ease (drop-in for K(u, cam0, cam1))"""
    return cam_lerp(cam0, cam1, ease_fn(u))

def cam_settle(t, t0, cam0, cam1, f=.9, zeta=.75):
    """push-in that arrives with a tiny overshoot and settles (feels operated, not tweened)"""
    return cam_lerp(cam0, cam1, spring(t - t0, f, zeta))

def handheld(cam3, t, amp=.025, seed=0, speed=1.0):
    """low-frequency 'operator' drift (no jitter). amp in world units at the camera (.015 locked-off, .04 doc-style).
    target drifts less than position so the subject stays framed. Use t = GLOBAL time so cuts don't restart it."""
    pos, tg, fov = cam3; s = speed
    dp = (amp * fbm(t * .45 * s, seed + 1), amp * .7 * fbm(t * .38 * s, seed + 2), amp * .5 * fbm(t * .31 * s, seed + 3))
    dt = (amp * .35 * fbm(t * .5 * s, seed + 4), amp * .3 * fbm(t * .43 * s, seed + 5), 0)
    return (tuple(a + b for a, b in zip(pos, dp)), tuple(a + b for a, b in zip(tg, dt)), fov * (1 + .004 * fbm(t * .2, seed + 6)))

def handheld_roll(t, deg=.5, seed=0): return math.radians(deg) * fbm(t * .33, seed + 7)

def shake_hit(t, t0, amp=.08, dur=.35):
    """impact shake that decays (use as sc(..., shake=shake_hit(t, kp), lt=t))"""
    lt = t - t0
    return 0.0 if lt < 0 or lt > dur else amp * (1 - lt / dur) ** 2

# ============================================================ 8. squash & stretch for PROPS (we own their radii)
def squash_radii(r, s):
    """volume-preserving: s>1 stretch along y, s<1 squash. r=(rx,ry,rz)"""
    s = max(.3, s); k = 1 / math.sqrt(s)
    return (r[0] * k, r[1] * s, r[2] * k)

def bounce_y(t, t0, h0=3.0, rest=.3, e=.55, g=18.):
    """ball/candy drop with decaying bounces; returns (y, squash factor) -> squash on contact, stretch in fast fall."""
    lt = t - t0
    if lt < 0: return h0, 1.0
    v = math.sqrt(2 * g * max(h0 - rest, 1e-3)); tc = v / g; tt = lt
    if tt < tc: y = h0 - .5 * g * tt * tt; vel = g * tt
    else:
        tt -= tc; vb = v * e
        while vb > .3:
            T_ = 2 * vb / g
            if tt < T_: break
            tt -= T_; vb *= e
        if vb <= .3: return rest, 1.0
        y = rest + vb * tt - .5 * g * tt * tt; vel = abs(vb - g * tt)
    sq = 1 + min(.35, vel * .02)                                     # stretch with speed
    if y - rest < .06: sq = .7                                       # squash on contact frame
    return max(rest, y), sq

def pop_in(t, t0, dur=.28, s=2.4):
    """scale factor for things appearing: 0 -> 1.2 -> 1 (ease_out_back)"""
    return 0.0 if t < t0 else ease_out_back((t - t0) / dur, s)

# ============================================================ 9. set life (world.py primitives: S.rs.ell / S.rs.cap / S.rs.box + world._m)
def _m(col, gloss=.12, emis=0.):
    import world
    return world._m(col, gloss, emis)

def _V(*a): return np.array(a, np.float32)

def birds(S, t, center=(0., 24., -45.), n=5, radius=16., seed=0, s=1.0, col='#55566a'):
    """small flock gliding on wide lazy arcs (flap-flap-glide), each bird offset in phase + height.
    Keep them far (z<-30) and high: they read as 'life' at 6-10 px."""
    r = random.Random(seed); m = _m(col, .1)
    for i in range(n):
        ph = r.uniform(0, TAU); rr = radius * r.uniform(.7, 1.15); sp = r.uniform(.09, .14)
        a = t * sp + ph * .25 + i * .18
        x = center[0] + math.cos(a) * rr + i * .9; z = center[2] + math.sin(a) * rr * .45
        y = center[1] + 1.5 * math.sin(a * 2.3 + ph) + i * .4
        cyc = (t * 1.1 + ph) % 2.5                                  # flap for 1.1 s, glide 1.4 s
        flap = math.sin(t * 15 + ph) * (1 if cyc < 1.1 else .15)
        yaw = math.atan2(-math.sin(a), .45 * math.cos(a))          # face along the flight tangent
        R = np.array([[math.cos(yaw), 0, math.sin(yaw)], [0, 1, 0], [-math.sin(yaw), 0, math.cos(yaw)]], np.float32)
        c = _V(x, y, z)
        S.rs.ell(c, _V(.13, .11, .34) * s, m, R)
        for sx in (-1, 1):                                          # gull 'M' wing: shoulder up, tip down
            el = c + R @ _V(sx * .45 * s, (.12 + .35 * flap) * s, -.05 * s)
            tip = el + R @ _V(sx * .45 * s, (-.12 + .25 * flap) * s, -.12 * s)
            S.rs.cap(c + R @ _V(sx * .08 * s, .03 * s, 0), el, .06 * s, m)
            S.rs.cap(el, tip, .045 * s, m)

def leaves(S, t, center=(0., 0., 0.), area=6., n=10, h=6., seed=0, cols=('#f2a33a', '#e8653a', '#9ccf4a', '#ffd23f')):
    """leaves/petals drifting down in a loop: slow fall + pendulum sway + tumbling. Place near camera for depth."""
    r = random.Random(seed)
    for i in range(n):
        x0 = center[0] + r.uniform(-area, area); z0 = center[2] + r.uniform(-area * .5, area * .5)
        spd = r.uniform(.35, .6); ph = r.uniform(0, TAU)
        k = (t * spd / h + r.random()) % 1.0
        y = center[1] + h * (1 - k)
        sw = math.sin(t * 1.7 + ph)
        x = x0 + .7 * sw; z = z0 + .3 * math.cos(t * 1.3 + ph)
        a = sw * .9; b = t * 2.1 + ph
        R = np.array([[1, 0, 0], [0, math.cos(a), -math.sin(a)], [0, math.sin(a), math.cos(a)]], np.float32) @ \
            np.array([[math.cos(b), 0, math.sin(b)], [0, 1, 0], [-math.sin(b), 0, math.cos(b)]], np.float32)
        S.rs.ell(_V(x, y, z), _V(.16, .025, .1), _m(cols[i % len(cols)], .1), R)

def chimney_tops():
    """exact chimney top positions of world.town() houses (same seeds as world.house)."""
    import world
    out = []
    for i, (x, z, w, h, col) in enumerate(world.BUILD):
        hh = min(h, 13) * .8 + 2; ww = w * .92; fx, fz = -x, -z
        face = (np.sign(fx), 0) if abs(fx) > abs(fz) else (0, np.sign(fz))
        if random.Random(i).random() < .7:
            yaw = math.atan2(face[0], face[1]); d = ww * .85
            ox, oy, oz = ww * .45, ww * .55, -d * .3
            cx = x + math.cos(yaw) * ox + math.sin(yaw) * oz; cz = z - math.sin(yaw) * ox + math.cos(yaw) * oz
            out.append((float(cx), float(hh + oy + .9), float(cz)))
    return out

def smoke(S, t, top, n=5, rise=1.6, wind=(.7, 0., .2), seed=0, col='#f3f1f0', s=1.0):
    """chimney smoke / steam: puffs rise, swell, drift with wind, then shrink away (renderer has no alpha).
    steam from a cup: smoke(S, t, cup_top, n=4, rise=.35, s=.18)."""
    r = random.Random(seed); m = _m(col, 0., .3)
    life = 3.2
    for i in range(n):
        k = ((t + i * life / n + r.random() * .2) % life) / life
        y = top[1] + rise * life * k * s
        sw = math.sin(t * 1.3 + i * 1.7) * .25 * k * s
        p = _V(top[0] + wind[0] * k * life * s + sw, y, top[2] + wind[2] * k * life * s)
        rr = (.25 + .75 * math.sin(math.pi * min(1, k * 1.15)) ** .7) * (.42 + .12 * r.random()) * s
        if rr > .03: S.rs.ell(p, _V(rr, rr * .85, rr), m)

def town_smoke(S, t, cam_pos=None, maxd=60., n=5):
    """smoke on every chimney of world.town() within maxd of the camera (cheap: ~5 ellipsoids each)"""
    for j, top in enumerate(chimney_tops()):
        if cam_pos is not None and math.dist((top[0], top[2]), (cam_pos[0], cam_pos[2])) > maxd: continue
        smoke(S, t, top, n=n, seed=j)

def laundry(S, a, b, t, cols=('#ff6f91', '#ffffff', '#5ab8ff', '#ffd23f', '#7ccf55'), sag=.35, wind=1.0, seed=0):
    """washing line between posts a,b (xyz of rope ends). Clothes swing on the rope with per-item delay
    (wind travels along the line = overlap)."""
    a = np.asarray(a, np.float32); b = np.asarray(b, np.float32); rope = _m('#f4f0e6', .1)
    N = 8; prev = None; pts = []
    for k in range(N + 1):
        u = k / N; p = a + (b - a) * u; p = p.copy(); p[1] -= sag * 4 * u * (1 - u) * (1 + .05 * math.sin(t * 1.4))
        pts.append(p)
        if prev is not None: S.rs.cap(prev, p, .025, rope)
        prev = p
    r = random.Random(seed); n = len(cols)
    for i, c in enumerate(cols):
        u = (i + .7) / (n + .4); p = a + (b - a) * u; p = p.copy(); p[1] -= sag * 4 * u * (1 - u)
        sw = wind * (.25 * math.sin(t * 2.0 - u * 2.5) + .12 * fbm(t * .7 + i, seed + i))
        w = r.uniform(.17, .26); hgt = r.uniform(.22, .36)        # half-sizes: a shirt is ~0.5 x 0.6 m
        R = np.array([[1, 0, 0], [0, math.cos(sw), -math.sin(sw)], [0, math.sin(sw), math.cos(sw)]], np.float32)
        S.rs.box(p + R @ _V(0, -hgt, 0), _V(w, hgt, .03), _m(c, .05), R)

def butterflies(S, t, center=(0., 1.2, 0.), n=3, area=2.5, seed=0, cols=('#ffd23f', '#ff8ac8', '#ffffff')):
    """erratic flutter near flowers/bushes: lissajous path + fast wing flap (2 tilted discs)."""
    r = random.Random(seed)
    for i in range(n):
        ph = r.uniform(0, TAU); m = _m(cols[i % len(cols)], .1, .15)
        x = center[0] + area * math.sin(t * .7 + ph) * math.cos(t * .31 + ph)
        z = center[2] + area * .6 * math.sin(t * .53 + ph * 2)
        y = center[1] + .5 * math.sin(t * 1.9 + ph) + .25 * abs(math.sin(t * 6 + ph))
        f = .9 * math.sin(t * 24 + ph)
        for sx in (-1, 1):
            a = sx * (.3 + f)
            R = np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]], np.float32)
            S.rs.ell(_V(x, y, z) + R @ _V(sx * .09, 0, 0), _V(.09, .012, .07), m, R)

def sway(t, seed=0, amp=.04, speed=.6):
    """gentle wind angle for anything you build yourself (tree crowns, signs, flags): use in an Rz/Rx."""
    return amp * (math.sin(t * speed * TAU * .5 + seed) * .6 + .4 * fbm(t * speed, seed))

def living_set(S, t, env='day', cam_pos=None, near=(0., 0., 4.), chimneys=True):
    """one-call 'world is alive' pass for town exteriors: flock + chimney smoke + a few drifting leaves near camera.
    ~60-90 extra primitives."""
    if env in ('day', 'morning', 'noon', 'sunset'):
        birds(S, t, (0., 22., -48.), 5, 16., seed=1, col='#55566a' if env != 'sunset' else '#5a3a4a')
    if chimneys: town_smoke(S, t, cam_pos, maxd=55., n=4)
    leaves(S, t, near, 4., 6, 5., seed=2)
