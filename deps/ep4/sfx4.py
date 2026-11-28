"""SFX track for episode 4 (wanted stars)."""
import sys
sys.path.insert(0, '/home/claude/ep3'); sys.path.insert(0, '/home/claude/ep4')
import numpy as np, wave, math
from sfx import *            # synth helpers from ep3
from ep4shots import SHT, DUR, TRANS, wt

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

if __name__ == '__main__':
    N = int((DUR + 1) * SR); trk = np.zeros(N)
    def put(t, x, g=1.0):
        i = int(max(0, t) * SR); j = min(N, i + len(x)); trk[i:j] += x[:j - i] * g
    S = lambda n: SHT[n]
    def W(n, w): return S(n) + wt(n, w)
    for n, tr in TRANS.items():
        t = S(n)
        if tr in ('whip', 'whipL'): put(t - .12, whoosh(.3), .45)
        elif tr == 'zoom': put(t - .02, punch(), .35)
    # star pops & events (v2)
    put(W('s01', 'star'), star_ding(), .6); put(W('s01', 'bad') - .1, boing(), .3)
    put(S('s02') + .3, siren(1.2), .2)
    for k in range(4): put(S('s03') + .25 * (k + 1), star_ding(), .4)
    put(S('s03'), heli(2.2), .5)
    put(S('s05'), star_ding(), .5); put(S('s05') + .18, star_ding(), .5)
    put(S('s06'), siren(1.1), .35)
    for j in range(3): put(W('s07', 'three') + j * .15, star_ding(), .45)
    put(W('s07', 'flower') - .2, squish(), .5)
    put(W('s10', 'zero'), ding(), .4)
    put(S('s12'), cheer_noise(2.5), .15)
    put(S('s15'), sting(), .3)
    put(W('s16', 'scared') - .05, boing(), .45)
    put(W('s17', 'zero'), cheer_noise(1.5), .25)
    for j in range(4): put(W('s19', 'four') + j * .12, star_ding(), .4)
    put(S('s20') + .05, bloop(), .5)
    put(S('s21'), cricket(S('s29') - S('s21')), .25)
    put(W('s23', 'window'), squish(), .3)
    put(W('s24', 'forty'), ding(), .4)
    put(W('s25', 'zero'), sting(), .35)
    put(W('s26', 'zero'), ding(), .3); put(W('s27', 'zero'), ding(), .3)
    put(S('s28'), punch(), .4)
    put(W('s29', 'golden') - .2, shimmer(), .5)
    for k in range(5): put(S('s30') + .4 + k * .5, star_ding(), .25)
    put(S('s31'), cheer_noise(1.5), .15)
    put(W('s32', 'plan'), ding(), .45)
    put(S('s33'), cheer_noise(S('s38') - S('s33')), .12)
    put(W('s37', 'illegal'), sting(), .4)
    put(S('s38'), ticks(S('s39') - S('s38')), .35)
    put(W('s39', 'one'), star_ding(), .7); put(W('s39', 'first'), shimmer(), .5)
    put(S('s40'), cheer_noise(1.0), .3)
    put(W('s41', 'two'), star_ding(), .55); put(W('s41', 'three'), star_ding(), .55); put(W('s41', 'sirens'), siren(S('s45') - W('s41', 'sirens')), .35)
    put(W('s42', 'four'), star_ding(), .55); put(W('s42', 'helicopters'), heli(S('s45') - W('s42', 'helicopters')), .45)
    put(S('s43'), whoosh(.3), .5)
    put(W('s44', 'golden') - .1, shimmer(), .6)
    for k in range(18): put(S('s45') + .2 + k * .17, star_ding(), .18)
    for k in range(20): put(S('s46') + k * .1, star_ding(), .15)
    put(S('s47'), shimmer(), .5); put(S('s47') + .4, shimmer(), .4)
    put(S('s48'), siren(S('s50') - S('s48')), .3)
    put(W('s49', 'bob'), boing(), .35)
    put(W('s50', 'medal'), ding(), .5)
    put(S('s52'), clap(S('s53') - S('s52') + .5), .55)
    put(W('s54', 'golden'), shimmer(), .35)
    put(S('s55') + .1, whoosh(.25), .4)
    for j in range(4): put(W('s56', 'slid') + j * .15, lose_star(), .5)
    put(S('s58') + .05, bloop(), .45)
    put(W('s60', 'run'), sting(), .55)
    trk = trk[:int(DUR * SR) + SR // 2]
    trk = trk / max(1e-6, np.abs(trk).max()) * .85
    pcm = (np.stack([trk, trk], 1) * 32767).astype(np.int16)
    with wave.open('/home/claude/ep4/sfx.wav', 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    print('sfx ok', len(trk) / SR)
