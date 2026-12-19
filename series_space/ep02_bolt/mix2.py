import numpy as np, subprocess, json, wave
from beats import BEATS
DUCK = 2.0
SR = 48000; tl = json.load(open('timeline.json')); D = tl[-1]['end'] + .3; N = int(D * SR)
def load(f, ch=2):
    a = np.frombuffer(subprocess.run(f'ffmpeg -v error -i {f} -ac {ch} -ar {SR} -f f32le -', shell=True, capture_output=True).stdout, np.float32)
    return a.reshape(-1, ch)
def fit(a): return np.pad(a, ((0, max(0, N - len(a))), (0, 0)))[:N]
v = fit(load('voice.wav')); import sys as _s; m = fit(load(_s.argv[1] if len(_s.argv) > 1 else 'music_edit.wav')); MDB = float(_s.argv[2]) if len(_s.argv) > 2 else 24.5
rms = lambda x: np.sqrt(np.mean(x[np.abs(x).sum(1) > 1e-4] ** 2))
v *= 10 ** (-18 / 20) / rms(v); m *= 10 ** (-MDB / 20) / rms(m)
# duck music 4 dB under speech
hop = 480; e = np.sqrt(np.convolve(v[:, 0] ** 2, np.ones(hop) / hop, 'same')); sp = (e > 10 ** (-42 / 20)).astype(np.float32)
sp = np.convolve(sp, np.ones(SR // 5) / (SR // 5), 'same'); m *= (1 - (1 - 10 ** (-DUCK / 20)) * np.clip(sp, 0, 1))[:, None]
s = np.zeros((N, 2), np.float32); S = {k: load(f'sfx/{k}.mp3') for k in ['whoosh', 'impact', 'riser', 'pistol', 'crowd', 'shutter', 'glitch', 'tick']}
import random as _r
def place(k, t, db):
    rg = _r.Random(int(t * 100)); rate = rg.uniform(.92, 1.08); db += rg.uniform(-3, 2)
    src = S[k]; idx = np.arange(0, len(src) - 1, rate); src = np.stack([np.interp(idx, np.arange(len(src)), src[:, c]) for c in range(2)], 1)
    a = src * 10 ** (db / 20) / (np.abs(src).max() + 1e-9); i = int(max(0, t) * SR); n = min(len(a), N - i)
    if n > 0: s[i:i + n] += a[:n]
for i, b in enumerate(BEATS):
    t0 = tl[i]['start']; fx, els = b[6], b[5]
    if i and 'impact' not in fx: place('whoosh', t0 - .12, -15)
    if 'impact' in fx: place('impact', t0, -7)
    if 'pistol' in fx: place('pistol', t0 + .02, -6)
    if 'crowd' in fx or b[1] == 'WORLD RECORD': place('crowd', t0, -12)
    if 'flashes' in els or 'shutter' in fx: place('shutter', t0 + .1, -15)
    if 'glitch' in fx: place('glitch', t0, -13)
    if 'tick' in fx: place('tick', t0, -17)
    if b[1] == '9.69': place('riser', t0 - 2.45, -10)
    if b[1] == '9': place('riser', t0 - 1.6, -8); place('impact', t0, -3)
    if b[1] == 'HAMSTRING': place('crowd', t0, -10)
out = v + m + s
with wave.open('mix_raw.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out / 2, -1, 1) * 32767).astype(np.int16).tobytes())
