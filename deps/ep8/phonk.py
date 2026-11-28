"""original 3.4 s phonk loop: 140 bpm, cowbell riff, distorted 808, hats -> phonk.wav (44.1k mono)"""
import numpy as np, wave
SR = 44100; BPM = 140; B = 60 / BPM; DUR = 3.43
n = int(SR * DUR); y = np.zeros(n)
def add(sig, t0, g=1.0):
    i = int(t0 * SR); e = min(n, i + len(sig))
    if i < n: y[i:e] += g * sig[:e - i]
def cowbell(f, d=.22):
    t = np.arange(int(d * SR)) / SR
    s = np.sign(np.sin(2 * np.pi * f * t)) * .5 + np.sign(np.sin(2 * np.pi * f * 1.48 * t)) * .5
    return s * np.exp(-t * 14) * .5
def k808(f0=55, d=.5):
    t = np.arange(int(d * SR)) / SR
    f = f0 + 90 * np.exp(-t * 40)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 4)
    return np.tanh(s * 3.5) * .8
def hat(d=.05):
    t = np.arange(int(d * SR)) / SR
    return np.random.RandomState(1).randn(len(t)) * np.exp(-t * 90) * .25
riff = [(0, 830), (.5, 830), (1, 740), (1.5, 830), (2, 990), (2.5, 830), (3, 740), (3.25, 660), (3.5, 740)]
for bar in range(2):
    o = bar * 4 * B
    for b, f in riff: add(cowbell(f), o + b * B, .55)
    for b in (0, 1.5, 2.5, 3): add(k808(49 if b != 2.5 else 44), o + b * B)
    for h in range(16): add(hat(), o + h * B / 4, .6 if h % 2 else .3)
    add(hat(.12) * 1.5, o + 1 * B, .7); add(hat(.12) * 1.5, o + 3 * B, .7)  # clap-ish
y[-int(.05 * SR):] *= np.linspace(1, 0, int(.05 * SR))
y = y / np.abs(y).max() * .9
with wave.open('phonk.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y * 32767).astype(np.int16).tobytes())
print('ok', DUR)
