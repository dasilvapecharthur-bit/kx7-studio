"""insert non-voice inserts: s03b (phonk, 3.43 s) before s04, s08b (almost almost, 3.35 s) before s09.
reads timing_raw.json + voice_raw.wav -> timing.json + voice.wav/voice.mp3 with silence inserted."""
import json, subprocess, numpy as np, wave, sys
GAPS = []
T = json.load(open('timing_raw.json'))
sh = T['shots']; words = T['words']
ins = []  # (time in raw, dur, name)
for nxt, nm, d in GAPS: ins.append((sh[nxt] - .12, d, nm))
ins.sort()
def shift(x):
    if x is None: return x
    return x + sum(d for t0, d, _ in ins if x >= t0)
new_sh = {k: shift(v) for k, v in sh.items()}
for t0, d, nm in ins: new_sh[nm] = shift(t0) - d
for w in words:
    for k in ('t0', 't1'):
        if k in w: w[k] = shift(w[k])
T['shots'] = new_sh; T['dur'] = T['dur'] + sum(d for _, d, _ in ins); T['inserts'] = {nm: [shift(t0) - d, d] for t0, d, nm in ins}
json.dump(T, open('timing.json', 'w'), indent=1)
if len(sys.argv) > 1 and sys.argv[1] == 'audio':
    for src, dst, sr in (('voice_raw.mp3', 'voice.mp3', 44100), ('voice_raw.wav', 'voice.wav', 16000)):
        pcm = subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-ac', '1', '-ar', str(sr), '-f', 's16le', '-'], capture_output=True).stdout
        a = np.frombuffer(pcm, np.int16)
        parts = []; last = 0
        for t0, d, _ in ins:
            i = int(t0 * sr); parts += [a[last:i], np.zeros(int(d * sr), np.int16)]; last = i
        parts.append(a[last:]); b = np.concatenate(parts)
        tmp = dst + '.tmp.wav'
        with wave.open(tmp, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(b.tobytes())
        if dst.endswith('mp3'): subprocess.run(f'ffmpeg -v error -y -i {tmp} -b:a 192k {dst}', shell=True, check=True)
        else: subprocess.run(f'mv {tmp} {dst}', shell=True, check=True)
print('dur', T['dur'], {k: round(v, 2) for k, v in sorted(new_sh.items(), key=lambda x: x[1])})
