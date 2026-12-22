"""full synthesized score + sound design (numpy). only the voice is external; bg track = Arthur's series track."""
import numpy as np, subprocess, json
from scipy.signal import butter, sosfilt, fftconvolve
SR = 48000; CUT = [0, 3.1, 4.8, 7.22, 8.0, 8.93, 12.42, 15.3, 16.42, 17.75, 18.75, 21.72, 22.83, 26.25, 27.6, 29.08, 34.42, 38.2, 40.12, 41.6, 44.5, 46.68, 49.25, 50.5833, 52.5833, 55.25, 58.15, 61.75, 62.25]
D = CUT[-1]; N = int(D * SR); rg = np.random.RandomState(1); pi = np.pi
def load(f, ch=2): return np.frombuffer(subprocess.run(f'ffmpeg -v error -i {f} -ac {ch} -ar {SR} -f f32le -', shell=True, capture_output=True).stdout, np.float32).reshape(-1, ch).copy()
T = lambda d: np.arange(int(d * SR)) / SR
def filt(x, lo=None, hi=None, o=2):
    if lo: x = sosfilt(butter(o, lo, 'hp', fs=SR, output='sos'), x, axis=0)
    if hi: x = sosfilt(butter(o, hi, 'lp', fs=SR, output='sos'), x, axis=0)
    return x
def env(n, a, r):
    e = np.ones(n); A, R = max(1, int(a * SR)), max(1, int(r * SR)); e[:A] = np.linspace(0, 1, A) ** 1.5; e[-R:] *= np.linspace(1, 0, R) ** 1.5; return e
def noise(d): return rg.randn(int(d * SR))
def ir(sec, bright=6000, seed=2): r = np.random.RandomState(seed); n = int(sec * SR); x = r.randn(n, 2) * np.exp(-6.2 * np.arange(n) / n)[:, None]; x = filt(x, 180, bright); x[:200] *= np.linspace(0, 1, 200)[:, None]; return x / np.sqrt((x ** 2).sum(0)).max()
HALL, ROOM = ir(3.6, 5000), ir(.7, 7000, 5)
def rev(x, I, wet): return x + wet * np.stack([fftconvolve(x[:, c], I[:, c])[:len(x)] for c in (0, 1)], 1)
sfx, mus = np.zeros((N + SR * 6, 2)), np.zeros((N + SR * 6, 2))
D0 = 6.0; SH = [True]
def put(b, x, t, db=-12, pan=0.):
    if b is sfx and SH[0] and t >= 48.99: t += D0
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
# ------------------------------------------------ SFX by scene
tb = bell(174.6, 5.) + .7 * bell(87.3, 5.); put(sfx, tb, 0, -9, -.1); put(sfx, boom(1.8, 60), 0, -7); put(sfx, whoosh(1.6, 150, 1800, .35), .0, -13); put(sfx, sweep(90, 520, 1.6, 1.4) * env(int(1.6 * SR), .3, .9), .1, -23); put(sfx, moo(1.15, 165), 1.45, -15, .3); put(sfx, tb, 2.55, -14)
for i in range(6): put(sfx, filt(noise(.03), 1800, 7000) * np.exp(-T(.03) * 160), 3.12 + .28 * i, -13 if i % 2 else -11, -.2 + .4 * (i % 2))
put(sfx, moo(.7, 210), 3.95, -19, -.3)
def creak(d, f=90): t = T(d); g = (np.sin(2 * pi * np.cumsum(f * (1 + .5 * np.sin(2 * pi * 1.7 * t) + .2 * rg.randn(len(t)).cumsum() / 900)) / SR) > .93) * 1.; return filt(g, 500, 3500) * env(len(t), .1, .2)
put(sfx, creak(1.5), 5.0, -20); put(sfx, creak(.7, 120), 6.6, -18); put(sfx, whoosh(.5, 200, 1200), 4.85, -18); put(sfx, pop(300), 6.62, -14)
for i, (t0, f) in enumerate(((7.24, 150), (7.42, 190), (7.62, 235))): put(sfx, moo(.62, f), t0, -15, (-.5, .5, 0)[i])
t = T(.8); put(sfx, sum(np.sin(2 * pi * np.cumsum(620 * (1 + .25 * np.sin(2 * pi * 5.5 * t)) * h) / SR) * w for h, w in ((1, 1), (2, .4), (3, .2))) * env(len(t), .06, .35), 8.12, -22, .3)
put(sfx, boom(1.0, 95), 8.95, -13); [put(sfx, filt(noise(.05), 200, 2500) * np.exp(-T(.05) * 70), 10.35 + .11 * i, -15 - (i % 3), .1) for i in range(12)]; [put(sfx, bell(1900 + 170 * (i % 4), .25), 10.38 + .13 * i, -30, .2) for i in range(10)]
[put(sfx, bark(f), t0, d_, p) for t0, f, d_, p in ((12.62, 460, -15, 0), (12.86, 520, -15, .1), (14.35, 560, -18, -.2), (17.2, 520, -26, .5), (22.35, 600, -15, 0), (22.55, 640, -16, 0), (55.0, 560, -14, .2), (55.2, 620, -14, .2))]; put(sfx, sweep(300, 700, 1.6) * env(int(1.6 * SR), .4, .8), 12.6, -30); put(sfx, whoosh(2.4, 200, 1300, .5), 12.6, -20)
put(sfx, whoosh(.9, 250, 4200, .35), 15.45, -9); put(sfx, boom(.8, 110), 15.62, -14); wind = filt(noise(11.2), 250, 1500); w_ = wind * (.6 + .4 * np.sin(2 * pi * .45 * T(11.2))) * env(len(wind), .5, 2.); put(sfx, w_, 15.6, -23, -.2); put(sfx, whoosh(.7, 300, 3000), 16.35, -14, -.4); [put(sfx, pop(380 + 60 * i), 16.75 + .13 * i, -20, .4) for i in range(5)]; put(sfx, whoosh(.7, 300, 3000), 17.65, -14, .4); put(sfx, bell(392, 2.6), 17.95, -14, .1); put(sfx, bell(330, 2.6), 18.3, -16, .1)
put(sfx, whoosh(.6, 300, 2200), 18.65, -15); t = T(1.5); fl = filt(noise(1.5), 250, 1600) * (1 + .7 * np.sin(2 * pi * np.cumsum(9 + 12 * t) / SR)) * env(len(t), .15, .8); put(sfx, fl, 20.55, -17); [put(sfx, filt(noise(.09), 2500, 9000) * np.exp(-T(.09) * 35), x, -22, .1) for x in (19.05, 19.3, 19.8, 19.95)]; q = sweep(900, 1500, .16) * env(int(.16 * SR), .01, .08); put(sfx, np.sign(q) * abs(q) ** .5, 20.05, -23, -.5); put(sfx, np.sign(q) * abs(q) ** .5, 20.25, -25, -.5)
put(sfx, boom(.5, 130), 22.05, -13); put(sfx, whoosh(.5, 300, 2500), 21.68, -14); [put(sfx, celesta(n2f(m)), 22.15 + .07 * i, -20, -.3 + .15 * i) for i, m in enumerate((78, 81, 85, 90))]
for i in range(6): put(sfx, filt(noise(.12), 900, 5200) * env(int(.12 * SR), .02, .08), 22.95 + .30 * i, -24 + i * .3)
put(sfx, whoosh(3.0, 80, 700, .75), 24.0, -15); dr = filt(sum(np.sin(2 * pi * f * T(3.6)) for f in (36.7, 46.2, 55.3, 73.6)), 25, 220) * env(int(3.6 * SR), 1.2, .5); put(mus, dr, 25.6, -11); [put(sfx, boom(.35, 55), 26.4 + .62 * i + d_, -14) for i in range(3) for d_ in (0, .19)]
lid = filt(noise(.5), 80, 700) * env(int(.5 * SR), .2, .2); put(sfx, lid, 28.1, -15); put(sfx, whale([(0, 60), (.3, 82), (.7, 74), (1, 52)], 1.9), 28.05, -7); put(sfx, boom(2.4, 48), 28.2, -5)
# whale voices
put(sfx, whale([(0, 98), (.18, 185), (.42, 147), (.6, 220), (.8, 185), (1, 110)], 4.2), 30.6, -12, -.2); put(sfx, whoosh(1.5, 60, 1500, .8), 34.0, -13); put(sfx, boom(3., 52), 35.05, -4); put(sfx, whoosh(2.2, 120, 2600, .25), 35.0, -8, .2); put(sfx, whale([(0, 147), (.3, 294), (.6, 247), (1, 185)], 2.7), 35.5, -11, .1)
put(sfx, whoosh(2.4, 200, 1700, .6), 37.9, -13); put(sfx, sweep(700, 180, 1.8, 1.2) * env(int(1.8 * SR), .3, .4), 38.3, -25); put(sfx, moo(.6, 260), 38.9, -21, .5); [put(sfx, pop(450 + 90 * i), 40.6 + .16 * i, -21, .2) for i in range(2)]; put(sfx, bark(430, .13), 41.15, -21, .3)
put(sfx, whale([(0, 294), (.25, 440), (.55, 370), (1, 294)], 2.6, br=2600), 42.4, -19, .3); put(sfx, whale([(0, 220), (.2, 440), (.45, 370), (.65, 554), (1, 370)], 2.6, br=3000), 44.5, -13, .2); put(sfx, whoosh(1.2, 100, 1200), 44.2, -16); put(sfx, whoosh(.7, 300, 2600), 46.6, -17)
[put(sfx, celesta(n2f(m)), 47.75 + .11 * i, -17, .1 * i) for i, m in enumerate((78, 81, 85, 90, 93))]; put(sfx, whale([(0, 110), (.3, 220), (.6, 185), (1, 147)], 3.0), 49.2, -13, .4); put(sfx, whale([(0, 220), (.25, 370), (.6, 554), (1, 440)], 2.8, br=3000), 49.7, -14, -.4); put(sfx, whoosh(1.4, 100, 1600, .7), 49.0, -14); put(sfx, boom(2.2, 60), 50.95, -7)
[put(sfx, celesta(n2f(m), 2.4), 50.95 + .055 * i, -15 - .3 * i, np.sin(i)) for i, m in enumerate((66, 69, 73, 78, 81, 85, 90, 93, 97, 102))]
put(sfx, whoosh(.6, 200, 2000), 52.05, -15); put(sfx, creak(.5, 140), 53.3, -20, .3); put(sfx, boom(.4, 120), 52.5, -15, .3); q2 = bell(1400, .5); put(sfx, q2, 54.42, -21); put(sfx, whoosh(.8, 250, 4500, .45), 55.0, -9); put(sfx, whoosh(1.0, 200, 5000, .62), 55.25, -10); put(sfx, sweep(110, 620, 1.1, 1.5) * env(int(1.1 * SR), .7, .05), 55.15, -20)
SH[0] = False      # ---- new scene : wave back, jump, rope too short
[put(sfx, bark(f_), t_, -17, .3) for f_, t_ in ((600, 49.95), (640, 50.15))]; [put(sfx, pop(420 + 70 * i), 49.3 + .39 * i, -21, -.2) for i in range(4)]; put(sfx, whoosh(.5, 300, 2500), 50.4, -16); [put(sfx, filt(noise(.09), 900, 5200) * env(int(.09 * SR), .01, .06), 50.62 + .13 * i, -20) for i in range(4)]
put(sfx, boom(.7, 120), 51.12, -11); put(sfx, whoosh(1.5, 220, 3600, .3), 50.95, -10); put(sfx, sweep(260, 900, 1.3) * env(int(1.3 * SR), .2, .4), 51.15, -25); wd = filt(noise(3.6), 250, 1400) * env(int(3.6 * SR), .5, 1.2); put(sfx, wd, 51.1, -24); put(sfx, whoosh(.6, 300, 3800, .7), 52.45, -12)
def twang(f, d): t = T(d); return np.tanh(1.5 * sum(np.sin(2 * pi * np.cumsum(f * k * (1 + .5 * np.exp(-t * 14) + .035 * np.sin(2 * pi * 8 * t) * np.exp(-t * 2))) / SR) * np.exp(-t * (2.6 + k)) / k for k in range(1, 9))) * env(len(t), .002, .1)
put(sfx, twang(98, 1.5), 53.0, -9, .3); put(sfx, boom(.9, 85), 53.0, -9); put(sfx, filt(noise(.12), 700, 6000) * np.exp(-T(.12) * 40), 53.0, -13); put(sfx, creak(.8, 110), 53.5, -20, .3); put(sfx, creak(.6, 140), 54.45, -20, .3); [put(sfx, celesta(n2f(m)), 53.75 + .27 * i, -21) for i, m in enumerate((78, 74, 71))]
t = T(.5); put(sfx, np.sin(2 * pi * np.cumsum(820 - 500 * t + 40 * np.sin(2 * pi * 7 * t)) / SR) * env(len(t), .05, .25), 54.62, -24, -.3); SH[0] = True
# ------------------------------------------------ my score : reveal -> hearts   (F#m / D world, same key as Arthur's track)
bt = 60 / 94 * 2
pr = [((50, 57, 62, 66, 69), 29.08, 2.75), ((49, 57, 61, 64, 69), 31.75, 2.75), ((47, 54, 59, 62, 66, 74), 34.42, 1.95), ((54, 57, 61, 66, 73), 36.3, 2.05), ((50, 57, 62, 66, 69, 78), 38.2, 2.1), ((47, 54, 62, 66), 40.12, 1.7), ((54, 61, 66, 69), 41.7, 2.9), ((50, 57, 62, 66, 69, 74), 44.45, 2.4), ((52, 59, 64, 68, 71), 46.7, 2.7), ((50, 57, 62, 66, 69, 74), 49.25, 1.3), ((52, 59, 64, 68, 71, 76), 50.56, 1.25), ((54, 61, 66, 70, 73, 78), 51.85, .95), ((47, 54, 59, 62, 66, 74), 55.2, 1.75), ((54, 61, 66, 70, 73, 78), 56.92, 2.1)]
for i, (ch, t0, d) in enumerate(pr):
    big = t0 in (29.08, 34.42, 36.3, 44.45, 56.92, 55.2, 50.56, 51.85, 31.75, 38.2); put(mus, pad(ch, d + .9, 3400 if big else 1700, .18 if i in (0, 2, 13) else .45, .9), t0 - .03, -9 if big else -14); put(mus, strings_low(ch[0] - 12 if ch[0] > 48 else ch[0], d + .3), t0, -13 if big else -18)
    if big:
        for b in range(int(d / (bt / 2))): put(mus, boom(.7, 62 if b % 4 == 0 else 80), t0 + b * bt / 2, -12 if b % 4 == 0 else -18, -.2 + .4 * (b % 2))
    ar = [m + 12 for m in ch[1:]]; st = bt / 4
    for b in range(int(d / st)): m = ar[(b * 2 + b // 3) % len(ar)] + (12 if b % 5 == 4 else 0); put(mus, celesta(n2f(m), 1.4), t0 + b * st, -23 if big else -20, .6 * np.sin(b * 1.7))
def horn(m, d): t = T(d); f = n2f(m); ph = 2 * pi * f * t + .22 * np.sin(2 * pi * 5 * t) * np.clip(t * 2 - .4, 0, 1); s = sum(np.sin(k * ph) * (.72 ** k) for k in range(1, 11)); return filt(s, 100, 2300) * env(len(t), .07, .25)
for m, t0, d in ((69, 29.1, 1.3), (74, 30.4, .65), (78, 31.05, .7), (76, 31.75, 1.35), (73, 33.1, 1.3), (74, 34.42, .95), (78, 35.35, .95), (81, 36.3, 1.3), (80, 37.6, .6), (78, 38.2, 1.9), (69, 44.45, .7), (74, 45.15, .7), (78, 45.85, .85), (80, 46.7, 1.2), (76, 47.9, 1.3), (74, 49.25, .5), (78, 49.8, .6), (76, 50.56, .6), (80, 51.2, .6), (82, 51.85, .9), (78, 55.2, .85), (83, 56.05, .87), (82, 56.92, 1.9)): put(mus, horn(m, d + .1), t0, -14); put(mus, horn(m - 12, d + .1), t0, -19)
sfx, mus = rev(sfx, HALL, .16), rev(mus, HALL, .30)
for q_ in (sfx, mus): m_ = len(q_) - N; q_[:m_] += q_[N:N + m_]      # tails wrap around: seamless loop
sfx, mus = sfx[:N], mus[:N]
# whales get the big hall
v = load('voice.wav'); v = np.pad(v, ((0, max(0, N - len(v))), (0, 0)))[:N]; v = filt(v, 85); v += .22 * filt(v, 3500, 9000)
rms = lambda x: np.sqrt(np.mean(x[np.abs(x).sum(1) > 1e-3] ** 2)); v *= 10 ** (-17 / 20) / rms(v)
_g = np.ones(N)
for a_, b_ in ((8.9, 12.4), (12.45, 15.25), (22.8, 26.2), (26.25, 29.05), (29.05, 34.4), (34.4, 38.15), (38.15, 40.1), (40.1, 41.6), (41.6, 44.5), (44.5, 46.6), (46.6, 49.2), (49.2, 52.55), (52.55, 55.1), (55.2, 58.1), (0, 8.9), (15.25, 22.8), (58.1, 61)):
    q_ = v[int(a_ * SR):int(b_ * SR)]; q_ = q_[np.abs(q_).sum(1) > .01]; _g[int(a_ * SR):int(b_ * SR)] = np.clip(10 ** (-16.5 / 20) / np.sqrt(np.mean(q_ ** 2)), .7, 3.6)
k_ = int(.08 * SR); _g = np.convolve(np.pad(_g, k_, 'edge'), np.ones(2 * k_ + 1) / (2 * k_ + 1), 'valid')[:N]; v *= _g[:, None]
b = load('/home/claude/kx7-studio/assets/bg_music.mp3'); b *= 10 ** (-20.5 / 20) / rms(b); B = np.zeros((N, 2)); a0, a1 = 0, int(25.9 * SR); B[a0:a1] = b[:a1]; k = int(3.2 * SR); lp = filt(B[a1 - k:a1].copy(), None, 380, 4); x = np.linspace(0, 1, k)[:, None]; B[a1 - k:a1] = (B[a1 - k:a1] * (1 - x) + lp * x * 1.6) * (1 - x ** 4)
c0 = int(58.12 * SR); bl = np.where(np.abs(b).sum(1) > 1e-3)[0][-1]; B[c0:] = b[bl - (N - c0):bl] * 1.12
B *= 1.0; e = np.sqrt(np.convolve(v[:, 0] ** 2, np.ones(960) / 960, 'same')); sp = np.convolve((e > .012).astype(float), np.hanning(int(.24 * SR)) / np.hanning(int(.24 * SR)).sum(), 'same')[:, None]
mx = v + B * (1 - .36 * sp) + mus * .62 * (1 - .42 * sp) + sfx * (1 - .22 * sp)
fo = int(.004 * SR); mx[-fo:] *= np.linspace(1, 0, fo)[:, None]; mx /= max(1., np.abs(mx).max() / .98)
import wave
with wave.open('mix_raw.wav', 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mx, -1, 1) * 32767).astype(np.int16).tobytes())
for n, x in (('voice', v), ('bg', B), ('score', mus), ('sfx', sfx)): print(n, round(20 * np.log10(rms(x)), 1), 'peak', round(float(np.abs(x).max()), 2))
S_ = lambda x, a, b: 20 * np.log10(np.sqrt(np.mean(filt(x[int(a * SR):int(b * SR)], 300, 3500) ** 2)) + 1e-9)
sg = sp > .9
for a, b in zip(CUT[:-1], CUT[1:]):
    i = slice(int(a * SR), int(b * SR)); g = sg[i][:, 0]; r = lambda x: 20 * np.log10(np.sqrt(np.mean(filt(x, 300, 3500)[i][g] ** 2)) + 1e-9)
    print(a, 'voice', round(r(v), 1), 'rest', round(r(mx - v), 1))
