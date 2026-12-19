import numpy as np, subprocess, json, sys
SR = 48000; D = float(sys.argv[1]); MUSIC = sys.argv[2] if len(sys.argv) > 2 else "music.mp3"; MDB = float(sys.argv[3]) if len(sys.argv) > 3 else 30
def load(f, extra=''):
    p = subprocess.run(f'ffmpeg -v error -i {f} {extra} -ac 1 -ar {SR} -f f32le -', shell=True, capture_output=True).stdout
    a = np.frombuffer(p, np.float32).copy(); n = int(D * SR)
    return np.pad(a, (0, max(0, n - len(a))))[:n]
v = load('voice_raw.mp3', '-af "highpass=f=70,acompressor=threshold=-20dB:ratio=3:attack=5:release=120"')
m = load(MUSIC); s = load('sfx.wav')
v /= np.sqrt(np.mean(v[v != 0] ** 2)) * 10 ** (18 / 20)        # voice ~ -18 dBFS rms
m /= np.sqrt(np.mean(m ** 2)) * 10 ** (MDB / 20)                 # music ~ -30 dBFS rms (12 dB under voice)
# duck music under speech
hop = 480; env = np.sqrt(np.convolve(v ** 2, np.ones(hop) / hop, 'same'))
sp = (env > 10 ** (-40 / 20)).astype(np.float32); sp = np.convolve(sp, np.ones(SR // 4) / (SR // 4), 'same')
m *= 1 - .22 * np.clip(sp * 2, 0, 1)
t = np.arange(len(m)) / SR; m *= np.clip((D - t) / 1.8, 0, 1)   # fade out
s *= 10 ** (-14 / 20) / (np.abs(s).max() + 1e-9)
out = v + m + s
out.astype(np.float32).tofile('mix_raw.f32')
