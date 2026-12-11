"""raw.mp3 -> trim long silences -> atempo -> voice.mp3 (+1 s tail) and voice.wav (16 kHz mono)."""
import subprocess, sys, numpy as np, wave
TEMPO = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0
SR = 44100
pcm = subprocess.run(['ffmpeg', '-v', 'error', '-i', 'raw.mp3', '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True).stdout
a = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
hop = int(.01 * SR)
env = np.sqrt(np.convolve(a ** 2, np.ones(hop) / hop, 'same'))[::hop]
quiet = env < 10 ** (-38 / 20)
keep = np.ones(len(a), bool)
i = 0; n = len(quiet)
while i < n:
    if quiet[i]:
        j = i
        while j < n and quiet[j]: j += 1
        if (j - i) * .01 > .4:
            # keep .175 s on each side
            s0 = (i + 18) * hop; s1 = (j - 17) * hop
            keep[s0:s1] = False
        i = j
    else: i += 1
b = a[keep]
# remove leading silence beyond .05 s
lead = np.argmax(np.abs(b) > .01); b = b[max(0, lead - int(.05 * SR)):]
with wave.open('tight.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((b * 32767).astype(np.int16).tobytes())
subprocess.run(f'ffmpeg -v error -y -i tight.wav -af "rubberband=tempo={TEMPO}:pitch=1.12,apad=pad_dur=1.0" -ar 44100 -b:a 192k voice.mp3', shell=True, check=True)
subprocess.run('ffmpeg -v error -y -i voice.mp3 -ac 1 -ar 16000 voice.wav', shell=True, check=True)
d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', 'voice.wav'], capture_output=True, text=True).stdout)
print('raw', len(a) / SR, 'tight', len(b) / SR, 'final', d, 'w/s', 285 / (d - 1))
