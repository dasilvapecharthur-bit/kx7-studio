import sys, subprocess, numpy as np, json
sys.path.insert(0, '/home/claude/ep12')
from cshots import frame, DUR, SHOTS
FPS = 30; N = int(DUR * FPS) + 1
p = subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r',str(FPS),'-i','-',
     '-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','video_raw.mp4'], stdin=subprocess.PIPE)
err = 0
for f in range(N):
    try: im = frame(f / FPS)
    except Exception as e: print('ERR', f, e, flush=True); err += 1; im = np.zeros((1280,720,3),np.uint8)
    p.stdin.write(np.ascontiguousarray(im).tobytes())
p.stdin.close(); p.wait(); print('frames', N, 'errors', err)
# ---- sfx: whoosh on dissolves, low boom on hard/flash cuts, soft wind bed, clock ticks in s08
SR = 48000; n = int((DUR + 1) * SR); a = np.zeros(n, np.float32); rng = np.random.default_rng(1)
def add(t, x):
    i = int(t * SR); x = x[:max(0, n - i)]; a[i:i + len(x)] += x
def whoosh(L=.5):
    k = np.arange(int(L * SR)) / SR; nz = rng.standard_normal(len(k)).astype(np.float32)
    nz = np.convolve(nz, np.ones(30) / 30, 'same'); env = np.sin(np.pi * k / L) ** 2; return nz * env * .5
def boom(L=1.4):
    k = np.arange(int(L * SR)) / SR; return (np.sin(2 * np.pi * (55 - 20 * k) * k) * np.exp(-k * 3.5) * .9).astype(np.float32)
def tick():
    k = np.arange(int(.03 * SR)) / SR; return (np.sin(2 * np.pi * 2200 * k) * np.exp(-k * 250) * .35).astype(np.float32)
for s in SHOTS[1:]:
    c = s.get('cut', 'dissolve')
    add(max(0, s['t'] - .25), boom() if c in ('hard', 'flash') else whoosh())
s08 = [s['t'] for s in SHOTS if s['id'] in ('s08', 's09')]
t = s08[0]
while t < s08[1] - .3: add(t, tick()); t += 1.0
wind = np.convolve(rng.standard_normal(n).astype(np.float32), np.ones(400) / 400, 'same') * 1.2
a += wind * (.5 + .5 * np.sin(np.arange(n) / SR * .4)) * .25
a = np.clip(a, -1, 1)
import wave
w = wave.open('sfx.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes()); w.close()
print('sfx ok')
