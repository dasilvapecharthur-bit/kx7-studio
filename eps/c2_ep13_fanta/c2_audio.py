"""c2_audio.py — compte 2 step 4 in ONE command (v4, 30/11 night).
Run inside the episode work dir that holds script.py, raw.mp3 (narration) and title_raw.mp3 (announcer):
    python3 c2_audio.py "HOW WAS X CREATED" [tempo=1.08]      (the title words, as spoken)
Does: prep_voice (tempo) -> align5 -> trim title -> TITLE FX (Arthur: "plus fort, plus entraînant, qui casse les codes")
-> voice.mp3/voice.wav = title + 0.17 s + narration -> timing.json shifted (+ 'title', shots['s00']=0)
-> title_words.json (word onsets found automatically from energy dips; check them by ear/eye if a word looks off).
Title FX = hard compression + presence/bass boost + light drive + short stadium slap echo, ~+5 dB louder than the narration.
"""
import json, subprocess, sys, os
import numpy as np
TW = sys.argv[1].replace('?', '').replace('!', '').split(); NW = len(TW)
TEMPO = sys.argv[2] if len(sys.argv) > 2 else '1.08'
HERE = os.path.dirname(os.path.abspath(__file__))
def run(c): subprocess.run(c, shell=True, check=True)
def dur(f): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)
if os.environ.get('NOTITLE'):   # v5 (05/12): no announcer, narration only, starts at t=0
    run(f'python3 prep_voice.py {TEMPO}')
    run('python3 align5.py > align.log')
    run("ffmpeg -v error -y -i voice.mp3 -af loudnorm=I=-16:TP=-1.5:LRA=9 -ar 44100 -ac 1 voice_full.wav")
    run("mv voice.mp3 narr_voice.mp3; mv voice.wav narr_voice.wav; ffmpeg -v error -y -i voice_full.wav -b:a 192k voice.mp3; ffmpeg -v error -y -i voice_full.wav -ar 16000 -ac 1 voice.wav")
    d = json.load(open('timing.json')); d['dur'] = dur('voice.mp3'); d['title'] = 0.0
    json.dump(d, open('timing.json', 'w')); json.dump([0.0], open('title_words.json', 'w'))
    print('NOTITLE dur', round(d['dur'], 2)); print({k: round(v, 2) for k, v in sorted(d['shots'].items(), key=lambda kv: kv[1])})
    sys.exit(0)
run(f'python3 prep_voice.py {TEMPO}')
run('python3 align5.py > align.log')
run("ffmpeg -v error -y -i title_raw.mp3 -af \"silenceremove=start_periods=1:start_threshold=-40dB,areverse,silenceremove=start_periods=1:start_threshold=-40dB,areverse\" -ar 44100 -ac 1 title_dry.wav")
FX = ("highpass=f=70,acompressor=threshold=-24dB:ratio=8:attack=2:release=90:makeup=8,"
      "equalizer=f=110:t=q:w=1.1:g=4,equalizer=f=2800:t=q:w=1.2:g=5,equalizer=f=7000:t=q:w=1:g=2,"
      "asoftclip=type=tanh:threshold=0.7,aecho=0.85:0.55:55|110:0.22|0.12,loudnorm=I=-13:TP=-1:LRA=5,alimiter=limit=0.95:level=0")
run(f"ffmpeg -v error -y -i title_dry.wav -af \"{FX}\" -ar 44100 -ac 1 title.wav")
tl = dur('title.wav'); sh = round(tl + .17, 4)
run("ffmpeg -v error -y -i title.wav -i voice.mp3 -filter_complex \"[0:a]aresample=44100,volume=1.0,apad=pad_dur=0.17[a];[1:a]aresample=44100,loudnorm=I=-19:TP=-1.5:LRA=9[b];[a][b]concat=n=2:v=0:a=1\" -ac 1 voice_full.wav")
run("mv voice.mp3 narr_voice.mp3; mv voice.wav narr_voice.wav; ffmpeg -v error -y -i voice_full.wav -b:a 192k voice.mp3; ffmpeg -v error -y -i voice_full.wav -ar 16000 -ac 1 voice.wav")
d = json.load(open('timing.json'))
for w in d['words']:
    if w['t0'] is not None: w['t0'] += sh; w['t1'] += sh
d['shots'] = {k: v + sh for k, v in d['shots'].items()}; d['shots']['s00'] = 0.0
d['dur'] = dur('voice.mp3'); d['title'] = sh
json.dump(d, open('timing.json', 'w'))
# title word onsets: voiced start + the NW-1 deepest energy dips (min spacing .14 s), in the dry take
pcm = subprocess.run(['ffmpeg', '-v', 'error', '-i', 'title_dry.wav', '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True).stdout
x = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
hop = 160; e = np.array([np.sqrt((x[i:i + 320] ** 2).mean()) for i in range(0, len(x) - 320, hop)])
db = 20 * np.log10(e + 1e-6); db = np.convolve(db, np.ones(3) / 3, 'same')
v = np.where(db > db.max() - 22)[0]; a0, a1 = v[0], v[-1]
# proportional split of the voiced span by word weight (letters), each boundary snapped to the deepest dip within +-.12 s
wts = [max(len(w), 2) + 1 for w in TW]; wts[-1] *= 2; tot = sum(wts); on = [int(a0)]; acc = 0   # shouted last word is stretched
for w in wts[:-1]:
    acc += w; b = int(a0 + (a1 - a0) * acc / tot)
    lo, hi = max(on[-1] + 10, b - 12), min(a1 - 5, b + 12)
    on.append(int(lo + np.argmin(db[lo:hi + 1])) + 1 if hi > lo else b)
on = [round(float(i) * .01, 2) for i in on]
json.dump(on, open('title_words.json', 'w'))
print('title', round(tl, 2), 'shift', sh, 'dur', round(d['dur'], 2), 'title words', on)
print({k: round(v, 2) for k, v in sorted(d['shots'].items(), key=lambda kv: kv[1])})
