"""nflx_sets.py — Origin Story ep9 (Netflix).  v4 sets, same conventions as sets_v4
(y up, floor y=0, people ~3.2 tall facing +z, camera on +z).  Free zone x[-3,3] z[-1.2,2.5] unless noted.
  vstore(S,t,closed,last)  1997 video rental store: VHS walls, island racks, counter w/ register + CRT + returns box,
                           neon VIDEO sign, NEW RELEASES, rocket movie standee, window onto the street.  counter top y 1.3 at z -2.3
  hwy(S,t,speed)           Highway through the redwoods (Santa Cruz mountains): convertible 90s car (fixed) with 2 seats,
                           road + trees scroll with t.  seats at x -.75 (driver) / .75, z .0, seat top y 1.15
  office98(S,t)            1998 start-up office: window wall onto redwoods, desks + CRTs, DVD wall, packing table
                           with red envelopes + mail trays, name whiteboard, fairy lights.  table top y 1.2 at z -2.2
  board00(S,t)             2000 Dallas HQ boardroom: glass wall onto the Dallas skyline (Reunion-like ball tower),
                           long table (top y 1.25, z -.9..-2.5? see BT), leather chairs, blue/yellow wall panel.
  living(S,t,tv)           night living room: window onto the suburb at night, big flat TV with streaming UI, couch,
                           coffee table + popcorn, floor lamp, shelves, fairy lights.  couch seat y .9 at z -2.0
"""
import sys, math, random
sys.path.insert(0, '/home/claude/c2e09')
from c2lib import *
import c2lib as CL
import r3, cvx
import sets_c2 as SX
import sets_v3 as V3
import sets_v4 as V4
from sets_c2 import box, tbox, timg, nc, mat, _hash, _sign_img, tx_brick, tx_stripes, _shade, F_BLACK, fnt
from sets_v3 import _cyl, pendant, pine, crate
import numpy as np
from PIL import Image, ImageDraw

PI = math.pi
NRED = (229, 9, 20)
BBLUE = (0, 51, 160); BYEL = (255, 204, 0)

# ====================================================================== textures
def _vhs_wall_img(seed=1, w=1400, h=700, rows=4, empty=0.0):
    """wall of VHS covers on shelves (front-facing), muted-saturated colours, tiny titles"""
    rng = random.Random(seed)
    im = Image.new('RGB', (w, h), (26, 22, 30)); d = ImageDraw.Draw(im)
    rh = h / rows
    f = fnt(F_BLACK, 13)
    pal = [(200, 40, 40), (30, 70, 160), (240, 190, 40), (40, 130, 70), (120, 40, 120), (230, 110, 30), (20, 20, 30), (200, 200, 210), (60, 160, 200), (160, 30, 60)]
    for r in range(rows):
        y0 = int(r * rh + 8); y1 = int((r + 1) * rh - 16)
        d.rectangle((0, y1, w, y1 + 14), fill=(110, 80, 50)); d.rectangle((0, y1 + 12, w, y1 + 16), fill=(60, 40, 26))
        x = 6
        while x < w - 60:
            cw = rng.randint(52, 64)
            if rng.random() < empty: x += cw + 6; continue
            c = rng.choice(pal); c2 = rng.choice(pal)
            d.rectangle((x, y0 + 6, x + cw, y1), fill=c)
            k = rng.random()
            if k < .35: d.ellipse((x + 8, y0 + 20, x + cw - 8, y0 + 20 + cw - 16), fill=c2)
            elif k < .7: d.rectangle((x + 4, y0 + 30, x + cw - 4, y1 - 30), fill=c2)
            else: d.polygon([(x + 4, y1 - 10), (x + cw / 2, y0 + 20), (x + cw - 4, y1 - 10)], fill=c2)
            d.rectangle((x + 4, y1 - 22, x + cw - 4, y1 - 8), fill=(250, 250, 245))
            d.text((x + cw / 2, y1 - 15), rng.choice(('HIT', 'NEW', 'ACTION', 'LOVE', 'SPACE', 'FUN', 'COP', 'KIDS')), font=f, fill=(20, 20, 30), anchor='mm')
            x += cw + 6
    return im
def _neon_video():
    im = Image.new('RGB', (520, 200), (8, 6, 20)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((10, 10, 510, 190), 30, outline=(60, 200, 255), width=10)
    d.text((260, 100), 'VIDEO', font=fnt(F_BLACK, 130), fill=(255, 70, 170), anchor='mm')
    return im
def _rocket_standee():
    im = Image.new('RGBA', (300, 640), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, 300, 640), 18, fill=(14, 18, 48, 255))
    for k in range(40):
        x, y = random.Random(k).randint(10, 290), random.Random(k + 50).randint(10, 400); d.ellipse((x, y, x + 4, y + 4), fill=(255, 255, 255, 255))
    d.polygon([(150, 70), (190, 180), (190, 430), (110, 430), (110, 180)], fill=(236, 236, 240, 255))
    d.polygon([(110, 360), (70, 460), (110, 430)], fill=(200, 40, 40, 255)); d.polygon([(190, 360), (230, 460), (190, 430)], fill=(200, 40, 40, 255))
    d.ellipse((132, 200, 168, 236), fill=(60, 160, 220, 255))
    d.polygon([(115, 430), (185, 430), (170, 520), (150, 560), (130, 520)], fill=(255, 170, 40, 255))
    d.text((150, 600), 'SPACE MISSION', font=fnt(F_BLACK, 34), fill=(255, 220, 90, 255), anchor='mm')
    return im
def _dvd_wall_img(seed=3, w=1200, h=600, rows=5):
    rng = random.Random(seed)
    im = Image.new('RGB', (w, h), (230, 226, 216)); d = ImageDraw.Draw(im); rh = h / rows
    for r in range(rows):
        y0 = int(r * rh + 6); y1 = int((r + 1) * rh - 12)
        d.rectangle((0, y1, w, y1 + 10), fill=(140, 140, 150))
        x = 4
        while x < w - 20:
            cw = rng.randint(10, 16)
            d.rectangle((x, y0 + 4, x + cw, y1), fill=rng.choice(((20, 20, 26), (40, 40, 60), (200, 200, 210), (180, 30, 30), (30, 60, 140), (240, 240, 245))))
            d.rectangle((x + 2, y0 + 10, x + cw - 2, y0 + 16), fill=(250, 250, 250))
            x += cw + 2
    return im
def _names_board():
    im = Image.new('RGB', (900, 560), (246, 246, 240)); d = ImageDraw.Draw(im)
    f = fnt(F_BLACK, 56)
    d.text((40, 40), 'NAME IDEAS:', font=fnt(F_BLACK, 50), fill=(40, 40, 60))
    rows = [('KIBBLE', True), ('CINEMACENTER', True), ('E-FLIX', True), ('NETFLIX', False)]
    for i, (n, x_) in enumerate(rows):
        y = 140 + i * 100
        d.text((70, y), n, font=f, fill=(30, 60, 160) if x_ else (229, 9, 20))
        if x_: d.line((60, y + 34, 70 + f.getlength(n) + 10, y + 34), fill=(229, 9, 20), width=9)
        else: d.ellipse((50, y - 14, 90 + f.getlength(n), y + 80), outline=(229, 9, 20), width=7)
    return im
def _corp_panel(txt='BLOCKBUSTER'):
    im = Image.new('RGB', (1100, 360), BBLUE); d = ImageDraw.Draw(im)
    d.polygon([(70, 70), (1030, 50), (1050, 300), (60, 310)], fill=BYEL)
    d.polygon([(90, 90), (1010, 72), (1028, 282), (82, 290)], fill=BBLUE)
    d.text((555, 180), txt, font=fnt(F_BLACK, 120), fill=BYEL, anchor='mm')
    return im
def _stream_ui(st=0.0, w=960, h=540):
    im = Image.new('RGB', (w, h), (12, 12, 14)); d = ImageDraw.Draw(im)
    d.text((40, 40), 'NETFLIX', font=fnt(F_BLACK, 54), fill=NRED, anchor='lm')
    d.rectangle((40, 90, w - 40, 290), fill=(60, 26, 30))
    d.polygon([(80, 270), (240, 120), (400, 270)], fill=(150, 40, 40)); d.ellipse((560, 120, 700, 260), fill=(240, 170, 60))
    d.rounded_rectangle((70, 230, 220, 270), 6, fill=(250, 250, 250)); d.polygon([(95, 240), (95, 262), (115, 251)], fill=(10, 10, 10))
    pal = [(180, 40, 60), (40, 90, 170), (220, 160, 40), (60, 140, 90), (130, 50, 140), (210, 90, 40)]
    off = int(st * 60) % 170
    for r in range(2):
        y = 320 + r * 110
        for k in range(8):
            x = 40 + k * 170 - (off if r == 0 else 0)
            d.rounded_rectangle((x, y, x + 150, y + 90), 8, fill=pal[(k + r * 3) % 6])
    return im

# ====================================================================== props
def _vhs_label(txt):
    im = Image.new('RGB', (600, 260), (246, 242, 230)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 600, 60), fill=(200, 30, 40)); d.text((300, 30), 'VIDEO RENTAL', font=fnt(F_BLACK, 40), fill=(255, 255, 255), anchor='mm')
    f = 110
    while fnt(F_BLACK, f).getlength(txt) > 560: f -= 6
    d.text((300, 160), txt, font=fnt(F_BLACK, f), fill=(20, 20, 30), anchor='mm')
    d.rectangle((0, 236, 600, 260), fill=(255, 204, 0))
    return im
def vhs(S, p, R, col='#1a1a20', label='#f4f0e0', s=1.0, txt=None):
    S.rs.pbox(V(*p), V(.2, .035, .12) * s, M(col, .3), R)
    if txt:
        tbox(S, tuple(V(*p) + R @ V(0, .037 * s, 0)), (.16 * s, .002, .085 * s), '#ffffff', timg('vhslab_' + txt, lambda: _vhs_label(txt)), R=R @ Rx(-PI / 2), faces=('+z',), em=.25)
        for sx in (-1, 1): S.rs.pbox(V(*p) + R @ V(sx * .1 * s, .036 * s, -.02 * s), V(.035 * s, .002, .035 * s), M('#0a0a0c', .5), R)
    else:
        S.rs.pbox(V(*p) + R @ V(0, .036 * s, 0), V(.12 * s, .002, .07 * s), M(label, .1), R)
def dvd_env(S, p, R, s=1.0):
    """red Netflix-style mailer envelope (flat)"""
    S.rs.pbox(V(*p), V(.24, .006, .14) * s, M('#c8141e', .15), R)
    S.rs.pbox(V(*p) + R @ V(.05, .007, 0), V(.08, .001, .06) * s, M('#f4f0e6', .1), R)
def cd_env(S, p, R, s=1.0, col='#f6c6d6'):
    """pink greeting-card envelope with a stamp (Randolph: 'a small pink envelope')"""
    S.rs.pbox(V(*p), V(.22, .14, .006) * s, M(col, .1), R)
    S.rs.pbox(V(*p) + R @ V(.15 * s, .08 * s, .007 * s), V(.035, .035, .001) * s, M('#c83a2a', .1), R)
    S.rs.pbox(V(*p) + R @ V(-.04 * s, -.04 * s, .007 * s), V(.09, .012, .001) * s, M('#5a4a5a', .1), R)
    S.rs.cvx(V(*p) + R @ V(0, .14 * s, .006 * s), cvx.hull([(-.22 * s, 0, 0), (.22 * s, 0, 0), (0, -.1 * s, 0), (0, -.1 * s, .002)]), M(_shade(col, .9), .1), R)
def cd_disc(S, p, R, s=1.0):
    S.rs.cvx(V(*p), _cyl(.12 * s, .006, 20), M('#dfe4f0', .95, .18), R)
    for j, c in enumerate(('#7ad8ff', '#ff8ad8', '#ffe27a')):
        a = j * 2.1 + CL.CUR_T[0] * 2.0
        S.rs.pbox(V(*p) + R @ V(math.cos(a) * .075 * s, .0075, math.sin(a) * .075 * s), V(.03 * s, .0006, .012 * s), M(c, .9, .9), R @ Ry(-a))
    S.rs.cvx(V(*p) + R @ V(0, .007, 0), _cyl(.035 * s, .001, 10), M('#8a8e9a', .5), R)
    S.rs.cvx(V(*p) + R @ V(0, .008, 0), _cyl(.012 * s, .001, 8), M('#14141a', .3), R)
def mailbox(S, p, yaw=0.0, flag=1.0, door=0.0, col='#2a3a6a'):
    R = Ry(yaw); O = V(*p)
    S.rs.pbox(O + V(0, .7, 0), V(.06, .7, .06), M('#5a3a22', .2), R)
    S.rs.pbox(O + R @ V(0, 1.55, 0), V(.22, .2, .4), M(col, .5), R)
    S.rs.cvx(O + R @ V(0, 1.75, 0), _cyl(.22, .8, 10), M(col, .5), R @ Rx(PI / 2) @ Ry(0))
    S.rs.pbox(O + R @ V(0, 1.6, .41 + .01), V(.21, .24, .01), M(_shade(col, .8), .4), R @ Rx(-door * 1.4))
    S.rs.pbox(O + R @ V(.24, 1.7 + .25 * flag, -.1), V(.015, .18 * flag + .02, .04), M('#d8302a', .3), R)
def red_stack(S, p, n=12, seed=2):
    rng = random.Random(seed)
    for k in range(n): dvd_env(S, (p[0] + rng.uniform(-.03, .03), p[1] + .007 + k * .014, p[2] + rng.uniform(-.03, .03)), Ry(rng.uniform(-.2, .2)))
def mail_tray(S, p, yaw=0.0, n=10, seed=1):
    R = Ry(yaw); O = V(*p)
    S.rs.pbox(O + V(0, .02, 0), V(.5, .02, .22), M('#e8e8ec', .3), R)
    for sx in (-1, 1): S.rs.pbox(O + R @ V(sx * .5, .14, 0), V(.02, .14, .22), M('#e8e8ec', .3), R)
    for sz in (-1, 1): S.rs.pbox(O + R @ V(0, .14, sz * .22), V(.5, .14, .02), M('#e8e8ec', .3), R)
    for k in range(n): S.rs.pbox(O + R @ V(-.42 + k * .085, .17, 0), V(.006, .14, .13), M(('#c8141e', '#f4f0e6')[k % 3 == 2], .15), R)
def register(S, p, yaw=0.0):
    R = Ry(yaw); O = V(*p)
    S.rs.pbox(O + V(0, .14, 0), V(.32, .14, .26), M('#2a2a30', .4), R)
    S.rs.pbox(O + R @ V(0, .32, -.1), V(.28, .1, .12), M('#3a3a42', .4), R @ Rx(-.4))
    S.rs.pbox(O + R @ V(0, .42, -.16), V(.16, .06, .02), M('#40ff80', .2, 1.2), R)
    for j in range(3):
        for i in range(4): S.rs.pbox(O + R @ V(-.18 + i * .12, .29, .06 + j * .06), V(.04, .012, .02), M('#d8d4cc', .3), R)
def crt_tv(S, p, yaw=0.0, img_key='tv_static', maker=None, s=1.0, k=1.0):
    R = Ry(yaw); O = V(*p)
    S.rs.pbox(O + V(0, .45 * s, 0), V(.55, .45, .45) * s, M('#1e1e24', .5), R)
    S.rs.pbox(O + R @ V(0, .45 * s, -.5 * s), V(.38, .32, .1) * s, M('#16161a', .4), R)
    if maker: tbox(S, tuple(O + R @ V(0, .48 * s, .455 * s)), (.44 * s, .34 * s, .004), '#ffffff', timg(img_key, maker), R=R, em=k)
def standee(S, p, yaw=0.0, s=1.0):
    tbox(S, (p[0], 1.6 * s, p[2]), (.75 * s, 1.6 * s, .03), '#ffffff', timg('rocket', _rocket_standee), R=Ry(yaw), faces=('+z',), em=.12)
    S.rs.pbox(V(p[0], .05, p[2] - .1), V(.5 * s, .05, .3), M('#2a2a30', .3), Ry(yaw))
def vhs_rack(S, x, z, yaw=0.0, seed=1, empty=0.0):
    """free-standing double-sided rack with 3D tapes facing +z"""
    rng = random.Random(seed); R = Ry(yaw); O = V(x, 0, z)
    S.rs.pbox(O + V(0, 1.5, 0), V(1.0, 1.5, .12), M('#2a3a8a', .3), R)
    S.rs.pbox(O + V(0, 3.05, 0), V(1.05, .06, .3), M('#f4c430', .3), R)
    for r in range(4):
        y = .35 + r * .7
        S.rs.pbox(O + R @ V(0, y, .2), V(1.0, .03, .14), M('#e8e4da', .3), R)
        for j in range(8):
            if rng.random() < empty: continue
            col = rng.choice(('#c82a2a', '#2a4aa8', '#e8b020', '#2a8a4a', '#7a2a7a', '#e86a20', '#1a1a22', '#d8d8e0'))
            S.rs.pbox(O + R @ V(-.86 + j * .245, y + .22, .22), V(.1, .19, .03), M(col, .25), R)
            S.rs.pbox(O + R @ V(-.86 + j * .245, y + .1, .252), V(.08, .03, .002), M('#f8f4ea', .1), R)

# ====================================================================== 1. video store 1997
def vstore(S, t=0.0, closed=False, last=False):
    V4.window_wall(S, -4.4, [(4.6, 3.6, 2.0, 1.8)], col='#2a3460', frame='#f4c430', motes_t=t, curtains=None)
    V4.side_walls(S, '#26305a'); V4.ceiling(S, 8.6, '#2a2a34')
    V4.outside_suburb(S, -6.0, t, night=False)
    emp = .55 if closed else 0.0
    def wall():
        tbox(S, (-2.6, 3.2, -4.15), (4.6, 2.3, .04), '#ffffff', timg('vhswall%d' % closed, lambda: _vhs_wall_img(2, empty=emp)), faces=('+z',), em=.08)
        for k in range(5): box(S, (-2.6, .95 + k * 1.15, -4.0), (4.7, .04, .18), '#7a5032', .2)
        tbox(S, (-2.6, 6.2, -4.12), (1.5, .55, .04), '#ffffff', timg('neonvid', _neon_video), em=1.6 if not closed else .25)
        tbox(S, (4.6, 6.6, -4.12), (1.7, .35, .04), '#ffffff', timg('newrel', lambda: _sign_img('NEW RELEASES', (800, 160), BBLUE, BYEL, fs=90)), em=.5)
        tbox(S, (-7.8, 4.6, -1.0), (.03, .6, 1.6), '#ffffff', timg('rewind', lambda: _sign_img('BE KIND, REWIND!', (900, 300), (250, 250, 245), (200, 30, 40), fs=100)), R=Ry(PI / 2), faces=('+z',), em=.12)
        if closed:
            tbox(S, (4.6, 3.6, -4.32), (1.4, .55, .02), '#ffffff', timg('closing', lambda: _sign_img('STORE CLOSING', (800, 300), (250, 250, 245), (200, 20, 30), fs=110, sub='EVERYTHING MUST GO', subcol=(30, 30, 40))), em=.15)
        if last:
            tbox(S, (4.6, 6.0, -4.12), (1.7, .3, .04), '#ffffff', timg('lastone', lambda: _sign_img('THE LAST ONE', (800, 140), BYEL, BBLUE, fs=90)), em=.4)
    nc(S, wall)
    # island racks
    vhs_rack(S, -5.6, -1.4, .35, 3, emp); vhs_rack(S, 5.9, -.6, -.45, 4, emp)
    # counter (front face z -1.85), top y 1.3
    box(S, (1.6, .65, -2.3), (2.2, .65, .45), '#2a3a8a', .3)
    box(S, (1.6, 1.32, -2.3), (2.3, .04, .5), '#f4c430', .35)
    box(S, (1.6, .5, -1.84), (2.2, .08, .01), '#f4c430', .3)
    register(S, (2.9, 1.34, -2.4), .2)
    crt_tv(S, (.2, 1.34, -2.5), .15, 'tvmovie', lambda: _sign_img('NOW PLAYING', (400, 300), (20, 30, 60), (255, 220, 90), fs=50), .8, 0 if closed else 1.0)
    for j in range(6): vhs(S, (1.2 + j * .02, 1.37 + j * .072, -2.2), Ry(.1 * (j % 3)), ('#1a1a20', '#2a2a34')[j % 2])
    # returns box (front left)
    box(S, (-1.9, .75, -2.6), (.5, .75, .4), '#3a3e4a', .4)
    tbox(S, (-1.9, 1.15, -2.19), (.42, .18, .01), '#ffffff', timg('returns', lambda: _sign_img('RETURNS', (500, 200), (255, 204, 0), (0, 40, 140), fs=90)), em=.2)
    box(S, (-1.9, 1.38, -2.2), (.3, .03, .02), '#101014', .3)
    if not closed: standee(S, (-3.6, 0, -2.9), .3, 1.0)
    # candy rack
    for k in range(3):
        for j in range(5): box(S, (3.9 + j * .16, .5 + k * .3, -2.0), (.06, .1, .03), ('#d82a2a', '#f4c430', '#2a8a4a', '#7a2a9a', '#e86a20')[(j + k) % 5], .3)
    lamps = .35 if closed else 1.0
    for x in (-2.4, 2.0):
        box(S, (x, 8.5, -.6), (1.4, .06, .35), '#f4f6ff', .2, em=1.6 * lamps)
        add_light(S, (x, 7.8, -.3), '#e8f0ff', 1.1 * lamps, 4.5)
    add_beam(S, (4.6, 4.2, -4.4), (2.2, 0, 1.0), 1.4, 2.6, '#fff0d0', .2)
    add_light(S, (-2.6, 6.2, -3.4), '#ff4ab0', .9 * (1 if not closed else .2), 3.5)
    V4.floor_clutter(S, 6.4, 7.4, -3.6, -2.2, 3, 5)
def vstore_ground(): return V4.rug_ground(('#4a4e5e', '#444858'), ('#3a2a6a', '#f4c430'), rx=(-3.2, 3.2), rz=(-1.4, 2.8), tile=True)

# ====================================================================== 2. highway through the redwoods, convertible
SEAT_D = (-.75, 0, 0.0); SEAT_P = (.75, 0, 0.0)
def convertible(S, t=0.0, col='#2a6a5a'):
    """90s convertible facing +z (toward camera); people sit on seats at x -.75 / .75, z 0 (pos y = 0, use sitp)"""
    bob = .015 * math.sin(t * 9)
    O = V(0, bob, 0)
    box(S, O + V(0, .95, .3), V(1.65, .45, 3.0), col, .6)                    # body
    box(S, O + V(0, 1.42, 2.2), V(1.6, .04, 1.1), col, .6)                   # hood
    box(S, O + V(0, 1.42, -2.2), V(1.6, .04, .7), col, .6)                   # trunk lid
    box(S, O + V(0, .62, 3.32), V(1.6, .16, .05), '#c8ccd4', .8)             # bumper
    for sx in (-1, 1):
        box(S, O + V(sx * 1.1, 1.0, 3.32), V(.28, .12, .03), '#fff6d8', .3, em=.6)
        box(S, O + V(sx * 1.66, 1.45, .2), V(.02, .05, 2.4), '#c8ccd4', .8)   # chrome strip
        for sz in (-1, 1):
            S.rs.cvx(O + V(sx * 1.55, .45, sz * 2.0 + .3), _cyl(.45, .3, 12), M('#141418', .2), Rz(PI / 2) @ Ry(0))
            S.rs.cvx(O + V(sx * 1.86, .45, sz * 2.0 + .3), _cyl(.22, .02, 10), M('#b8bcc8', .8), Rz(PI / 2))
    # windshield frame + glass (in front of the seats, tilted)
    Rw = Rx(-.45)
    for sx in (-1, 1): box(S, O + V(sx * 1.55, 1.75, 1.25), V(.04, .3, .04), '#1a1a20', .5, R=Rw)
    box(S, O + V(0, 2.03, 1.12), V(1.58, .04, .04), '#1a1a20', .5, R=Rw)
    box(S, O + V(0, 1.45, .95), V(1.5, .12, .25), '#1a1a20', .3)                # dashboard
    S.rs.cvx(O + V(-.75, 1.7, .55), _cyl(.3, .04, 14), M('#141418', .4), Rx(-1.1))   # steering wheel
    for x in (-.75, .75):
        box(S, O + V(x, .74, 0), V(.55, .12, .5), '#e8dcc8', .2)              # seat
        box(S, O + V(x, 1.45, -.5), V(.55, .65, .12), '#e8dcc8', .2, R=Rx(.12))
        box(S, O + V(x, 2.2, -.58), V(.3, .16, .08), '#e8dcc8', .2)
def hwy(S, t=0.0, speed=9.0, car=True):
    off = (t * speed) % 12.0
    def bg():
        rng = random.Random(7)
        for k in range(44):
            side = -1 if k % 2 == 0 else 1
            x = side * rng.uniform(5.5, 16.0); z0 = rng.uniform(-60, 30)
            z = ((z0 + t * speed + 60) % 90) - 60
            h = rng.uniform(9, 16)
            S.rs.cap(V(x, 0, z), V(x, h * .5, z), .35, M('#6a3a26', .1))
            pine(S, x, z, h, k, ('#2a5a3a', '#24503a', '#30623e')[k % 3])
        for k in range(3): V3.peak(S, -40 + k * 40, -95, 24, 26, k, '#4a6a5a', '#5a7a6a')
    nc(S, bg)
    for j in range(8):
        z = ((j * 12 + off * 1.0 + 40) % 96) - 70
        box(S, (0, .01, z), (.12, .01, 2.0), '#f4f0e0', .2)
    for x in (-4.6, 4.6):
        for j in range(12):
            z = ((j * 8 + t * speed + 50) % 96) - 70
            S.rs.cap(V(x, 0, z), V(x, .8, z), .05, M('#b8bcc8', .6))
        nc(S, lambda x=x: box(S, (x, .75, -20), (.04, .08, 60), '#c8ccd4', .7))
    if car: convertible(S, t)
def hwy_ground(t=0.0, speed=9.0):
    road = r3.hexc('#3a3a40'); g1 = r3.hexc('#4a7a3a'); g2 = r3.hexc('#406e34'); sh = r3.hexc('#8a8070')
    def f(x, z):
        zz = z - t * speed
        n = _hash(np.floor(x / 1.3), np.floor(zz / 1.3), 4.0)
        col = np.where((n < .5)[:, None], g1[None], g2[None])
        col = np.where((np.abs(x) < 4.8)[:, None], sh[None] * (.9 + .1 * n)[:, None], col)
        col = np.where((np.abs(x) < 4.2)[:, None], road[None] * (.92 + .1 * _hash(np.floor(x * 4), np.floor(zz * 4), 1.0))[:, None], col)
        return col.astype(np.float32)
    return f
HWY = dict(sky=('#5aa8f0', '#e8f4ff'), sun=(.35, .75, .45), sun_col='#fff0d8', amb_col='#a8b8c8', fog=.004, fogc='#d8e8f4')

# ====================================================================== 3. 1998 start-up office
def outside_redwoods(S, z0=-8.0, t=0.0):
    def f():
        rng = random.Random(9)
        for k in range(18):
            x = -18 + k * 2.2 + rng.uniform(-.6, .6); z = z0 - rng.uniform(1.5, 9)
            S.rs.cap(V(x, 0, z), V(x, 4, z), .3, M('#6a3a26', .1)); pine(S, x, z, rng.uniform(9, 14), k + 30, ('#2a5a3a', '#30623e')[k % 2])
        box(S, (0, .01, z0 - 1.0), (30, .01, 1.2), '#4a4a50', .1)
        SX.car2005(S, (-4.0, 0, z0 - 1.0), 0.0, '#c8c8cc', 0.0, 1.0)
    nc(S, f)
def office98(S, t=0.0):
    V4.window_wall(S, -4.4, [(-4.2, 4.4, 1.8, 1.8), (4.2, 4.4, 1.8, 1.8)], col='#5a5248', frame='#e8e2d4', curtains=None, motes_t=t)
    V4.side_walls(S, '#56504a'); V4.ceiling(S, 8.6, '#cfc8b8')
    outside_redwoods(S, -6.0, t)
    V4.string_lights(S, (-7.6, 7.5, -4.1), (7.6, 7.5, -4.1), 22, .5, t)
    V4.floor_clutter(S, -7.2, -5.6, -3.6, -1.6, 5, 11); V4.floor_clutter(S, 6.0, 7.3, -1.0, 1.4, 4, 12)
    def deco():
        tbox(S, (0, 4.6, -4.15), (1.6, 1.0, .04), '#ffffff', timg('names', _names_board), em=.1)
        box(S, (0, 4.6, -4.18), (1.66, 1.06, .03), '#9a9ea8', .5)
        tbox(S, (-7.84, 3.6, -1.2), (.03, 1.6, 2.4), '#ffffff', timg('dvdwall', _dvd_wall_img), R=Ry(PI / 2), faces=('+z',), em=.06)
        tbox(S, (0, 7.0, -4.15), (1.5, .32, .04), '#ffffff', timg('nfsign', lambda: _sign_img('NETFLIX.COM', (900, 190), (20, 20, 24), NRED, fs=120)), em=.6)
        V4.cork_board(S, (-6.0, 5.6, -4.15), .9, .6, 7)
        SX.wall_clock2(S, (6.0, 6.8, -4.18), 0, 9, 30)
    nc(S, deco)
    # packing table (centre back): top y 1.2, z -2.2
    box(S, (0, 1.17, -2.3), (2.4, .05, .6), '#c8a878', .25)
    for sx in (-1, 1):
        for sz in (-1, 1): S.rs.cap(V(sx * 2.2, 0, -2.3 + sz * .5), V(sx * 2.2, 1.14, -2.3 + sz * .5), .05, M('#6a6e78', .6))
    red_stack(S, (-1.5, 1.22, -2.2), 14, 2); red_stack(S, (-.9, 1.22, -2.35), 9, 5)
    mail_tray(S, (.8, 1.22, -2.35), .05, 12, 3); mail_tray(S, (1.9, 1.22, -2.3), -.1, 9, 4)
    for j in range(5): cd_disc(S, (-.2 + j * .05, 1.23 + j * .008, -2.0), Ry(j))
    # side desks with CRTs
    for j, x in enumerate((-4.8, 4.8)):
        box(S, (x, 1.2, -2.8), (1.1, .06, .55), '#8a6a48', .25)
        for sx in (-1, 1): box(S, (x + sx * 1.0, .6, -2.8), (.06, .6, .5), '#5a4030', .2)
        SX.crt_monitor(S, (x - .1, 1.26, -3.0), .2 * (1 - 2 * j), ('site', 'code')[j], t, j + 3, 1.1)
        SX.keyboard(S, (x - .1, 1.27, -2.45))
        V4.desk_clutter(S, (x + .55, 1.26, -2.7), j + 5, .45)
        SX.desk_lamp(S, (x - .85, 1.26, -3.05), .4 * (1 - 2 * j), 1.0)
        SX.office_chair(S, (x, 0, -1.7), PI, seat='#8a2a2a')
    for k in range(3): box(S, (6.5, .35 + k * .7, -3.3), (.45, .35, .4), '#c89a5a', .1, R=Ry(.1 * k))
    SX.plant(S, (-6.6, 0, -.2), 1.6, seed=3)
    pendant(S, (0, 8.6, -1.4), 1.0, 1.0, '#ffe0b0', 3.4, '#8a1a1a')
    add_beam(S, (-4.2, 5.4, -4.3), (-1.6, 0, .6), 1.5, 2.4, '#fff0d0', .22)
    add_beam(S, (4.2, 5.4, -4.3), (1.6, 0, .6), 1.5, 2.4, '#fff0d0', .2)
def office98_ground(): return V4.rug_ground(('#8a8478', '#827c70'), ('#8a1a1a', '#d8b050'), rx=(-3.0, 3.0), rz=(-1.2, 2.6))

# ====================================================================== 4. Dallas boardroom 2000
def outside_dallas(S, z0=-8.0, t=0.0):
    def f():
        rng = random.Random(21)
        x = -40.0
        while x < 40:
            w = rng.uniform(2.0, 4.0); h = rng.uniform(4, 12); z = z0 - rng.uniform(14, 34)
            col = rng.choice(('#9ab8d8', '#a8c4e0', '#8aa8c8', '#c8d4e0', '#d8c8a8'))
            S.rs.box(V(x + w, h, z), V(w, h, 2.5), mat(col, .15, .6, tx_stripes, dict(cols=[col, _shade(col, .82)], w=.45)))
            x += 2 * w + rng.uniform(.5, 2.5)
        # ball tower
        S.rs.cap(V(9, 0, z0 - 18), V(9, 18, z0 - 18), .8, M('#c8ccd4', .4))
        S.rs.ell(V(9, 19.5, z0 - 18), V(2.2, 2.2, 2.2), M('#e8eef6', .2, .35))
        for k in range(6): S.rs.pbox(V(9, 17.6 + k * .65, z0 - 18), V(2.25, .03, 2.25), M('#8a9aaa', .5), Ry(0))
        box(S, (0, .01, z0 - 4), (40, .01, 3), '#5a5a60', .1)
    nc(S, f)
BT = (0, 0, -1.7)   # boardroom table centre (top y 1.25, half sizes 2.6 x .9)
def board00(S, t=0.0):
    V4.window_wall(S, -4.4, [(-4.6, 4.6, 2.3, 3.2), (4.6, 4.6, 2.3, 3.2)], col='#2a2e3a', frame='#1a1c22', sill=False, motes_t=t)
    V4.side_walls(S, '#3a3e4a'); V4.ceiling(S, 9.0, '#d8d8dc')
    outside_dallas(S, -6.0, t)
    def deco():
        tbox(S, (0, 5.6, -4.15), (1.7, .56, .04), '#ffffff', timg('bbpanel', _corp_panel), em=.35)
        tbox(S, (-7.84, 4.8, -.8), (.03, .9, 1.6), '#ffffff', timg('chart00', lambda: _sign_img('STORES: 9,000', (900, 500), (246, 246, 240), BBLUE, fs=90, sub='HQ - DALLAS, TEXAS', subcol=(200, 30, 40))), R=Ry(PI / 2), faces=('+z',), em=.1)
    nc(S, deco)
    # long table
    box(S, (BT[0], 1.22, BT[2]), (2.7, .06, .95), '#4a2a1a', .6)
    for sx in (-1, 1): box(S, (BT[0] + sx * 2.0, .6, BT[2]), (.25, .6, .5), '#2a1a12', .4)
    for j in range(4):
        x = -1.8 + j * 1.2
        S.rs.cvx(V(x, 1.28, BT[2] + .55), _cyl(.07, .22, 8), M('#d8f0ff', .95, .05))
        box(S, (x + .3, 1.29, BT[2] + .5), (.2, .005, .14), '#f4f0e6', .1, R=Ry(.2 * j))
    # leather chairs behind the table
    for j in range(4): SX.office_chair(S, (-2.4 + j * 1.6, 0, BT[2] - 1.4), 0.0, '#141418', '#3a2018')
    SX.plant(S, (-6.6, 0, -3.0), 2.0, seed=8); SX.plant(S, (6.8, 0, -1.0), 1.7, seed=9)
    for k in range(3):
        S.rs.ell(V(-3 + k * 3, 8.8, -1.4), V(.7, .1, .7), M('#fff4e0', .3, 1.4))
        add_light(S, (-3 + k * 3, 8.0, -1.2), '#fff4e0', .9, 4.0)
    add_beam(S, (-4.6, 6.0, -4.4), (-1.6, 0, 1.0), 2.0, 3.0, '#fff4dc', .18); add_beam(S, (4.6, 6.0, -4.4), (1.6, 0, 1.0), 2.0, 3.0, '#fff4dc', .16)
def board00_ground(): return V4.rug_ground(('#3a3e4a', '#363a46'), ('#1e2a5a', '#f4c430'), rx=(-3.6, 3.6), rz=(-3.2, 2.6))

# ====================================================================== 5. living room at night (streaming)
INT_NIGHT = dict(sky=('#0a1238', '#2a3a78'), sun=(-.45, .72, .55), sun_col='#ffe8c8', amb_col='#8a7a90', fog=0.0, fogc='#1a2050')
LOOK_NIGHT = dict(base='warm', bg=.1, haze=('#1a1430', .01, 4.0), expo=.86)
def scene_night(cam, lt=0.0, shake=0.0):
    S = V3.scene_v3(cam, INT_NIGHT, shake=shake, lt=lt)
    SX.warm_light(S); S.L.sun_col = r3.hexc('#ffe8c8') * 1.0
    S.look = LOOK_NIGHT; return S
TVC = (0, 3.0, -4.0)    # TV centre
def living(S, t=0.0, tv=1.0):
    V4.window_wall(S, -4.4, [(-5.4, 4.4, 1.6, 1.8), (5.4, 4.4, 1.6, 1.8)], col='#3a2e3a', frame='#e8e2d4', curtains='#6a2a3a', motes=False)
    V4.side_walls(S, '#3a2e38'); V4.ceiling(S, 8.4, '#2a2228')
    V4.outside_suburb(S, -6.0, t, night=True)
    V4.string_lights(S, (-7.6, 7.3, -4.1), (7.6, 7.3, -4.1), 22, .45, t)
    V4.floor_clutter(S, 6.2, 7.3, -3.6, -1.0, 4, 14)
    def deco():
        V4.dress_shelf(S, (-6.2, 1.4, -4.0), 1.2, 15, 3)
        SX.wall_clock2(S, (5.4, 7.0, -4.18), 0, 11, 40)
    nc(S, deco)
    # TV on media console
    box(S, (0, .5, -3.7), (2.6, .5, .45), '#2a2028', .3)
    for j in range(3): box(S, (-1.6 + j * 1.6, .5, -3.24), (.7, .4, .01), '#3a3038', .3)
    box(S, (TVC[0], TVC[1], TVC[2] - .05), (2.1, 1.22, .06), '#0a0a0c', .7)
    tbox(S, (TVC[0], TVC[1], TVC[2] + .02), (2.0, 1.12, .004), '#ffffff', timg('streamui', _stream_ui), em=1.4 * tv)
    add_light(S, (0, 3.0, -2.6), '#ff5060', 1.2 * tv, 4.5)
    # couch (seat y .9) at z 1.6 facing the TV (-z): built along x
    box(S, (0, .45, 1.9), (2.4, .45, .7), '#2a4a6a', .15)
    box(S, (0, 1.05, 2.5), (2.4, .7, .18), '#2a4a6a', .15)
    for sx in (-1, 1): box(S, (sx * 2.45, .75, 1.9), (.2, .45, .7), '#24405e', .15)
    for x in (-1.2, 0, 1.2): box(S, (x, .98, 1.85), (.56, .08, .6), '#34587a', .1)
    # coffee table + popcorn
    box(S, (0, .7, -.4), (1.2, .05, .5), '#6a4a32', .3)
    for sx in (-1, 1): box(S, (sx * 1.0, .35, -.4), (.06, .35, .4), '#4a3222', .3)
    S.rs.cvx(V(-.4, .75, -.4), _cyl(.32, .25, 12, .22), M('#d82a2a', .3))
    rng = random.Random(4)
    for k in range(22): S.rs.ell(V(-.4 + rng.uniform(-.24, .24), 1.0 + rng.uniform(0, .1), -.4 + rng.uniform(-.24, .24)), V(.06, .05, .06), M('#fff4d8', .1))
    SX.mug(S, (.5, .75, -.3), '#f2f2f2')
    # floor lamp
    S.rs.cap(V(-4.0, 0, -1.8), V(-4.0, 4.8, -1.8), .05, M('#c8a040', .7))
    S.rs.cvx(V(-4.0, 4.6, -1.8), _cyl(.45, .6, 10, .3), M('#f4e4c0', .2, 1.2))
    add_light(S, (-4.0, 4.2, -1.6), '#ffd090', 1.1, 3.5)
    add_beam(S, (-4.0, 4.6, -1.8), (-4.0, 0, -1.8), .3, 1.4, '#ffe0b0', .25)
    SX.plant(S, (4.4, 0, -3.4), 1.8, seed=11)
def living_ground(): return V4.rug_ground(('#5a4030', '#523a2a'), ('#6a2a3a', '#d8a050'), rx=(-3.0, 3.0), rz=(-1.6, 1.0))

CAMS9 = {
    'vstore': dict(main=((0, 2.8, 8.0), (0, 2.6, -2), 42), counter=((2.6, 3.0, 3.2), (1.2, 1.9, -2.3), 44), wide=((-2.6, 4.4, 11.0), (0, 3.2, -3), 50)),
    'hwy': dict(main=((2.4, 5.6, 9.5), (0, 2.0, 0), 40), side=((8.0, 3.0, 3.0), (0, 1.8, 0), 40), drone=((-6.0, 16.0, 14.0), (0, 1.0, -2), 46)),
    'office98': dict(main=((0, 2.8, 8.0), (0, 2.6, -2), 42), table=((1.8, 3.4, 1.8), (0, 1.3, -2.3), 46), wide=((2.6, 4.4, 11.0), (0, 3.2, -3), 50)),
    'board00': dict(main=((0, 2.8, 8.0), (0, 2.6, -2), 42), wide=((-2.6, 4.6, 11.5), (0, 3.4, -3), 52)),
    'living': dict(main=((0, 3.4, 7.6), (0, 2.6, -2), 42), tv=((1.2, 3.2, 3.6), (0, 2.9, -4), 44), wide=((2.6, 4.6, 10.5), (0, 3.0, -3), 50)),
}
SETS9 = {'vstore': (vstore, vstore_ground, 'int'), 'office98': (office98, office98_ground, 'int'), 'board00': (board00, board00_ground, 'int'),
         'living': (living, living_ground, 'night'), 'hwy': (hwy, hwy_ground, 'hwy')}
def demo(name, cam='main', t=1.0):
    fn, g, kind = SETS9[name]
    c = CAMS9[name][cam]
    if kind == 'int': S = V4.scene_int(c, t)
    elif kind == 'night': S = scene_night(c, t)
    else: S = V3.scene_v3(c, HWY, lt=t, look='day')
    CL.CUR_T[0] = t; fn(S, t)
    if name == 'hwy':
        person(S, 'marc', SEAT_D, 0.0, padd(REST, dict(legL=(-1.45, -1.45), legR=(-1.45, -1.45), bob=-.6)), expr='happy')
        person(S, 'reed', SEAT_P, 0.0, padd(REST, dict(legL=(-1.45, -1.45), legR=(-1.45, -1.45), bob=-.6)), expr='excited')
        return out(S, g(t))
    person(S, 'reed', (-.9, 0, .6), .25, REST, expr='happy'); person(S, 'marc', (.9, 0, .4), -.3, THUMBS, expr='excited')
    return out(S, g())
