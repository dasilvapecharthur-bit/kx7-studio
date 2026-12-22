"""frames(12fps)->RIFE x2 (24fps, per shot)->1080x1920 grade+bloom+captions+HUD. usage: post.py interp | comp A B | peek f,f"""
import sys, os, json, math, subprocess, glob, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
H_ = '/home/claude/whale'; CUT = [0, 3.1, 4.8, 7.22, 8.0, 8.93, 12.42, 15.3, 16.42, 17.75, 18.75, 21.72, 22.83, 26.25, 27.6, 29.08, 34.42, 38.2, 40.12, 41.6, 44.5, 46.68, 49.25, 50.5833, 52.5833, 55.25, 58.15, 61.75, 62.25]
B = [int(round(c * 12)) for c in CUT]; NF = B[-1]; W, H, FPS = 1080, 1920, 24
_dis = None
def flow(a, b):
    global _dis
    if _dis is None: _dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); _dis.setFinestScale(1); _dis.setVariationalRefinementIterations(6)
    return _dis.calc(a, b, None)
def rm(im, fx, fy, X, Y): return cv2.remap(im, X + fx, Y + fy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
def mid(a, b):
    """motion-compensated in-between with forward/backward consistency"""
    g = lambda i: cv2.createCLAHE(2., (8, 8)).apply(cv2.cvtColor(i, cv2.COLOR_BGR2GRAY)); ga, gb = g(a), g(b); f, r = flow(ga, gb), flow(gb, ga); h, w = ga.shape; X, Y = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
    # flow at the middle instant: project half way, refine twice
    f0, r1 = f.copy(), r.copy()
    for _ in range(3): f0 = np.stack([rm(f[..., i], -.5 * f0[..., 0], -.5 * f0[..., 1], X, Y) for i in (0, 1)], -1); r1 = np.stack([rm(r[..., i], -.5 * r1[..., 0], -.5 * r1[..., 1], X, Y) for i in (0, 1)], -1)
    A, B_ = rm(a.astype(np.float32), -.5 * f0[..., 0], -.5 * f0[..., 1], X, Y), rm(b.astype(np.float32), -.5 * r1[..., 0], -.5 * r1[..., 1], X, Y)
    def cons(p, q, s0): x, y = -.5 * s0[..., 0], -.5 * s0[..., 1]; p1 = np.stack([rm(p[..., i], x, y, X, Y) for i in (0, 1)], -1); q1 = np.stack([rm(q[..., i], x + p1[..., 0], y + p1[..., 1], X, Y) for i in (0, 1)], -1); return ((p1 + q1) ** 2).sum(-1)
    wa, wb = np.exp(-cons(f, r, f0) / 6.) + 1e-3, np.exp(-cons(r, f, r1) / 6.) + 1e-3; wa, wb = cv2.GaussianBlur(wa, (0, 0), 1.5), cv2.GaussianBlur(wb, (0, 0), 1.5); k = (wa / (wa + wb))[..., None]; return np.clip(A * k + B_ * (1 - k), 0, 255).astype(np.uint8)
def interp(only=None):
    od = f'{H_}/f24'; os.makedirs(od, exist_ok=True)
    for i in range(len(B) - 1):
        if only is not None and i not in only: continue
        a, b = B[i], B[i + 1]; I = [cv2.imread(f'{H_}/frames/{f:04d}.png') for f in range(a, b)]
        nx = cv2.imread(f'{H_}/frames/0000.png') if i == len(B) - 2 else None
        for k, im in enumerate(I):
            cv2.imwrite(f'{od}/{2 * (a + k):05d}.png', im, [cv2.IMWRITE_PNG_COMPRESSION, 1]); q = f'{H_}/half/{a + k:04d}.png'; n = I[k + 1] if k + 1 < len(I) else nx
            m = cv2.imread(q) if os.path.exists(q) else (mid(im, n) if n is not None else np.clip(im, 0, 255)); cv2.imwrite(f'{od}/{2 * (a + k) + 1:05d}.png', m, [cv2.IMWRITE_PNG_COMPRESSION, 1])
        print('shot', i, 'ok', flush=True)
MB = '/usr/share/fonts/truetype/google-fonts/ofl/montserrat/'; MF = [f for f in os.listdir(MB) if f.endswith('.ttf') and 'Italic' not in f][0]
def font(sz, wg=900, _c={}):
    if (sz, wg) not in _c:
        f = ImageFont.truetype(MB + MF, sz)
        try: f.set_variation_by_axes([wg])
        except Exception: f = ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf', sz)
        _c[(sz, wg)] = f
    return _c[(sz, wg)]
W_ = [x for x in json.load(open(H_ + '/words_t.json')) if x['type'] == 'word' and not x['text'].startswith('[')]
clean = lambda s: s.strip('.,!?":').rstrip('.').upper()
YEL, CY, PK, RD = (255, 214, 64), (120, 232, 255), (255, 150, 205), (255, 92, 80)
KEY = {'GRAVITY': YEL, 'MIDNIGHT': YEL, 'MINUTE': YEL, 'BEDS': YEL, 'COWS': YEL, 'GRANDMA': YEL, 'NEVER': RD, 'RULE': RD, 'DOG': YEL, 'JUMPED': YEL, 'BAKERY': YEL, 'CHURCH': YEL, 'BOB': YEL, 'NOT': RD, 'TOILET': YEL, 'EDGE': YEL, 'NO': RD, 'EYE': CY, 'WHALE': CY, 'MOUNTAIN': CY, 'STOPS': YEL, 'JUMPS': CY, 'FALL': RD, 'WHY': YEL, 'ANOTHER': PK, 'GIRL': PK, 'WAVING': PK, 'HI': PK, 'WAVED': PK, 'TOWN': PK, 'JUMP': YEL, 'SHORT': RD, 'LONGER': YEL, 'ROPE': YEL}
SOLO = {('BEDS',), ('COWS',), ('GRANDMA',)}
BIG = {'EYE': 1.9, 'BEDS': 1.45, 'COWS': 1.45, 'GRANDMA': 1.3, 'NOT': 1.35, 'WHALE': 1.35, 'JUMPED': 1.3, 'FALL': 1.6, 'HI': 1.6, 'ROPE': 1.25, 'MOUNTAIN': 1.15, 'NEVER': 1.25, 'SHORT': 1.6}
ch, cur = [], []
for x in W_:
    cur.append(x); w = clean(x['text']); L = sum(len(clean(y['text'])) + 1 for y in cur)
    if x['text'][-1] in '.!?:,' or L > 13 or len(cur) == 3 or BIG.get(w, 0) >= 1.5: ch.append(cur); cur = []
if cur: ch.append(cur)
def back(x, s=2.2): x = max(0, min(1, x)) - 1; return 1 + (s + 1) * x ** 3 + s * x * x
def ss(x, a=0., b=1.): k = max(0, min(1, (x - a) / (b - a))); return k * k * (3 - 2 * k)
_wc = {}
def word_img(w, sz, col):
    k = (w, sz, col)
    if k in _wc: return _wc[k]
    f = font(sz); bb = f.getbbox(w); p = int(sz * .5); im = Image.new('RGBA', (bb[2] - bb[0] + 2 * p, int(sz * 1.05) + 2 * p)); x, y = p - bb[0], p + int(sz * .92)
    sh = Image.new('RGBA', im.size); d = ImageDraw.Draw(sh); d.text((x, y + sz * .12), w, font=f, fill=(6, 8, 30, 210), anchor='ls', stroke_width=int(sz * .11), stroke_fill=(6, 8, 30, 210)); im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(sz * .09)))
    d = ImageDraw.Draw(im); dk = tuple(int(c * .42 + b * .18) for c, b in zip(col, (30, 30, 90)))
    for q in range(int(sz * .10), 0, -1): d.text((x, y + q), w, font=f, fill=dk, anchor='ls', stroke_width=int(sz * .055), stroke_fill=(16, 18, 52))
    d.text((x, y), w, font=f, fill=(16, 18, 52), anchor='ls', stroke_width=int(sz * .055), stroke_fill=(16, 18, 52))
    g = Image.new('L', im.size); ImageDraw.Draw(g).text((x, y), w, font=f, fill=255, anchor='ls'); t = np.linspace(0, 1, im.size[1])[:, None, None]; y0, y1 = (y - sz * .75) / im.size[1], y / im.size[1]; k_ = np.clip((t - y0) / (y1 - y0), 0, 1); c = np.array(col, float)
    grad = np.clip((c + (255 - c) * .45) * (1 - k_) + c * .93 * k_, 0, 255) * np.ones((1, im.size[0], 1)); im.paste(Image.fromarray(grad.astype(np.uint8)), (0, 0), g); _wc[k] = (im, p); return _wc[k]
def caps(pil, t):
    c = None
    for i, q in enumerate(ch):
        e = ch[i + 1][0]['start'] - .04 if i + 1 < len(ch) else q[-1]['end'] + .5
        if q[0]['start'] - .05 <= t < min(e, q[-1]['end'] + .45): c = q
    if not c: return pil
    ws = [clean(x['text']) for x in c]; base = 92; sz = [int(base * BIG.get(w, 1.12 if w in KEY else 1.)) for w in ws]; gap = 24; wd = [font(s).getlength(w) for s, w in zip(sz, ws)]; tot = sum(wd) + gap * (len(ws) - 1)
    if tot > 930: r = 930 / tot; sz = [int(s * r) for s in sz]; wd = [font(s).getlength(w) for s, w in zip(sz, ws)]; gap *= r; tot = sum(wd) + gap * (len(ws) - 1)
    x = W / 2 - tot / 2; y = H * (.84 if 27.6 < t < 30.9 else .735); tl = ss(t, c[0]['start'] - .05, c[0]['start'] + .05)
    for w, s, l, q in zip(ws, sz, wd, c):
        dt = t - q['start'] + .05
        if dt > 0:
            on = t < q['end'] + .06 or q is c[-1]; col = KEY.get(w) or (255, 255, 255); im, p = word_img(w, s, col); k = back(dt / .16); a = min(1, dt / .05); sc = (.55 + .45 * k) * (1.05 if on and w not in KEY else 1.); rot = (1 - min(1, dt / .2)) * (7 if len(w) % 2 else -7); 
            if BIG.get(w, 0) >= 1.5: rot += 1.6 * math.sin(t * 40) * max(0, 1 - dt / .5)
            im2 = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BICUBIC).rotate(rot, Image.BICUBIC, expand=True)
            if a < 1: im2.putalpha(im2.getchannel('A').point(lambda v: int(v * a)))
            pil.paste(im2, (int(x + l / 2 - im2.width / 2), int(y - im2.height / 2 + (1 - k) * 40 - (10 if on else 0))), im2)
        x += l + gap
    return pil
def pill(pil, t):
    if t < 27.4: k = back((t - .15) / .3); lab, val, col = 'GRAVITY OFF', f'0:{max(0, int(60 - t)):02d}', YEL
    elif t < 35.25: return pil
    elif t < 58.15: k = back((t - 35.25) / .25); lab, val, col = 'FALLING', f'{int(9850 - (t - 35.25) ** 1.6 * 62):,} m', RD
    elif t > 61.75: return pil
    else: k = back((t - 58.2) / .3); s = 86399 - int((t - 58.15)); lab, val, col = 'NEXT JUMP', f'{s // 3600}:{s % 3600 // 60:02d}:{s % 60:02d}', CY
    if t > 27.1 and t < 27.4: k *= 1 - (t - 27.1) / .3
    if k <= .02: return pil
    S = 2; f1, f2 = font(30 * S, 800), font(40 * S, 900); w1, w2 = f1.getlength(lab), f2.getlength('0' * len(val)) if ':' in val else f2.getlength(val); w = int(w1 + w2 + 104 * S); h = 76 * S; im = Image.new('RGBA', (w + 40, h + 40)); sh = Image.new('RGBA', im.size); ImageDraw.Draw(sh).rounded_rectangle((20, 28, 20 + w, 28 + h), h // 2, fill=(4, 6, 24, 150)); im = sh.filter(ImageFilter.GaussianBlur(9)); d = ImageDraw.Draw(im); d.rounded_rectangle((20, 20, 20 + w, 20 + h), h // 2, fill=(14, 18, 54, 226), outline=col + (255,), width=3 * S)
    r = 9 * S * (1 + .25 * math.sin(t * 9)); cx, cy = 20 + 36 * S, 20 + h / 2; d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col); d.text((20 + 58 * S, 20 + h / 2), lab, font=f1, fill=(236, 240, 255), anchor='lm'); d.text((20 + 58 * S + w1 + 16 * S, 20 + h / 2 - S), val, font=f2, fill=col, anchor='lm')
    j = 6 * math.sin(t * 70) * max(0, 1 - (t - 35.25) / .5) if t > 35.25 else 0; q = im.resize((max(1, int(im.width / S * k)), max(1, int(im.height / S * k))), Image.LANCZOS); pil.paste(q, (int(W / 2 - q.width / 2 + j), int(214 - q.height / 2)), q); return pil
def titles(pil, t):
    for t0, t1, L in ((0., 2.95, (('MY TOWN IS HIDING', 66, (255, 255, 255)), ('SOMETHING HUGE', 88, YEL))), (60.35, 61.62, (('PART 2?', 120, CY),))):
        if not t0 <= t < t1: continue
        y = 356 if t0 == 0 else 420; k = 1. if t0 == 0 else back((t - t0) / .22); a = min(1, (t1 - t) / .2)
        for i, (w, s, c) in enumerate(L):
            im, _ = word_img(w, s, c); z = max(.02, k) * (1 + .012 * math.sin(t * 5 + i)); q = im.resize((max(1, int(im.width * z)), max(1, int(im.height * z))), Image.BICUBIC)
            if a < 1: q.putalpha(q.getchannel('A').point(lambda v: int(v * a)))
            pil.paste(q, (int(W / 2 - q.width / 2), int(y + 92 * i - q.height / 2)), q)
    return pil
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); VIG = (1 - .30 * np.clip(((xx - W / 2) / (W * .78)) ** 2 + ((yy - H / 2) / (H * .72)) ** 2 - .25, 0, 1))[..., None]; GR = np.random.RandomState(1).normal(0, 1, (H + 64, W + 64)).astype(np.float32); GR = cv2.GaussianBlur(GR, (0, 0), .8) * 3.4
HIT = {0.02: 1., 28.22: 1.1, 35.05: 1.5, 53.0: 1.3, 56.95: 1.}; PUNCH = [4.8, 7.22, 8.0, 15.3, 21.72, 29.08, 34.42, 50.5833, 58.15]
def look(t, src=None):
    f = min(int(round(t * FPS)), 2 * NF - 1); p = f'{H_}/f24/{f:05d}.png'
    if not os.path.exists(p): p = f'{H_}/frames/{f // 2:04d}.png'
    im = cv2.imread(src or p).astype(np.float32); z = 1.0; dx = dy = 0
    for h, a in HIT.items():
        if 0 <= t - h < .55: e = math.exp(-(t - h) * 9) * a; dx += 13 * e * math.sin(t * 95); dy += 16 * e * math.cos(t * 83); z += .035 * e
    for c in PUNCH:
        if 0 <= t - c < .3: z += .07 * (1 - ss(t, c, c + .3))
    s = 1.5 * z * im.shape[1] and (W / im.shape[1]) * z * 1.004; M = np.float32([[s, 0, W / 2 - s * im.shape[1] / 2 + dx], [0, s, H / 2 - s * im.shape[0] / 2 + dy]]); im = cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REFLECT); im = np.clip(im, 0, 255)
    bl = cv2.GaussianBlur(im, (0, 0), 1.5); im = np.clip(im + .62 * (im - bl), 0, 255)
    sm = cv2.resize(im, (W // 4, H // 4), interpolation=cv2.INTER_AREA); hi = np.clip(sm - 178, 0, 80) * 2.4; g = cv2.GaussianBlur(hi, (0, 0), 5) * .5 + cv2.GaussianBlur(hi, (0, 0), 20) * .55; g = cv2.resize(g, (W, H), interpolation=cv2.INTER_LINEAR) * np.array([.86, .95, 1.06], np.float32); im = 255 - (255 - im) * (255 - np.clip(g, 0, 255) * .62) / 255
    x = im / 255; l = x.mean(2, keepdims=True); x = l + (x - l) * 1.10; x = np.clip(x, 0, 1); x = x + .05 * (x - .5) * (1 - np.abs(2 * x - 1)); im = x * 255 * VIG; r = np.random.RandomState(f); a, b = r.randint(0, 64, 2); im = im + GR[a:a + H, b:b + W, None]
    if abs(t - 61.75) < .15:   # vertical whip hides the loop cut
        e = 1 - abs(t - 61.75) / .15; n = int(260 * e) | 1; K = np.zeros((n, 1), np.float32) + 1 / n; im = cv2.warpAffine(im, np.float32([[1, 0, 0], [0, 1, (220 if t < 61.75 else -220) * e]]), (W, H), borderMode=cv2.BORDER_REFLECT); im = cv2.filter2D(im, -1, K, borderType=cv2.BORDER_REFLECT)
    for c, fl in ((29.08, .0), (56.95, .5)):
        if 0 <= t - c < .3 and fl: q = fl * (1 - (t - c) / .3) ** 2; im = im * (1 - q) + 255 * q
    return np.clip(im, 0, 255).astype(np.uint8)
def frame(t, src=None): pil = Image.fromarray(look(t, src)[..., ::-1]); return caps(titles(pill(pil, t), t), t)
if __name__ == '__main__':
    if sys.argv[1] == 'interp': interp([int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else None)
    elif sys.argv[1] == 'comp':
        a, b, out = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; p = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -preset medium -crf 15 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 {out}', shell=True, stdin=subprocess.PIPE)
        for f in range(a, min(b, 2 * NF)): p.stdin.write(frame(f / FPS).tobytes())
        p.stdin.close(); p.wait()
    else:
        L = [x.split(':') for x in sys.argv[2:]]; ims = [frame(float(t), f'{H_}/out/{s}.png').resize((400, 711)) for t, s in L]; s = Image.new('RGB', (400 * len(ims), 711)); [s.paste(i, (400 * k, 0)) for k, i in enumerate(ims)]; s.save(H_ + '/out/s.png')
