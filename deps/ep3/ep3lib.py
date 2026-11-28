"""Episode 3 (Thinking Day) assets: thought bubbles (2D + 3D), props, transitions."""
import sys, math, random
sys.path.insert(0, '/home/claude/ep2'); sys.path.insert(0, '/home/claude/ep3')
from ep2lib import *
from ep2lib import _m
import stickers as ST
from PIL import Image, ImageDraw

W_, H_ = 720, 1280
FACE = 2.32

def ease_back(x, s=2.0):
    x = min(max(x, 0), 1) - 1
    return 1 + x * x * ((s + 1) * x + s)

# ---------------------------------------------------------------- 2D thought bubble
_CLOUD = {}
def cloud_img(w, h):
    k = (w, h)
    if k in _CLOUD: return _CLOUD[k]
    s = 2; W2, H2 = w * s, h * s
    im = Image.new('RGBA', (W2 + 40, H2 + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    cx, cy = (W2 + 40) / 2, (H2 + 40) / 2
    lobes = []
    n = 11
    for i in range(n):
        a = i / n * 6.283
        lobes.append((cx + math.cos(a) * W2 * .36, cy + math.sin(a) * H2 * .33, min(W2, H2) * (.2 + .03 * (i % 3))))
    for x, y, r in lobes: d.ellipse((x - r - 9, y - r - 9, x + r + 9, y + r + 9), fill=(30, 20, 38, 255))
    d.ellipse((cx - W2 * .38 - 9, cy - H2 * .34 - 9, cx + W2 * .38 + 9, cy + H2 * .34 + 9), fill=(30, 20, 38, 255))
    for x, y, r in lobes: d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, 255))
    d.ellipse((cx - W2 * .38, cy - H2 * .34, cx + W2 * .38, cy + H2 * .34), fill=(255, 255, 255, 255))
    # soft blue-ish bottom shade
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    ds.ellipse((cx - W2 * .4, cy + H2 * .05, cx + W2 * .4, cy + H2 * .5), fill=(200, 220, 255, 90))
    a = np.array(im)[..., 3] == 255
    shn = np.array(sh); shn[..., 3] = shn[..., 3] * (a & (np.array(im)[..., 0] > 200))
    im.alpha_composite(Image.fromarray(shn))
    im = im.resize(((W2 + 40) // s, (H2 + 40) // s), Image.LANCZOS)
    _CLOUD[k] = im
    return im

def bubble(img, lt_cloud, lt_stk, sticker, cx=.5, cy=.2, size=.62, src=(.5, .45), wig=0.0):
    """thought cloud popping in at lt_cloud (s, relative), sticker popping at lt_stk; src = head (normalized)"""
    if lt_cloud < 0: return img
    pim = Image.fromarray(img).convert('RGBA'); W, H = pim.size
    k = ease_back(lt_cloud / .28)
    bw = int(W * size); bh = int(bw * .78)
    # trail dots from head to cloud
    d = ImageDraw.Draw(pim)
    sx, sy = src[0] * W, src[1] * H; ex, ey = cx * W, cy * H + bh * .38
    for j, (u, r) in enumerate(((.18, 9), (.42, 15), (.68, 22))):
        if lt_cloud < .06 * j: continue
        kk = ease_back((lt_cloud - .06 * j) / .2)
        x = sx + (ex - sx) * u; y = sy + (ey - sy) * u; rr = r * kk * W / 720
        d.ellipse((x - rr - 4, y - rr - 4, x + rr + 4, y + rr + 4), fill=(30, 20, 38, 255))
        d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=(255, 255, 255, 255))
    if lt_cloud > .1:
        kc = ease_back((lt_cloud - .1) / .28)
        bob = math.sin(lt_cloud * 3) * 5
        cl = cloud_img(bw, bh)
        cw, chh = max(1, int(cl.width * kc)), max(1, int(cl.height * kc))
        cl2 = cl.resize((cw, chh), Image.BILINEAR)
        pim.alpha_composite(cl2, (int(ex - cw / 2), int(cy * H - chh / 2 + bob)))
        if sticker and lt_stk is not None and lt_stk >= 0:
            ks = ease_back(lt_stk / .22, 2.6)
            st = ST.get(sticker)
            ssz = max(1, int(bw * .82 * ks * (1 + .03 * math.sin(lt_stk * 7))))
            im2 = st.resize((ssz, ssz), Image.BICUBIC)
            rot = math.sin(lt_stk * (9 if wig else 3)) * (14 if wig else 4)
            im2 = im2.rotate(rot, resample=Image.BICUBIC)
            pim.alpha_composite(im2, (int(ex - ssz / 2), int(cy * H - ssz / 2 + bob)))
    return np.array(pim.convert('RGB'))

# ---------------------------------------------------------------- 3D bits
def thoughts3d(S, pts, t, every=3, h=3.8, seed=0, pop=1.0):
    """little white thought clouds floating over crowd heads"""
    wm = _m('#ffffff', .1, .35)
    for i, (x, z) in enumerate(pts):
        if i % every: continue
        r = random.Random(i * 13 + seed)
        k = max(0., min(1., pop * 1.5 - r.random() * .5)) if pop < 1 else 1.0
        if k <= .02: continue
        y = h + .2 * math.sin(t * 2 + i) + r.uniform(-.2, .3)
        p = V(x + .5, y, z)
        for j in range(3):
            a = j * 2.1 + r.random()
            S.rs.ell(p + V(math.cos(a) * .35 * k, .05 * j, math.sin(a) * .2), V(.38, .3, .3) * k, wm)
        S.rs.ell(p + V(-.35, -.55, 0) * 1, V(.1, .1, .1) * k, wm)
        S.rs.ell(p + V(-.5, -.85, 0), V(.06, .06, .06) * k, wm)
        icon = r.choice(['#ff4a6b', '#ffd23f', '#5ab8ff', '#7ccf55', '#c06bff'])
        S.rs.ell(p + V(0, .05, .28 * k), V(.14, .14, .06) * k, _m(icon, .3, .2))

def pancakes(S, p, s=1.0):
    p = np.asarray(p, f32)
    S.rs.ell(p + V(0, .02, 0), V(.5, .04, .5) * s, _m('#ffffff', .5))
    for k in range(4):
        S.rs.ell(p + V(0, (.08 + k * .09) * s, 0), V(.36, .06, .36) * s, _m('#e8a850', .25))
    S.rs.ell(p + V(0, .44 * s, 0), V(.3, .05, .3) * s, _m('#9a4a12', .9))
    S.rs.box(p + V(0, .5 * s, 0), V(.09, .05, .09) * s, _m('#fff3a0', .4))

def bread_counter(S, x, z, h=2.3):
    S.rs.box(V(x, h / 2, z), V(2.6, h / 2, .6), _m('#c8844a', .4))
    S.rs.box(V(x, h + .06, z), V(2.75, .08, .75), _m('#f4e8d0', .3))
    for k in range(5):
        S.rs.ell(V(x - 2.0 + k * 1.0, h + .32, z), V(.42, .25, .22), _m('#c8843a', .35), Ry(.3 * (k - 2)))
        for j in (-1, 0, 1):
            S.rs.ell(V(x - 2.0 + k * 1.0 + j * .2, h + .52, z + .05), V(.06, .03, .16), _m('#8a5422', .3), Ry(.3 * (k - 2)) @ Ry(.6))
    # awning + sign
    S.rs.box(V(x, 4.6, z - .4), V(2.9, .1, 1.1), r3.Mat('#e8453a', .2, 0, world.tex_awning), Rx(.25))
    img = getimg('bakery', lambda: textimg(['BAKERY'], (512, 140), '#fff2cf', '#8a3a10', '#8a5a2b', 96))
    S.box(V(x, 5.5, z - 1.0), V(2.2, .55, .1), None, '#fff2cf', tex=world.img_tex, tp={'img': img})
    for sx in (-1, 1):
        S.rs.box(V(x + sx * 2.7, 2.6, z - .9), V(.08, 2.6, .08), _m('#8a5a2b', .4))

def ringbox(S, p, open_=1.0, s=1.0):
    p = np.asarray(p, f32)
    S.rs.box(p, V(.14, .09, .14) * s, _m('#c8232c', .3))
    S.rs.box(p + V(0, .1 + .1 * open_, -.1 * open_), V(.14, .03, .14) * s, _m('#c8232c', .3), Rx(-1.2 * open_))
    S.rs.ell(p + V(0, .16, 0), V(.08, .08, .03) * s, _m('#ffd23f', .9))
    S.rs.ell(p + V(0, .26, 0), V(.06, .06, .06) * s, _m('#dff6ff', .9, .8))

def sash(S, pos, yaw=0.):
    R = Ry(yaw); P = np.asarray(pos, f32)
    S.rs.box(P + R @ V(0, 1.38, .36), V(.52, .07, .04), _m('#d93a32', .4, .1), R @ Rz(.75))
    S.rs.ell(P + R @ V(-.1, 1.36, .4), V(.1, .1, .03), _m('#ffd23f', .8, .2), R)

def halo(S, p, t):
    p = np.asarray(p, f32)
    for k in range(16):
        a = k / 16 * 6.283 + t
        S.rs.ell(p + V(math.cos(a) * .55, .04 * math.sin(t * 3), math.sin(a) * .55), V(.08, .08, .08), _m('#fff3a0', 0, 1.0))

def banner(S, z=-18, txt=('THINKING DAY',), col='#7a3aff', fall=0.0):
    img = getimg('banner2_' + txt[0], lambda: textimg(['THINKING', 'DAY'], (700, 440), '#ffffff', col, '#2a1a40', 150))
    for dx in (-5.6, 5.6):
        S.rs.cap(V(dx, 0, z), V(dx, 11.5, z), .35, _m('#7a4a24', .4))
    R = Rz(fall * .5) @ Rx(fall * .6)
    S.box(V(0, 7.6 - fall * 4.5, z + .2), V(5.2, 3.3, .15), R, '#ffffff', tex=world.img_tex, tp={'img': img})
    cols = ['#ff4a6b', '#ffd23f', '#4aa8ff', '#6bff9a', '#c06bff']
    for k in range(11):
        x = -5.2 + k * 1.04; y = 11.8 - .35 * math.sin(k / 10 * math.pi)
        S.rs.box(V(x, y - .3, z + .3), V(.3, .35, .03), _m(cols[k % 5], .2, .2), Rz(.0))

def stars(S, n=90, seed=4):
    rng = random.Random(seed)
    for i in range(n):
        a = rng.uniform(0, 6.28); e = rng.uniform(.25, 1.2)
        p = S.cam.pos + np.array([math.cos(a) * math.cos(e), math.sin(e), math.sin(a) * math.cos(e)], f32) * 300
        S.box(p, np.array([.9, .9, .9], f32), None, '#ffffff', r=.2, emissive=1.0)

def moon(S, p=(-120, 150, -200)):
    S.box(np.array(p, f32), np.array([9, 9, 3], f32), None, '#fff6d0', r=4.5, emissive=1.0)

def kneel(t):
    return dict(legL=1.45, kneeL=1.45, legR=0.0, kneeR=1.45, bob=-.3, armR=(1.35, .12, .3), armL=(1.2, .15, .4), head=(0, -.1, 0))

def sweat(S, p, t):
    p = np.asarray(p, f32)
    for j in range(3):
        k = (t * 1.3 + j / 3) % 1
        S.rs.ell(p + V(.15 * j - .15, -k * .8, .1), V(.06, .09, .05), _m('#7fd4ff', .9, .4))

# ---------------------------------------------------------------- transitions (2D, cheap)
def whip(img, k, dirn=1):
    """k: 0 at the cut -> 1 settled. image slides in with heavy motion blur"""
    if k >= 1: return img
    H, W = img.shape[:2]
    e = 1 - (1 - k) ** 3
    sh = int((1 - e) * W * .9) * dirn
    out = np.roll(img, sh, axis=1)
    bl = int(2 + (1 - e) * 120)
    ker = np.ones((1, bl), np.float32) / bl
    return cv2.filter2D(out, -1, ker, borderType=cv2.BORDER_REFLECT)

def zoompunch(img, k, amt=.22):
    if k >= 1: return img
    H, W = img.shape[:2]
    e = 1 - (1 - k) ** 3
    s = 1 + amt * (1 - e)
    M = cv2.getRotationMatrix2D((W / 2, H / 2), 0, s)
    out = cv2.warpAffine(img, M, (W, H), borderMode=cv2.BORDER_REFLECT)
    if k < .5:
        b = int(1 + (1 - k * 2) * 8) * 2 + 1
        out = cv2.GaussianBlur(out, (b, b), 0)
    return out

def flash(img, k):
    if k >= 1: return img
    a = (1 - k) ** 2
    return np.clip(img.astype(np.float32) * (1 - a) + 255 * a, 0, 255).astype(np.uint8)

def vignette_dark(img, a):
    H, W = img.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W / 2) / (W * .6)) ** 2 + ((yy - H / 2) / (H * .6)) ** 2)
    m = np.clip(1 - a * np.clip(r - .4, 0, 1) * 1.5, 0, 1)
    return (img.astype(np.float32) * m[..., None]).astype(np.uint8)
