"""Episode 5 (100 words a day): word-counter tags (2D, projected over heads), HUD, props, stickers."""
import sys, math, random
sys.path.insert(0, '/home/claude/ep3'); sys.path.insert(0, '/home/claude/ep4'); sys.path.insert(0, '/home/claude/ep8')
from ep4lib import *
from ep4lib import _m
import stickers as ST
from PIL import Image, ImageDraw, ImageFont

FB = '/usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf'
_F = {}
def fnt(sz):
    sz = max(8, int(sz))
    if sz not in _F: _F[sz] = ImageFont.truetype(FB, sz)
    return _F[sz]

def fmt(n):
    if isinstance(n, str): return n
    return f'{int(n):,}'

def _bubble_icon(d, x, y, r, col):
    d.rounded_rectangle((x - r, y - r * .8, x + r, y + r * .6), radius=r * .45, fill=col)
    d.polygon([(x - r * .45, y + r * .5), (x - r * .75, y + r * 1.05), (x - r * .05, y + r * .55)], fill=col)
    for k in (-1, 0, 1): d.ellipse((x + k * r * .48 - r * .13, y - r * .22, x + k * r * .48 + r * .13, y + r * .04), fill=(20, 16, 30, 255))

def tag_style(n):
    if isinstance(n, str): return (255, 255, 255)
    if n <= 0: return (255, 80, 70)
    if n > 100: return (255, 207, 42)
    return (255, 255, 255)

def draw_tag(pim, cx, cy, n, s=1.0, pop=1.0, shake=0.0, t=0.0):
    """speech-bubble counter pill centred at (cx, cy) px"""
    if s * pop < .05: return
    d = ImageDraw.Draw(pim)
    txt = fmt(n); col = tag_style(n)
    fs = 46 * s * pop
    f = fnt(fs)
    tw = f.getlength(txt); r = fs * .42
    w = tw + r * 2.4 + fs * .9; h = fs * 1.35
    cx += shake * math.sin(t * 70) * s
    x0, y0 = cx - w / 2, cy - h / 2
    d.rounded_rectangle((x0 - 4, y0 - 4, x0 + w + 4, y0 + h + 4), radius=h / 2 + 4, fill=(15, 12, 30, 255))
    d.rounded_rectangle((x0, y0, x0 + w, y0 + h), radius=h / 2, fill=(40, 34, 64, 235))
    _bubble_icon(d, x0 + h * .55, cy, r, col + (255,))
    d.text((x0 + h * .55 + r + fs * .3 + tw / 2, cy), txt, font=f, fill=col + (255,), anchor='mm', stroke_width=max(2, int(fs * .08)), stroke_fill=(15, 12, 30, 255))

def proj(S, P):
    """world point -> (x px, y px, depth) for the scene camera"""
    cam = S.cam; d = np.asarray(P, f32) - cam.pos; z = float(d @ cam.f)
    zz = max(z, 1e-3)
    x = float(d @ cam.r) / (zz * S.t_ * S.asp); y = float(d @ cam.u) / (zz * S.t_)
    return (x + 1) * .5 * S.W, (1 - y) * .5 * S.H, z

def tags(img, S, items, t=0.0):
    """items: list of (pos3d_top_of_head, n, dict(pop=, s=, shake=)) -> projected counters above heads"""
    pim = Image.fromarray(img).convert('RGBA')
    cam = S.cam
    for it in items:
        p, n = it[0], it[1]; o = it[2] if len(it) > 2 else {}
        x, y, z = proj(S, p)
        if z < .5: continue
        s = o.get('s', 1.0) * min(1.6, max(.35, 9.0 / z))
        draw_tag(pim, x, y, n, s, o.get('pop', 1.0), o.get('shake', 0.0), t)
    return np.array(pim.convert('RGB'))

def pop_k(lt, dur=.25):
    if lt < 0: return 0.0
    return ease_back(min(1, lt / dur), 2.6) * (1 + .25 * max(0, 1 - lt / .35))

def countdown(t, times, start=100):
    """value of a counter that loses 1 at each time in `times`"""
    return start - sum(1 for x in times if t >= x)

def whud(img, n, t=0.0, y=.072, label='OTTO', pulse=None, shake=0.0):
    """top HUD: name + speech counter"""
    pim = Image.fromarray(img).convert('RGBA'); W, H = pim.size
    sc_ = 1.0
    if pulse is not None and 0 <= t - pulse < .35: sc_ = 1 + .3 * (1 - (t - pulse) / .35)
    d = ImageDraw.Draw(pim)
    f = fnt(34)
    lw = f.getlength(label)
    draw_tag(pim, W / 2 + lw / 2 + 12, y * H, n, 1.15 * sc_, 1.0, shake, t)
    d.text((W / 2 - 70 - lw / 2 + (0 if not isinstance(n, int) or n < 1000 else -40), y * H), label, font=f, fill=(255, 255, 255, 255), anchor='mm', stroke_width=5, stroke_fill=(15, 12, 30, 255))
    return np.array(pim.convert('RGB'))

def speech(img, txt, lt, cx=.5, cy=.3, fs=90, src=None, col=(30, 20, 38)):
    """comic SPEECH bubble (spoken words, white, with tail)"""
    if lt < 0: return img
    pim = Image.fromarray(img).convert('RGBA'); W, H = pim.size
    k = ease_back(min(1, lt / .22), 2.4)
    f = fnt(fs * k)
    tw = f.getlength(txt); h = fs * k * 1.6; w = tw + fs * k * 1.2
    x, y = cx * W, cy * H
    d = ImageDraw.Draw(pim)
    if src:
        sx, sy = src[0] * W, src[1] * H
        tri = [(x - w * .12, y + h * .3), (x + w * .08, y + h * .3), (sx, sy)]
        d.polygon(tri, fill=(15, 12, 30, 255))
    d.ellipse((x - w / 2 - 6, y - h / 2 - 6, x + w / 2 + 6, y + h / 2 + 6), fill=(15, 12, 30, 255))
    if src:
        tri2 = [(x - w * .1 + 4, y + h * .28), (x + w * .06 - 4, y + h * .28), (sx + (x - sx) * .1, sy + (y - sy) * .1)]
        d.polygon(tri2, fill=(255, 255, 255, 255))
    d.ellipse((x - w / 2, y - h / 2, x + w / 2, y + h / 2), fill=(255, 255, 255, 255))
    d.text((x, y), txt, font=f, fill=col + (255,), anchor='mm')
    return np.array(pim.convert('RGB'))

# ---------------------------------------------------------------- props
def gavel(S, p, ang=0.0, s=1.0, yaw=0.0):
    """judge hammer, pivot at the hand p; ang rotates the head up/back"""
    p = np.asarray(p, f32); R = Ry(yaw) @ Rx(ang)
    tip = p + R @ V(0, .9 * s, 0)
    S.rs.cap(p, tip, .06 * s, _m('#8a4a1a', .5))
    S.rs.box(tip, V(.32, .16, .16) * s, _m('#6a3410', .6), R @ Rz(1.5708))

def robot(S, p, broken=0.0, yaw=0.0, s=1.0):
    """toy robot; broken 0..1 scatters the parts on the ground"""
    p = np.asarray(p, f32); R = Ry(yaw); b = min(1, max(0, broken))
    red = _m('#e8453a', .5); grey = _m('#b8c0cc', .7); yel = _m('#ffd23f', .5, .2)
    def q(off, fly):
        o = V(*off) * s; f = V(*fly) * s
        pp = o + f * b
        pp[1] = max(.08 * s, pp[1] - 1.2 * b * b * o[1])
        return p + R @ pp
    S.rs.box(q((0, .55, 0), (0, -.3, 0)), V(.32, .3, .22) * s, red, R @ Rz(.9 * b))
    S.rs.box(q((0, 1.05, 0), (.9, .2, .4)), V(.24, .2, .2) * s, grey, R @ Rz(1.8 * b))
    S.rs.ell(q((-.09, 1.08, .21), (.9, .2, .4)), V(.06, .06, .03) * s, yel)
    S.rs.ell(q((.09, 1.08, .21), (.9, .2, .4)), V(.06, .06, .03) * s, yel)
    S.rs.cap(q((0, 1.25, 0), (.9, .2, .4)), q((0, 1.45, 0), (.9, .2, .4)), .03 * s, grey)
    S.rs.ell(q((0, 1.5, 0), (.9, .2, .4)), V(.07, .07, .07) * s, red)
    for sx in (-1, 1):
        S.rs.box(q((sx * .45, .6, 0), (sx * .9, -.1, .5)), V(.1, .25, .1) * s, grey, R @ Rz(sx * 1.4 * b))
        S.rs.box(q((sx * .15, .15, 0), (sx * .4, 0, -.3)), V(.1, .15, .12) * s, grey)

def poster(S, p, lines, size=(2.2, 2.8), yaw=0.0, key='law', bg='#fff6dc', fg='#8a1010'):
    img = getimg('poster_' + key, lambda: textimg(lines, (512, 640), bg, fg, '#5a3a1a', 90))
    S.box(np.asarray(p, f32), V(size[0] / 2, size[1] / 2, .05), Ry(yaw), bg, tex=world.img_tex, tp={'img': img})

def board(S, x, z, lines, key='law'):
    for dx in (-1.6, 1.6):
        S.rs.cap(V(x + dx, 0, z), V(x + dx, 4.6, z), .14, _m('#7a4a24', .4))
    S.rs.box(V(x, 3.1, z - .05), V(1.9, 1.7, .08), _m('#a8683a', .4))
    poster(S, (x, 3.1, z + .06), lines, (3.0, 3.0), key=key)

def lantern(S, x, z, h=4.6):
    S.rs.cap(V(x, 0, z), V(x, h, z), .1, _m('#2a2a34', .6))
    S.rs.ell(V(x, h + .25, z), V(.32, .4, .32), _m('#ffd98a', .2, 1.0))

def podium(S, x, z):
    S.rs.box(V(x, .9, z), V(.8, .9, .5), _m('#7a3a1a', .5))
    S.rs.box(V(x, 1.85, z + .05), V(.95, .08, .6), _m('#5a2a10', .5))
    img = getimg('podium_seal', lambda: textimg(['TOWN', 'MEETING'], (320, 220), '#ffd23f', '#5a1a10', '#8a5a00', 60))
    S.box(V(x, 1.0, z + .52), V(.6, .42, .03), None, '#ffd23f', tex=world.img_tex, tp={'img': img})

# ---------------------------------------------------------------- stickers (thought bubbles)
def _zip():
    im, d = ST.canvas()
    ST.ell(d, (162, 162, 862, 862), ST.C('#ffd23f'))
    for x in (380, 640): ST.ell(d, (x - 40, 360, x + 40, 460), ST.C('#1a1a1a'), 8)
    d.rounded_rectangle((280, 590, 744, 650), 20, fill=ST.C('#9aa0aa'), outline=ST.OL, width=12)
    for k in range(12): d.line([(300 + k * 38, 575), (300 + k * 38, 665)], fill=ST.OL, width=10)
    d.rounded_rectangle((700, 560, 790, 700), 18, fill=ST.C('#c0c4cc'), outline=ST.OL, width=12)
    ST.gloss(d, (260, 250, 340, 330))
    return ST.finish(im)

def _pancake():
    im, d = ST.canvas()
    ST.ell(d, (150, 600, 874, 800), ST.C('#ffffff'))
    for k in range(4): ST.ell(d, (220, 560 - k * 90, 804, 700 - k * 90), ST.C('#e8a850'))
    ST.shape(d, [(300, 330), (720, 330), (690, 380), (560, 420), (420, 390)], ST.C('#9a4a12'))
    d.rounded_rectangle((460, 250, 560, 320), 14, fill=ST.C('#fff3a0'), outline=ST.OL, width=12)
    return ST.finish(im)

def _dollar():
    im, d = ST.canvas()
    d.rounded_rectangle((140, 290, 884, 730), 40, fill=ST.C('#7ccf55'), outline=ST.OL, width=ST.LW)
    ST.ell(d, (392, 390, 632, 630), ST.C('#a8e88a'))
    d.text((512, 512), '$', font=ST.F(260), fill=ST.C('#2a7a2a'), anchor='mm', stroke_width=10, stroke_fill=ST.OL)
    d.text((512, 170), '1 WORD', font=ST.F(110), fill=ST.C('#ffffff'), anchor='mm', stroke_width=14, stroke_fill=ST.OL)
    return ST.finish(im)

def _robot():
    im, d = ST.canvas()
    d.rounded_rectangle((330, 430, 690, 760), 30, fill=ST.C('#e8453a'), outline=ST.OL, width=ST.LW)
    d.rounded_rectangle((380, 220, 640, 420), 30, fill=ST.C('#b8c0cc'), outline=ST.OL, width=ST.LW)
    for x in (450, 570): ST.ell(d, (x - 30, 290, x + 30, 350), ST.C('#ffd23f'), 10)
    ST.ell(d, (480, 130, 540, 190), ST.C('#e8453a'), 10)
    d.line([(512, 190), (512, 220)], fill=ST.OL, width=14)
    d.text((512, 880), '<3', font=ST.F(150), fill=ST.C('#ff4a6b'), anchor='mm', stroke_width=12, stroke_fill=ST.OL)
    return ST.finish(im)

ST.MAKERS.update(zip=_zip, pancake=_pancake, dollar=_dollar, robot=_robot)
