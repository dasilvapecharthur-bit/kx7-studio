"""Synthesized sound effects track for episode 3, aligned with transitions and thought-bubble pops."""
import sys, math, json
sys.path.insert(0, '/home/claude/ep3')
import numpy as np, wave
from scipy.signal import butter, sosfilt

SR = 48000
rng = np.random.default_rng(3)
def env(n, a=.005, r=None):
    t = np.arange(n) / SR
    e = np.minimum(1, t / max(a, 1e-4))
    if r: e *= np.exp(-t / r)
    return e
def bp(x, lo, hi): return sosfilt(butter(2, [lo, hi], 'bandpass', fs=SR, output='sos'), x)
def lp(x, f): return sosfilt(butter(2, f, 'lowpass', fs=SR, output='sos'), x)
def hp(x, f): return sosfilt(butter(2, f, 'highpass', fs=SR, output='sos'), x)
def sweep(f0, f1, dur, shape=1.0):
    n = int(dur * SR); t = np.arange(n) / SR
    f = f0 + (f1 - f0) * (t / dur) ** shape
    return np.sin(2 * np.pi * np.cumsum(f) / SR)

def svf_bp(x, fc, q=1.2):
    """state-variable band-pass with per-sample cutoff (smooth sweeps, no clicks)"""
    lo = bd = 0.0; out = np.empty_like(x)
    f = 2 * np.sin(np.pi * np.clip(fc, 20, SR / 6) / SR); d = 1 / q
    for i in range(len(x)):
        hi = x[i] - lo - d * bd
        bd += f[i] * hi; lo += f[i] * bd
        out[i] = bd
    return out

def whoosh(dur=.32, up=True):
    n = int(dur * SR); u = np.linspace(0, 1, n)
    fc = 300 + 3500 * (u if up else 1 - u) ** 1.3
    out = svf_bp(rng.standard_normal(n), fc, .9)
    e = np.sin(np.pi * u) ** 1.5
    return out * e * .5

def punch():
    n = int(.25 * SR); t = np.arange(n) / SR
    th = np.sin(2 * np.pi * np.cumsum(110 * np.exp(-t * 14) + 45) / SR) * np.exp(-t * 14)
    w = whoosh(.18) * .35
    return th * 1.2 + np.pad(w, (0, n - len(w)))

def shimmer():
    n = int(.6 * SR); t = np.arange(n) / SR
    x = sum(np.sin(2 * np.pi * f * t * (1 + .4 * t)) for f in (1320, 1760, 2640, 3520)) / 4
    return (x * np.exp(-t * 5) * .6 + hp(rng.standard_normal(n), 6000) * np.exp(-t * 12) * .4)

def pop():
    n = int(.1 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * np.cumsum(700 * np.exp(-t * 40) + 160) / SR) * np.exp(-t * 35) * 1.1

def bloop():
    n = int(.22 * SR); t = np.arange(n) / SR
    x = np.sin(2 * np.pi * np.cumsum(260 + 1100 * (t / .22) ** .7) / SR) * np.exp(-t * 9)
    sp = np.sin(2 * np.pi * 2600 * t) * np.exp(-((t - .08) / .03) ** 2) * .3
    return (x + sp) * .9

def cricket(dur=1.6):
    n = int(dur * SR); t = np.arange(n) / SR
    car = np.sin(2 * np.pi * 4600 * t)
    chirp = ((np.sin(2 * np.pi * 30 * t) > .3) * ((t % .55) < .18)).astype(float)
    return car * lp(chirp, 200) * .35

def bell():
    n = int(3.2 * SR); t = np.arange(n) / SR
    f0 = 196
    x = sum(a * np.sin(2 * np.pi * f0 * r * t) * np.exp(-t / d) for r, a, d in ((1, 1, 2.2), (2.0, .6, 1.5), (2.4, .45, 1.0), (3.0, .35, .8), (4.2, .25, .5), (.5, .5, 2.8)))
    return x * env(n, .002) * .55

def ticks(dur=3.0, rate=.12):
    n = int(dur * SR); out = np.zeros(n)
    k = int(.015 * SR); clk = hp(rng.standard_normal(k), 2500) * np.exp(-np.arange(k) / SR * 400)
    i = 0; j = 0
    while i + k < n:
        out[i:i + k] += clk * (1 if j % 2 else .6); i += int(rate * SR); j += 1
    return out * .7

def scratch():
    n = int(.55 * SR); t = np.arange(n) / SR
    fc = 700 + 1800 * np.abs(np.sin(t / .55 * 9.5))
    out = svf_bp(rng.standard_normal(n), fc, 2.5)
    tone = np.sin(2 * np.pi * np.cumsum(300 + 900 * np.abs(np.sin(t / .55 * 9.5))) / SR) * .4
    return (out * .8 + tone) * np.sin(np.pi * t / .55) ** .5

def boing():
    n = int(.6 * SR); t = np.arange(n) / SR
    f = 140 + 120 * t / .6 + 40 * np.sin(2 * np.pi * 14 * t) * np.exp(-t * 3)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 4) * 1.0

def squish():
    n = int(.4 * SR); t = np.arange(n) / SR
    x = lp(rng.standard_normal(n), 500) * 4
    wob = 1 + .8 * np.sin(2 * np.pi * 18 * t)
    return x * wob * np.sin(np.pi * t / .4) * .8

def ding():
    n = int(.9 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 1568 * t) + .5 * np.sin(2 * np.pi * 2352 * t) + .3 * np.sin(2 * np.pi * 3136 * t)) * np.exp(-t * 4) * .45

def sting():
    n = int(1.1 * SR); t = np.arange(n) / SR
    saw = sum(np.sin(2 * np.pi * 73.4 * k * t) / k for k in range(1, 12))
    x = lp(saw, 900) * np.exp(-t * 2.2) * env(n, .01)
    return x * .8

def slide_down():
    n = int(.7 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * np.cumsum(900 - 600 * t / .7) / SR) * np.sin(np.pi * t / .7) * .45

def cheer_noise(dur=2.0):
    n = int(dur * SR); x = bp(rng.standard_normal(n), 400, 3000)
    am = 1 + .5 * np.sin(2 * np.pi * 3 * np.arange(n) / SR)
    return x * am * np.sin(np.pi * np.arange(n) / n) ** .6 * .5

if __name__ == '__main__':
    from ep3shots import SHT, DUR, TRANS, wt, ORDER
    N = int((DUR + 1) * SR); trk = np.zeros(N)
    def put(t, x, g=1.0):
        i = int(max(0, t) * SR); j = min(N, i + len(x)); trk[i:j] += x[:j - i] * g
    S = lambda n: SHT[n]
    # transitions
    for n, tr in TRANS.items():
        t = S(n)
        if tr in ('whip', 'whipL'): put(t - .14, whoosh(.32), .55)
        elif tr == 'zoom': put(t - .02, punch(), .45)
        elif tr == 'flash': put(t - .03, shimmer(), .4)
    # thought bubbles: (shot, cloud word or None for start, sticker word or None for start)
    BUBS = [('s06', 'brain', 'wet'), ('s08', 'brain', 'gas'), ('s11', None, 'nothing'), ('s13', 'brain', 'last'), ('s15', 'brain', 'cucumber'),
            ('s17', 'brain', 'hides'), ('s23', None, 'banana'), ('s26', None, None), ('s27', None, 'breaking'), ('s28', 'brain', 'who'),
            ('s31', None, 'nothing'), ('s32', None, 'white'), ('s37', 'thinking', 'absolutely'), ('s42', None, 'believe'), ('s48', None, None)]
    for n, cw, sw in BUBS:
        tc = S(n) + (wt(n, cw) - .1 if cw else -.1) + .12
        ts = S(n) + (wt(n, sw) - .05 if sw else .05)
        put(tc, pop(), .5); put(ts, bloop(), .55)
    # one-offs
    for k in range(7): put(S('s01') + 2.25 + k * .13, pop(), .25)
    put(S('s02') + .02, boing(), .5)
    put(S('s06') + wt('s06', 'wet'), squish(), .5)
    put(S('s12') + wt('s12', 'two'), ding(), .35)
    put(S('s17') + wt('s17', 'cookies'), punch(), .4)
    put(S('s20') + .15, cricket(1.6), .5)
    put(S('s21') + wt('s21', 'serious'), sting(), .45)
    put(S('s24') + .05, ticks(S('s25') - S('s24') - .1), .45)
    put(S('s25') + wt('s25', 'chaos'), cheer_noise(2.4), .25)
    put(S('s30') + wt('s30', 'perfect'), ding(), .45)
    put(S('s34') + .05, cheer_noise(2.6), .3)
    put(S('s36') + wt('s36', 'mayor'), cheer_noise(1.8), .3)
    put(S('s38') + wt('s38', 'rang') - .05, bell(), .55)
    put(S('s39') + wt('s39', 'over'), slide_down(), .35)
    put(S('s43') + wt('s43', 'voice'), sting(), .5)
    put(S('s45') + wt('s45', 'early'), punch(), .5)
    put(S('s46') + .0, scratch(), .6)
    put(S('s48') + .05, boing(), .3)
    trk = trk[:int(DUR * SR) + SR // 2]
    trk = trk / max(1e-6, np.abs(trk).max()) * .85
    pcm = (np.stack([trk, trk], 1) * 32767).astype(np.int16)
    with wave.open('/home/claude/ep3/sfx.wav', 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    print('sfx ok', len(trk) / SR)
