"""SFX track for Origin Story ep3 (Coca-Cola): fizz, kettle bubbling, ka-ching, phones, crowd, cheers. Every event wrapped (never throws)."""
import sys
sys.path.insert(0, '/home/claude/ep3'); sys.path.insert(0, '/home/claude/c2e03')
import numpy as np, wave, math
from sfx import *            # synth helpers from ep3
from cshots import SHT, DUR, TRANS, wt, T, Wd

def star_ding():
    n = int(.5 * SR); t = np.arange(n) / SR
    x = np.sin(2 * np.pi * 1760 * t) + .6 * np.sin(2 * np.pi * 2637 * t) + .3 * np.sin(2 * np.pi * 3520 * t)
    return x * np.exp(-t * 7) * .5 + np.pad(pop(), (0, n - int(.1 * SR))) * .3

def siren(dur=2.0):
    n = int(dur * SR); t = np.arange(n) / SR
    f = 700 + 350 * (np.sin(2 * np.pi * 1.6 * t) > 0)
    x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * .25 + np.sin(2 * np.pi * np.cumsum(f) / SR) * .5
    return lp(x, 3000) * np.minimum(1, t / .1) * np.minimum(1, (dur - t) / .2) * .5

def heli(dur=2.0):
    n = int(dur * SR); t = np.arange(n) / SR
    th = (np.sin(2 * np.pi * 13 * t) > .6).astype(float)
    x = lp(rng.standard_normal(n), 300) * 5 * lp(th, 60) * 3 + lp(rng.standard_normal(n), 900) * .3
    return x * np.minimum(1, t / .3) * np.minimum(1, (dur - t) / .3) * .5

def engine(dur=1.0, f0=60, f1=180):
    n = int(dur * SR); t = np.arange(n) / SR
    f = f0 + (f1 - f0) * (t / dur) ** .6
    x = sum(np.sin(2 * np.pi * np.cumsum(f * k) / SR) / k for k in (1, 2, 3, 4))
    x = x * (1 + .3 * np.sin(2 * np.pi * np.cumsum(f / 2) / SR))
    return lp(x, 1500) * np.minimum(1, t / .05) * np.minimum(1, (dur - t) / .1) * .45

def screech(dur=.7):
    n = int(dur * SR); t = np.arange(n) / SR
    x = svf_bp(rng.standard_normal(n), 2600 + 600 * np.sin(2 * np.pi * 7 * t), 6) * 1.5 + np.sin(2 * np.pi * np.cumsum(2400 + 300 * np.sin(2 * np.pi * 9 * t)) / SR) * .3
    return x * np.minimum(1, t / .02) * np.exp(-np.maximum(0, t - dur + .25) * 10) * .6

def crash():
    n = int(.6 * SR); t = np.arange(n) / SR
    p = punch(); x = hp(rng.standard_normal(n), 1500) * np.exp(-t * 7) * .7
    x[:len(p)] += p[:n]
    return x

def splash_s():
    n = int(.9 * SR); t = np.arange(n) / SR
    return bp(rng.standard_normal(n), 500, 5000) * np.exp(-t * 4) * np.minimum(1, t / .02) * .7

def kaching():
    n = int(.8 * SR); t = np.arange(n) / SR
    bellx = (np.sin(2 * np.pi * 2093 * t) + np.sin(2 * np.pi * 2637 * t)) * np.exp(-t * 5) * .4
    clk = np.zeros(n); k = int(.03 * SR); clk[:k] = hp(rng.standard_normal(k), 3000) * np.exp(-np.arange(k) / SR * 200)
    return bellx + clk

def lose_star():
    n = int(.25 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * np.cumsum(1400 - 3000 * t) / SR) * np.exp(-t * 10) * .4

def clap(dur=2.0):
    n = int(dur * SR); out = np.zeros(n)
    k = int(.02 * SR); r = np.random.default_rng(9)
    for i in range(int(dur * 60)):
        p = r.integers(0, n - k)
        out[p:p + k] += hp(r.standard_normal(k), 1200) * np.exp(-np.arange(k) / SR * 250) * r.uniform(.3, 1)
    return out * np.minimum(1, np.arange(n) / SR / .2) * np.minimum(1, (dur - np.arange(n) / SR) / .5) * .35


def tick():
    n = int(.05 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * 2200 * t) * np.exp(-t * 90) * .5

def gavel_s():
    n = int(.4 * SR); t = np.arange(n) / SR
    return (lp(rng.standard_normal(n), 900) * 3 + np.sin(2 * np.pi * 140 * t)) * np.exp(-t * 18) * .6


def blip(f=880, d=.08):
    n = int(d * SR); t = np.arange(n) / SR
    return np.sign(np.sin(2 * np.pi * f * t)) * np.exp(-t * 25) * .3
def game_beeps(dur):
    n = int(dur * SR); out = np.zeros(n); r = np.random.default_rng(3)
    for k in range(int(dur * 6)):
        b = blip(r.choice([440, 660, 880, 990]), .06); i = int(k / 6 * SR); out[i:i + len(b)] += b[:max(0, n - i)]
    return out
def power_down():
    n = int(1.6 * SR); t = np.arange(n) / SR
    f = 180 * np.exp(-t * 2.2) + 30
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 1.2) * .6 + lp(rng.standard_normal(n), 400) * np.exp(-t * 3) * .6
def creak():
    n = int(.8 * SR); t = np.arange(n) / SR
    f = 300 + 200 * np.sin(2 * np.pi * 3 * t)
    return svf_bp(rng.standard_normal(n), f, 12) * 2 * np.minimum(1, t / .05) * np.exp(-t * 2.5)
def birds(dur):
    n = int(dur * SR); out = np.zeros(n); r = np.random.default_rng(5)
    for k in range(int(dur * 3)):
        m = int(.15 * SR); tt = np.arange(m) / SR; f = r.uniform(2500, 4200)
        b = np.sin(2 * np.pi * np.cumsum(f + 900 * np.sin(2 * np.pi * 18 * tt)) / SR) * np.exp(-tt * 18) * .25
        i = int(r.uniform(0, dur - .2) * SR); out[i:i + m] += b
    return out


def tick_s():
    n = int(.06 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * 1800 * t) * np.exp(-t * 80) * .5
def bigbell():
    n = int(2.0 * SR); t = np.arange(n) / SR
    x = sum(np.sin(2 * np.pi * f * t) * a for f, a in ((523, 1), (1046, .5), (1568, .3), (2093, .2)))
    return x * np.exp(-t * 1.6) * .5
def loadwav(p, gain=1.0):
    import subprocess
    pcm = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True).stdout
    return np.frombuffer(pcm, np.int16).astype(np.float64) / 32768 * gain
def bonk():
    n = int(.35 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * (320 * np.exp(-t * 6) + 90) * t) * np.exp(-t * 10) * .8
def click_s():
    n = int(.08 * SR); t = np.arange(n) / SR
    return (np.random.RandomState(4).randn(n) * .6 + np.sin(2 * np.pi * 2400 * t)) * np.exp(-t * 70)
def choir(d=2.2):
    n = int(d * SR); t = np.arange(n) / SR
    x = sum(np.sin(2 * np.pi * f * t + np.sin(2 * np.pi * 5 * t) * .3) for f in (261.6, 329.6, 392.0, 523.3))
    env = np.minimum(1, t / .4) * np.minimum(1, (d - t) / .6)
    return x * env * .18
def lick_s():
    n = int(.12 * SR); t = np.arange(n) / SR
    return np.random.RandomState(7).randn(n) * np.exp(-((t - .05) / .03) ** 2) * .4
def rain_s(d):
    n = int(d * SR); r = np.random.RandomState(3).randn(n)
    r = np.convolve(r, np.ones(6) / 6, 'same'); return r * .12
def loadwav(p, gain=1.0):
    import subprocess
    pcm = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True).stdout
    return np.frombuffer(pcm, np.int16).astype(np.float64) / 32768 * gain
def tone(f, d, dec=6.0, g=.5):
    n = int(d * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * f * t) * np.exp(-t * dec) * g
def sub_boom(d=1.2):
    n = int(d * SR); t = np.arange(n) / SR
    return np.tanh(np.sin(2 * np.pi * (35 + 60 * np.exp(-t * 8)) * t) * 3) * np.exp(-t * 2.5) * .9
def riser(d=.5):
    n = int(d * SR); t = np.arange(n) / SR
    return np.random.RandomState(2).randn(n) * (t / d) ** 2 * .35
def chime(f=1320): return tone(f, .6, 5, .3) + tone(f * 1.5, .6, 6, .2)
def glitch_s(d=.3):
    n = int(d * SR); r = np.random.RandomState(9).randn(n)
    return np.sign(r) * (np.abs(r) > 1.2) * .4 * np.repeat(np.random.RandomState(3).rand(n // 400 + 1) > .5, 400)[:n]
def buzz(d=.35):
    n = int(d * SR); t = np.arange(n) / SR
    return np.sign(np.sin(2 * np.pi * 110 * t)) * .35 * np.exp(-t * 2)
def beep(f=1000, d=.12): return tone(f, d, 1, .35)
def rain_s(d):
    n = int(d * SR); r = np.random.RandomState(3).randn(n); r = np.convolve(r, np.ones(6) / 6, 'same'); return r * .12
def hum(d):
    n = int(d * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 55 * t) + .5 * np.sin(2 * np.pi * 110 * t)) * .15
if __name__ == '__main__':
    N = int((DUR + 1) * SR); trk = np.zeros(N)
    def put(t, x, g=1.0):
        i = int(max(0, t) * SR); j = min(N, i + len(x)); trk[i:j] += x[:j - i] * g
    S = lambda n: SHT[n]
    def W(n, w, d=.2): return S(n) + Wd(n, w, d)
    for n, tr in TRANS.items():
        t = S(n)
        if tr in ('whip', 'whipL'): put(t - .12, whoosh(.3), .4)
        else: put(t - .02, punch(), .3)
    # TITLE: whoosh + bass hit + zoom
    import json, os
    tw = json.load(open('/home/claude/c2e03/title_words.json')) if os.path.exists('/home/claude/c2e03/title_words.json') else [.05, .35, .75, 1.3]
    if isinstance(tw, dict): tw = tw.get('TITLE_T', tw.get('times', list(tw.values())[0]))
    put(0, riser(max(.1, tw[0])), .4)
    for i, t0 in enumerate(tw):
        put(t0 - .01, sub_boom(.9 if i < len(tw) - 1 else 1.6), 1.0); put(t0, punch(), .9); put(t0 - .08, whoosh(.18), .35)
    put(tw[-1] + .02, shimmer(), .3)
    def safe(fn, *a, **k):
        try: fn(*a, **k)
        except Exception as e: print('sfx skip', e)
    def P(t_fn, x_fn, g=1.0):
        try: put(t_fn() if callable(t_fn) else t_fn, x_fn() if callable(x_fn) else x_fn, g)
        except Exception as e: print('sfx skip', e)
    def fizz(d=1.2):
        n = int(d * SR); r = np.random.RandomState(7).randn(n)
        hp = r - np.convolve(r, np.ones(4) / 4, 'same')
        crk = (np.random.RandomState(8).rand(n) > .996) * np.random.RandomState(9).randn(n) * 3
        env = np.minimum(1, np.arange(n) / (.05 * SR)) * np.exp(-np.arange(n) / (d * SR * .6))
        return (hp * .25 + crk * .3) * env
    def bubble(d=2.0):
        out = np.zeros(int(d * SR)); rs = np.random.RandomState(11)
        for k in range(int(d * 9)):
            i = int(rs.uniform(0, d - .1) * SR); f = rs.uniform(200, 520); m = int(.07 * SR); tt = np.arange(m) / SR
            out[i:i + m] += np.sin(2 * np.pi * (f + 2500 * tt) * tt) * np.exp(-tt * 45) * .35
        return out
    def ring(d=1.0):
        n = int(d * SR); tt = np.arange(n) / SR
        on = ((tt * 12).astype(int) % 2 == 0) * (tt % .5 < .38)
        return (np.sin(2 * np.pi * 1200 * tt) + .6 * np.sin(2 * np.pi * 1520 * tt)) * on * .25
    def murmur(d=2.5):
        n = int(d * SR); r = np.random.RandomState(5).randn(n)
        lp = np.convolve(r, np.ones(40) / 40, 'same'); tt = np.arange(n) / SR
        env = (.6 + .4 * np.sin(2 * np.pi * 3.1 * tt) * np.sin(2 * np.pi * 1.7 * tt)) * np.minimum(1, tt / .3) * np.minimum(1, (d - tt) / .3)
        return lp * env * 4.0
    pops = [('s01', .3), ('s02', .1), ('s03', .1), ('s04', .1), ('s05', .1), ('s06', .05), ('s07', .05), ('s08', .05), ('s09', .1), ('s10', .05), ('s11', .05), ('s12', .05), ('s13', .05), ('s14', .05), ('s15', .1), ('s16', .05), ('s17', .1)]
    for n, d in pops: P(lambda: S(n) + d, pop, .5)
    P(lambda: S('s01') + .2, lambda: fizz(1.5), .5)
    P(lambda: W('s01', 'medicine', 2.5), chime, .35)
    for k in range(9): P(lambda: W('s01', 'nine', 4.9) - .2 + k * .12, tick, .3)
    P(lambda: W('s02', 'pharmacist', 2.3), bloop, .45)
    P(lambda: W('s02', 'mixes', 4.0) - .2, lambda: bubble(2.2), .6)
    P(lambda: W('s03', 'headaches', 1.8), bonk, .5)
    for w in ('sugar', 'kola', 'secret'): P(lambda: W('s03', w) - .05, pop, .5)
    P(lambda: W('s03', 'sugar', 2.6), lambda: bubble(2.5), .35)
    P(lambda: W('s04', 'fizzy', 2.7), lambda: fizz(1.4), .8)
    P(lambda: W('s04', 'five', 3.5), kaching, .55)
    P(lambda: W('s05', 'coca-cola', 1.7), shimmer, .35)
    P(lambda: W('s05', 'writes', 2.6), lambda: fizz(1.5) * .3, .4)
    for k in range(9): P(lambda: S('s06') + k * .2, tick, .25)
    P(lambda: W('s06', 'nine', 2.1, ) if False else S('s06') + Wd('s06', 'nine', 2.1, nth=1), lambda: sub_boom(.6), .6)
    P(lambda: W('s06', 'ads', 3.8), lose_star, .45)
    P(lambda: W('s07', 'dollars', 3.5), kaching, .5)
    P(lambda: W('s07', 'dies', 4.4), lambda: sub_boom(1.2), .35)
    P(lambda: W('s08', 'candler', .7), bloop, .45)
    P(lambda: W('s08', 'coupons', 3.2), kaching, .45); P(lambda: W('s08', 'free', 4.1), ding, .4)
    P(lambda: W('s09', 'try', .3), lambda: fizz(1.2), .5)
    P(lambda: W('s09', 'love', 1.4), chime, .4)
    for k in range(10): P(lambda: W('s09', 'soon', 2.1) + k * .14, beep(900 + 60 * k, .06), .3)
    P(lambda: W('s10', 'bottles', 2.2), pop, .5)
    P(lambda: W('s10', 'dollar', 4.4), kaching, .6); P(lambda: W('s10', 'dollar', 4.4), sub_boom(.6), .5)
    P(lambda: W('s11', 'worst', 0), sting, .4)
    for k in range(10): P(lambda: W('s11', 'bottles', 1.9) + k * .17, lambda: tone(1800 + 120 * (k % 3), .08, 30, .3), .4)
    for w in ('shops', 'trains', 'beaches'): P(lambda: W('s11', w) - .05, pop, .55)
    P(lambda: W('s11', 'trains', 4.1), lambda: engine(1.0, 50, 90), .4)
    P(lambda: W('s12', 'secret', .8), chime, .4)
    P(lambda: W('s12', 'locked', 2.0) + .5, gavel_s, .6); P(lambda: W('s12', 'vault', 2.7), lambda: sub_boom(.8), .6)
    P(lambda: W('s13', 'nineteen', 0), riser(.5), .35)
    P(lambda: W('s13', 'new', 3.1), lambda: fizz(1.2), .6); P(lambda: W('s13', 'new', 3.1), cheer_noise(1.2), .25)
    P(lambda: W('s14', 'crazy', .9), sting, .45)
    P(lambda: W('s14', 'calls', 2.0), lambda: ring(1.6), .5)
    P(lambda: W('s14', 'protests', 3.4) - .3, lambda: murmur(2.6), .6)
    P(lambda: W('s14', 'cans', 5.6), pop, .45)
    for k in range(8): P(lambda: S('s15') + k * .14, tick, .25)
    P(lambda: W('s15', 'comes', 2.0), ding, .45)
    P(lambda: W('s15', 'cheers', 3.1) - .1, lambda: cheer_noise(2.2), .6); P(lambda: W('s15', 'cheers', 3.1), clap(1.6), .4)
    P(lambda: W('s16', 'serves', 2.1), lambda: fizz(1.3), .4)
    P(lambda: W('s16', 'billion', 3.2), kaching, .6); P(lambda: W('s16', 'billion', 3.2), lambda: sub_boom(.8), .6)
    P(lambda: W('s17', 'pouring', 5.0) - .3, lambda: fizz(1.4), .6)
    P(lambda: W('s17', 'what', 5.8), pop, .5)
    trk = trk[:int(DUR * SR) + SR // 2]
    trk = trk / max(1e-6, np.abs(trk).max()) * .85
    pcm = (np.stack([trk, trk], 1) * 32767).astype(np.int16)
    with wave.open('/home/claude/c2e03/sfx.wav', 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    print('sfx ok', len(trk) / SR)
