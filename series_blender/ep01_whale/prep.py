import numpy as np, subprocess, json, wave, sys
SR = 48000; TEMPO = float(sys.argv[1]); GAP = .34; KEEP = .15
a = np.frombuffer(subprocess.run('ffmpeg -v error -i voice_raw.mp3 -ac 1 -ar 48000 -f f32le -', shell=True, capture_output=True).stdout, np.float32)
hop = 480; env = np.sqrt(np.convolve(a ** 2, np.ones(hop) / hop, 'same'))[::hop]
q = env < 10 ** (-40 / 20); keep = np.ones(len(a), bool); i = 0; n = len(q)
while i < n:
    if q[i]:
        j = i
        while j < n and q[j]: j += 1
        if (j - i) * .01 > GAP: keep[int((i * .01 + KEEP) * SR):int((j * .01 - KEEP) * SR)] = False
        i = j
    else: i += 1
lead = np.argmax(np.abs(a) > .01); keep[:max(0, lead - int(.03 * SR))] = False
cum = np.cumsum(keep) / SR  # original sample -> new seconds (before tempo)
b = a[keep]
with wave.open('tight.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(b, -1, 1) * 32767).astype(np.int16).tobytes())
subprocess.run(f'ffmpeg -v error -y -i tight.wav -af atempo={TEMPO} voice.wav', shell=True, check=True)
words = json.load(open('words.json'))
for x in words:
    for k in ('start', 'end'):
        idx = min(len(cum) - 1, int(x[k] * SR)); x[k] = float(cum[idx]) / TEMPO
json.dump(words, open('words_t.json', 'w'))
print('dur', len(b) / SR / TEMPO)
