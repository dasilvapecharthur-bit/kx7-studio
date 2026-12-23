import numpy as np,subprocess
from scipy.signal import butter,sosfilt,fftconvolve
import json as _j
SR=48000;D=_j.load(open("words.json"))[-1]["end"]+2.55;N=int(D*SR);rg=np.random.RandomState(1);pi=np.pi
def load(f, ch=2): return np.frombuffer(subprocess.run(f'ffmpeg -v error -i {f} -ac {ch} -ar {SR} -f f32le -', shell=True, capture_output=True).stdout, np.float32).reshape(-1, ch).copy()
T = lambda d: np.arange(int(d * SR)) / SR
def filt(x, lo=None, hi=None, o=2):
    if lo: x = sosfilt(butter(o, lo, 'hp', fs=SR, output='sos'), x, axis=0)
    if hi: x = sosfilt(butter(o, hi, 'lp', fs=SR, output='sos'), x, axis=0)
    return x
def env(n, a, r):
    e = np.ones(n); A, R = min(n, max(1, int(a * SR))), min(n, max(1, int(r * SR))); e[:A] = np.linspace(0, 1, A) ** 1.5; e[-R:] *= np.linspace(1, 0, R) ** 1.5; return e
def noise(d): return rg.randn(int(d * SR))
def ir(sec, bright=6000, seed=2): r = np.random.RandomState(seed); n = int(sec * SR); x = r.randn(n, 2) * np.exp(-6.2 * np.arange(n) / n)[:, None]; x = filt(x, 180, bright); x[:200] *= np.linspace(0, 1, 200)[:, None]; return x / np.sqrt((x ** 2).sum(0)).max()
HALL, ROOM = ir(3.6, 5000), ir(.7, 7000, 5)
def rev(x, I, wet): return x + wet * np.stack([fftconvolve(x[:, c], I[:, c])[:len(x)] for c in (0, 1)], 1)
sfx, mus = np.zeros((N + SR * 6, 2)), np.zeros((N + SR * 6, 2))
D0 = 0.0; SH = [False]
def put(b, x, t, db=-12, pan=0.):
    if b is sfx and False: t += D0
    x = np.asarray(x, float); x = np.stack([x * np.cos((pan + 1) * pi / 4), x * np.sin((pan + 1) * pi / 4)], 1) * 1.2 if x.ndim == 1 else x
    pk = np.abs(x).max() + 1e-9; i = int(max(0, t) * SR); n = min(len(x), len(b) - i); b[i:i + n] += x[:n] / pk * 10 ** (db / 20)
def sweep(f0, f1, d, k=1.): t = T(d); f = f0 * (f1 / f0) ** ((t / d) ** k); return np.sin(2 * pi * np.cumsum(f) / SR)
def bell(f, d=4., H=((1, 1), (2, .6), (2.4, .45), (3, .35), (4.2, .25), (5.4, .15), (.5, .5))): t = T(d); return sum(a * np.sin(2 * pi * f * h * t) * np.exp(-t * (1.1 + h * .55)) for h, a in H) * env(len(t), .002, .1)
def celesta(f, d=1.8): t = T(d); return (np.sin(2 * pi * f * t) + .35 * np.sin(2 * pi * 4 * f * t) * np.exp(-t * 9) + .2 * np.sin(2 * pi * 2.01 * f * t)) * np.exp(-t * 3.2) * env(len(t), .002, .1)
def whoosh(d, f0=300, f1=3000, peak=.5):
    n = noise(d); t = T(d) / d; o = np.zeros_like(n); K = 24; L = len(n) // K
    for k in range(K): c = f0 + (f1 - f0) * np.exp(-((k / K - peak) / .25) ** 2); w = np.zeros(len(n)); a, b = max(0, (k - 1) * L), min(len(n), (k + 2) * L); w[a:b] = np.hanning(b - a); o += filt(n, c * .6, min(c * 1.7, 20000)) * w
    return o * np.exp(-((t - peak) / .24) ** 2)
def boom(d=2.2, f=70): t = T(d); return np.tanh(2.2 * sweep(f * 1.8, f * .5, d, .35) * np.exp(-t * 2.4)) + .35 * filt(noise(d), None, 300) * np.exp(-t * 4)
def pop(f=500): t = T(.12); return np.sin(2 * pi * np.cumsum(f * (1 + 1.6 * t / .12)) / SR) * np.exp(-t * 30)
def moo(d=1.1, f=150):
    t = T(d); p = f * (1 + .16 * np.sin(pi * t / d) - .10 * (t / d)); ph = 2 * pi * np.cumsum(p * (1 + .012 * np.sin(2 * pi * 6 * t))) / SR; s = sum(np.sin(k * ph) / k for k in range(1, 26)); o = 1 - .7 * np.exp(-t * 7); return (filt(s, 180, 520) + .55 * filt(s, 650, 1000) * o + .15 * filt(s, 2000, 2700)) * env(len(t), .09, .3)
def bark(f=420, d=.16): t = T(d); ph = 2 * pi * np.cumsum(f * (1 + .7 * np.exp(-((t - .04) / .03) ** 2) - .5 * t / d)) / SR; s = np.tanh(2 * sum(np.sin(k * ph) / k for k in range(1, 14))) + .4 * noise(d)[:len(t)]; return filt(s, 350, 3200) * env(len(t), .008, .09)
def whale(notes, d, f=1., harm=9, br=1800):
    """notes: [(time 0..1, Hz)]"""
    t = T(d); p = np.exp(np.interp(t / d, [a for a, _ in notes], [np.log(b * f) for _, b in notes])); k = int(.16 * SR); p = np.convolve(np.pad(p, k, 'edge'), np.hanning(2 * k + 1) / np.hanning(2 * k + 1).sum(), 'valid')[:len(t)]
    p = p * (1 + .010 * np.sin(2 * pi * 5.1 * t) * np.clip(t / d * 2, 0, 1)); ph = 2 * pi * np.cumsum(p) / SR; s = sum(np.sin(h * ph + h) * (.62 ** (h - 1)) * (1 + .4 * np.sin(2 * pi * (.7 + .3 * h) * t)) for h in range(1, harm)); s += .5 * np.sin(.5 * ph) + .06 * filt(noise(d), 300, 1500)[:len(t)]
    return filt(s, 45, br) * env(len(t), .35, .7)
A4 = 440.; n2f = lambda m: A4 * 2 ** ((m - 69) / 12)
def pad(ns, d, br=2600, a=.5, r=1.2, vox=.5):
    t = T(d); o = np.zeros((len(t), 2))
    for m in ns:
        f = n2f(m)
        for c in (0, 1):
            for dt in (-7, -2.5, 3, 8): ph = 2 * pi * f * 2 ** ((dt + (2 if c else -2)) / 1200) * t + rg.uniform(0, 6) + .25 * np.sin(2 * pi * 4.6 * t + dt); o[:, c] += 2 * ((ph / (2 * pi)) % 1) - 1
        v = sum(np.sin(2 * pi * f * h * t * (1 + .0006 * h) + .3 * np.sin(2 * pi * 5 * t)) * w for h, w in ((1, 1.), (2, .5), (3, .28), (4, .1))); o += vox * 2.2 * v[:, None]
    return filt(o, 70, br) * env(len(t), a, r)[:, None]
def strings_low(m, d): return pad([m, m - 12], d, 700, .15, .6, .8)
