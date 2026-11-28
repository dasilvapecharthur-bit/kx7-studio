"""SFX track for episode 4 (wanted stars)."""
import sys
sys.path.insert(0, '/home/claude/ep3'); sys.path.insert(0, '/home/claude/c2e1')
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
    tw = json.load(open('/home/claude/c2e1/title_words.json')) if os.path.exists('/home/claude/c2e1/title_words.json') else [.05, .35, .75, 1.3]
    if isinstance(tw, dict): tw = tw.get('TITLE_T', tw.get('times', list(tw.values())[0]))
    put(0, riser(max(.1, tw[0])), .4)
    for i, t0 in enumerate(tw):
        put(t0 - .01, sub_boom(.9 if i < len(tw) - 1 else 1.6), 1.0); put(t0, punch(), .9); put(t0 - .08, whoosh(.18), .35)
    put(tw[-1] + .02, shimmer(), .3)
    pops = [('s01', .2), ('s02', .15), ('s04', .1), ('s05', .1), ('s06', .05), ('s07', .05), ('s08', .05), ('s11', .05), ('s13', .05), ('s15', .1), ('s16', 0), ('s12', 0)]
    for n, d in pops: put(S(n) + d, pop(), .5)
    put(W('s01', 'flopped', 4.3), sting(), .5); put(W('s01', 'flopped', 4.3), sub_boom(.6), .5)
    for w in ('chad', 'steve', 'jawed'): put(W('s02', w), bloop(), .45)
    put(W('s03', 'diet', 2.0), pop(), .5)
    put(W('s04', 'upload', 2.5), ding(), .4)
    for w in ('romantic', 'ambitious'): put(W('s05', w), chime(), .35)
    put(W('s05', 'empty', 3.3), lose_star(), .6)
    put(W('s06', 'offered', 1.5), kaching(), .4)
    put(S('s07'), cricket(2.6), .5); put(W('s07', 'ouch', 2.2), bonk(), .6)
    put(W('s08', 'dropped', .6), glitch_s(.3), .5); put(W('s08', 'rule', 2.4), ding(), .45)
    put(S('s09'), birds(S('s11') - S('s09')), .4); put(W('s09', 'points', 2.2), beep(1400, .1), .4)
    put(W('s10', 'nineteen', 3.0), tick(), .4); put(W('s10', 'history', 4.8), bigbell(), .35)
    put(W('s11', 'editing', 1.6), buzz(.2), .3); put(W('s11', 'thumbnail', 2.4), buzz(.2), .3)
    for w in ('cats', 'fails', 'birthday'): put(W('s12', w) - .1, pop(), .55)
    put(W('s12', 'cats'), boing(), .3)
    for k in range(12): put(S('s13') + k * .2, tick(), .25)
    put(W('s13', 'million', 2.4), kaching(), .5); put(W('s13', 'million', 2.4), cheer_noise(2.0), .35)
    for k in range(3): put(W('s14', 'knocked', 1.0) + .18 * k, bonk(), .55)
    put(W('s14', 'door', 1.6) + .3, creak(), .4)
    put(W('s14', 'billion', 3.9), kaching(), .6); put(W('s14', 'billion', 3.9), sub_boom(.8), .6)
    put(W('s15', 'profit', 2.5), lose_star(), .5)
    put(W('s17', 'elephant', 2.6), boing(), .4); put(W('s17', 'what', 3.4), pop(), .5)
    trk = trk[:int(DUR * SR) + SR // 2]
    trk = trk / max(1e-6, np.abs(trk).max()) * .85
    pcm = (np.stack([trk, trk], 1) * 32767).astype(np.int16)
    with wave.open('/home/claude/c2e1/sfx.wav', 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    print('sfx ok', len(trk) / SR)
