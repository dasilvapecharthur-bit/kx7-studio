"""Word-by-word bouncy TikTok captions burned onto a video.
usage: subs.py video.mp4 timing.json voice.wav out.mp4 t_start t_end
"""
import sys, os, json, subprocess, math, re
import numpy as np
from PIL import Image, ImageDraw, ImageFont

vid, tj, wav, out = sys.argv[1:5]
T0, T1 = float(sys.argv[5]), float(sys.argv[6])
_wh = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', vid], capture_output=True, text=True).stdout.strip().split(',')
W, H, FPS = int(_wh[0]), int(_wh[1]), 30
LEAD = .08  # captions land a hair before the sound, so they feel in sync
FONT = '/usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf'
KEY = set(os.environ['SUBS_KEYS'].split(',')) if os.environ.get('SUBS_KEYS') else {'swap', 'boom', 'eyes', 'rule', 'bodies', 'them', 'you', 'pigeon', 'dog', 'king', 'reflection', 'otto', 'nobody'}
COL_KEY = [(255, 221, 64), (120, 235, 110), (255, 120, 170)]

# ---------- word timings, snapped to the real audio ----------
words = json.load(open(tj))['words']
sr = 16000
pcm = subprocess.run(['ffmpeg', '-v', 'error', '-i', wav, '-ac', '1', '-ar', str(sr), '-f', 's16le', '-'],
                     capture_output=True).stdout
a = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
hop = 160  # 10 ms
rms = np.sqrt(np.convolve(a ** 2, np.ones(400) / 400, 'same')[::hop] + 1e-9)
rms_s = np.convolve(rms, np.ones(3) / 3, 'same')

def snap(t, lo, hi):
    i0, i1 = int(max(lo, t - .09) * 100), int(min(hi, t + .09) * 100)
    if i1 <= i0: return t
    return (i0 + int(np.argmin(rms_s[i0:i1]))) / 100

for i in range(1, len(words)):
    p, w = words[i - 1], words[i]
    if abs(p['t1'] - w['t0']) < 1e-3:  # boundary inside a phrase -> snap to energy dip
        b = snap(w['t0'], p['t0'] + .06, w['t1'] - .06)
        p['t1'] = w['t0'] = b
# trim word onsets that start in silence (speech actually starts later)
thr = np.percentile(rms_s, 35)
for w in words:
    i = int(w['t0'] * 100)
    while i < int(w['t1'] * 100) - 6 and rms_s[i] < thr: i += 1
    w['t0'] = i / 100

# enforce a minimum on-screen time per word inside a phrase (avoid flashes)
for _ in range(3):
    for i in range(1, len(words) - 1):
        w = words[i]
        if w['t1'] - w['t0'] < .13:
            p, n = words[i - 1], words[i + 1]
            need = .13 - (w['t1'] - w['t0'])
            if abs(p['t1'] - w['t0']) < .02 and p['t1'] - p['t0'] > .2: w['t0'] -= need / 2; p['t1'] = w['t0']
            if abs(n['t0'] - w['t1']) < .02 and n['t1'] - n['t0'] > .2: w['t1'] += need / 2; n['t0'] = w['t1']
# ---------- rendering ----------
fonts = {}
def font(sz):
    if sz not in fonts: fonts[sz] = ImageFont.truetype(FONT, sz)
    return fonts[sz]

def clean(w): return re.sub(r"[^\w'-]", '', w)

def ease_back(x, s=2.2):
    x = min(max(x, 0), 1); x -= 1
    return 1 + x * x * ((s + 1) * x + s)

cache = {}
def word_img(txt, col):
    k = (txt, col)
    if k in cache: return cache[k]
    sz = int(os.environ.get("SUBS_FS", "84"))
    while font(sz).getlength(txt) > W * .82 and sz > 40: sz -= 4
    f = font(sz); st = max(7, sz // 11)
    bb = f.getbbox(txt, stroke_width=st)
    w, h = bb[2] - bb[0] + 40, bb[3] - bb[1] + 50
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    ox, oy = 20 - bb[0], 18 - bb[1]
    # soft drop shadow
    d.text((ox + 4, oy + 9), txt, font=f, fill=(0, 0, 0, 150), stroke_width=st, stroke_fill=(0, 0, 0, 150))
    d.text((ox, oy), txt, font=f, fill=col + (255,), stroke_width=st, stroke_fill=(15, 12, 30, 255))
    # glossy top highlight inside letters
    mask = Image.new('L', (w, h), 0); ImageDraw.Draw(mask).text((ox, oy), txt, font=f, fill=255)
    grad = np.zeros((h, w), np.float32)
    ty, by = oy + f.getbbox(txt)[1], oy + f.getbbox(txt)[3]
    yy = np.arange(h)[:, None]
    grad[:] = np.clip(1 - (yy - ty) / max(1, (by - ty) * .45), 0, 1) * .28
    arr = np.array(im).astype(np.float32)
    m = np.array(mask).astype(np.float32) / 255 * grad
    arr[..., :3] = arr[..., :3] * (1 - m[..., None]) + 255 * m[..., None]
    im = Image.fromarray(arr.clip(0, 255).astype(np.uint8))
    cache[k] = im
    return im

seq = [w for w in words if w['t1'] > T0 and w['t0'] < T1]
for j, w in enumerate(seq):  # hold each word until the next one (short gaps), else fade soon
    nx = seq[j + 1]['t0'] if j + 1 < len(seq) else 1e9
    w['end'] = nx if nx - w['t1'] < .45 else w['t1'] + .2
    key = clean(w['w']).lower() in KEY
    w['col'] = (255, 222, 40) if (key and os.environ.get('SUBS_KEYCOL')) else (255, 255, 255)
    w['rot'] = 0
    w['key'] = key

def draw(fr, t):
    base = Image.fromarray(fr).convert('RGBA')
    for w in seq:
        if not (w['t0'] - LEAD <= t < w['end'] - LEAD): continue
        u = (t - w['t0'] + LEAD) / .11
        s = .45 + .55 * ease_back(u) if u < 1 else 1.0
        if False: s *= 1.12 + .04 * math.sin((t - w['t0']) * 18) * math.exp(-(t - w['t0']) * 6)
        out_u = (w['end'] - LEAD - t) / .07
        alpha = min(1, max(0, u * 3)) * (min(1, out_u) if w['end'] - w['t1'] > .21 else 1)
        if w['end'] - LEAD - t < .07 and w['end'] - w['t1'] > .21: s *= .85 + .15 * out_u
        im = word_img(clean(w['w']).upper(), w['col'])
        im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS)
        if alpha < 1:
            r, g, b, aa = im.split(); im.putalpha(aa.point(lambda v: int(v * alpha)))
        dy = int(14 * (1 - min(u, 1)) ** 2)
        yy = float(os.environ.get("SUBS_Y", ".69"))
        for wnd in filter(None, os.environ.get("SUBS_YWIN", "").split(',')):
            rng, yv = wnd.split(':'); a_, b_ = map(float, rng.split('-'))
            if a_ <= w['t0'] < b_: yy = float(yv)
        cx, cy = W // 2, int(H * yy) + dy
        base.alpha_composite(im, (cx - im.width // 2, cy - im.height // 2))
    return np.array(base.convert('RGB'))

rd = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', str(T0), '-t', str(T1 - T0), '-i', vid, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                      stdout=subprocess.PIPE)
wr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                       '-ss', str(T0), '-t', str(T1 - T0), '-i', vid, '-map', '0:v', '-map', '1:a',
                       '-c:v', 'libx264', '-preset', 'medium', '-crf', '12', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
                       '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
n = 0
while True:
    buf = rd.stdout.read(W * H * 3)
    if len(buf) < W * H * 3: break
    fr = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
    wr.stdin.write(draw(fr, T0 + n / FPS).tobytes()); n += 1
wr.stdin.close(); wr.wait()
print('frames', n)
for w in seq: print(f"{w['t0']:.2f}-{w['end']:.2f} {w['w']}")
