"""SFX track for episode 4 (wanted stars)."""
import sys
sys.path.insert(0, '/home/claude/ep3'); sys.path.insert(0, '/home/claude/ep8')
import numpy as np, wave, math
from sfx import *            # synth helpers from ep3
from ep5shots import SHT, DUR, TRANS, wt, words_in, T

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

if __name__ == '__main__':
    N = int((DUR + 1) * SR); trk = np.zeros(N)
    def put(t, x, g=1.0):
        i = int(max(0, t) * SR); j = min(N, i + len(x)); trk[i:j] += x[:j - i] * g
    S = lambda n: SHT[n]
    def W(n, w, d=None):
        try: return S(n) + wt(n, w)
        except KeyError: return S(n) + (d if d is not None else .2)
    for n, tr in TRANS.items():
        t = S(n)
        if tr in ('whip', 'whipL'): put(t - .12, whoosh(.3), .45)
        elif tr == 'zoom': put(t - .02, punch(), .35)
    put(S('s01') + .05, pop(), .5); put(W('s01', 'hundred'), ding(), .45)
    put(W('s02', 'more'), lose_star(), .6); put(W('s02', 'gone'), sting(), .35)
    for k in range(int((S('s04') - S('s03')) / .12)): put(S('s03') + k * .12, tick(), .18)
    put(W('s03', 'eight'), bell(), .3) if 'bell' in globals() else None
    put(S('s04') + .1, boing(), .35)
    put(W('s05', 'bread'), ding(), .5)
    put(W('s06', 'forty'), shimmer(), .45)
    put(S('s07') + .1, pop(), .4)
    for k in range(int((S('s09') - S('s08')) / .1)): put(S('s08') + k * .1, tick(), .15)
    for k in range(int((S('s10') - S('s09')) / .09)): put(S('s09') + k * .09, tick(), .12)
    put(S('s10') - .4, scratch(), .4)
    put(S('s10') + .05, bloop(), .45)
    put(W('s12', 'counter') + .5, star_ding(), .6); put(W('s12', 'counter') + .5, shimmer(), .4)
    put(W('s13', 'sunday', .1), bell(), .3) if 'bell' in globals() else None
    put(S('s14') + .1, kaching(), .5)
    put(W('s15', 'no'), boing(), .45)
    put(S('s16') + .05, bell(), .4) if 'bell' in globals() else None
    put(S('s16'), cricket(S('s18') - S('s16')), .2)
    put(W('s17', 'zero'), lose_star(), .5)
    put(W('s18', 'quiet'), shimmer(), .4)
    put(W('s19', 'zero', .6), squish(), .45); put(W('s19', 'plan', .2), ding(), .4)
    put(W('s20', 'broke', .4), crash(), .55)
    for n in ('s20', 's21', 's22'): put(W(n, 'silence'), cricket(.8), .35)
    put(S('s21') + .1, cheer_noise(1.0), .15)
    put(S('s23'), cricket(S('s26') - S('s23')), .18); put(S('s23') + .05, bell(), .35) if 'bell' in globals() else None
    put(W('s24', 'anyone'), gavel_s(), .4)
    put(S('s25') + .05, whoosh(.25), .35)
    for x in words_in('s26', 's28'): put(x, tick(), .22)
    put(W('s26', 'pancakes', 0), pop(), .45)
    put(W('s28', 'ninety'), tick(), .5); put(W('s28', 'ninety', 0) + 0, star_ding(), .25)
    put(T('s29', 'say') if True else 0, lose_star(), .7)
    put(S('s30'), cricket(S('s31') - S('s30')), .5)
    put(W('s31', 'raised', .3), whoosh(.3), .4)
    put(W('s32', 'no', 1.0) - .05, sting(), .5)
    put(S('s33') + .25, star_ding(), .55)
    put(S('s34'), shimmer(), .3)
    put(W('s35', 'fainted', 1.0), boing(), .5); put(S('s35'), cheer_noise(S('s36') - S('s35')), .3)
    put(S('s36') + .1, star_ding(), .35)
    put(S('s37') + .1, bloop(), .4)
    put(W('s38', 'listen', 2.0), sting(), .55)
    trk = trk[:int(DUR * SR) + SR // 2]
    trk = trk / max(1e-6, np.abs(trk).max()) * .85
    pcm = (np.stack([trk, trk], 1) * 32767).astype(np.int16)
    with wave.open('/home/claude/ep8/sfx.wav', 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    print('sfx ok', len(trk) / SR)
