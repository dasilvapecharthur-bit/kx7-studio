

# ---- smooth motion layer (Arthur 28/11: "plus fluide"): handheld camera float everywhere + walk helper
_sc_raw = sc
def sc(cam3, env='day', *a, **kw):
    pos, tg, fov = cam3
    t = CUR_T[0]
    fl = V(ML.fbm(t * .35, 1) - .5, ML.fbm(t * .3, 2) - .5, ML.fbm(t * .33, 3) - .5) * .22   # slow organic drift
    pos = np.asarray(pos, f32) + fl; tg = np.asarray(tg, f32) + fl * .5
    return _sc_raw((pos, tg, fov), env, *a, **kw)
def walkto(lt, t0, t1, p0, p1, idle_t=None):
    """walk from p0 to p1 between t0..t1 (eased start/stop, real walk cycle), then idle. -> pos, pose, yaw"""
    P0, P1 = np.asarray(p0, f32), np.asarray(p1, f32)
    k = ML.ease_in_out_sine((lt - t0) / max(t1 - t0, 1e-3))
    pos = P0 + (P1 - P0) * k
    d = P1 - P0; yaw = math.atan2(float(d[0]), float(d[2]))
    if t0 <= lt <= t1:
        sp = float(np.linalg.norm(d)) / max(t1 - t0, 1e-3)
        return pos, ML.walk2(lt, speed=min(1.4, .6 + sp * .5)), yaw
    return pos, C.idle(lt if idle_t is None else idle_t), None

# =============================================================== EP12 "THE ADVENT CALENDAR THAT TAKES" (Christmas horror)
WZ = -1.6   # bedroom / house wall plane z
def ground_room(col='#4a3a5a'): return plaza_fn(col, col, col, ext=1000, size=2.0)
def creepy(img, k=.3): return grade(img, (70, 110, 200), k)
def xmas(img, k=.12): return grade(img, (255, 170, 90), k)
DOORC = ['#c0392b', '#1e8449', '#d4a017', '#8e2a2a', '#2e6b4a']

def advent(S, x, y, w=1.5, h=1.5, z=WZ, opened=(), open_k=0.0, person_k=0.0, glow=0.0, bows=0, dark=True, t=0.0):
    """wall advent calendar (faces +z). 5x5 small doors + tall person-shaped door at bottom centre.
    opened: indices of small doors shown open (black hole); open_k: last opened door swing;
    person_k 0..1 person door opening; glow: cold blue light from holes; bows: number of bows taped on."""
    body = '#2a1a14' if dark else '#7a4a2a'
    S.rs.box(V(x, y, z + .06), V(w, h, .06), _m(body, .3))                          # board
    S.rs.box(V(x, y + h + .05, z + .1), V(w + .08, .07, .09), _m('#c9a24a', .7))   # gold trim
    S.rs.box(V(x, y - h - .05, z + .1), V(w + .08, .07, .09), _m('#c9a24a', .7))
    cw, chh = w * 2 / 5, h * 1.25 / 5
    for r in range(4):
        for c in range(5):
            i = r * 5 + c
            cx = x - w + cw * (c + .5); cy = y + h - chh * (r + .5) - .05
            if i in opened:
                S.rs.box(V(cx, cy, z + .125), V(cw * .36, chh * .36, .01), _m('#05060a', .0, .25 * glow))
                S.rs.box(V(cx - cw * .38, cy, z + .2), V(.015, chh * .36, cw * .32), _m(DOORC[i % 5], .3))  # swung door
            else:
                S.rs.box(V(cx, cy, z + .14), V(cw * .38, chh * .38, .025), _m(DOORC[i % 5], .35))
                S.rs.ell(V(cx + cw * .25, cy, z + .17), V(.025, .025, .025), _m('#e8c860', .8))
    # 25th door: person-shaped (body + head) at bottom centre
    py = y - h + .55
    k = person_k
    hole = _m('#020306', .0, .5 * glow)
    S.rs.box(V(x, py, z + .125), V(.26, .42, .01), hole)
    S.rs.ell(V(x, py + .62, z + .125), V(.19, .19, .012), hole)
    dx = -.3 * k; dz = .3 * k
    S.rs.box(V(x + dx, py, z + .15 + dz), V(.26 * (1 - .8 * k), .42, .03), _m('#3a2418', .35))
    S.rs.ell(V(x + dx, py + .62, z + .15 + dz), V(.19 * (1 - .8 * k), .19, .03), _m('#3a2418', .35))
    S.rs.ell(V(x + .14 - .3 * k, py, z + .19 + dz), V(.03, .03, .03), _m('#e8c860', .8))
    for b in range(bows):   # bows taped over the calendar
        bx = x - w * .8 + (b % 4) * w * .53; by = y + h * .6 - (b // 4) * h * .55
        col = ['#e63946', '#2a9d8f', '#f4a261', '#8338ec'][b % 4]
        S.rs.ell(V(bx - .09, by, z + .26), V(.1, .06, .04), _m(col, .5)); S.rs.ell(V(bx + .09, by, z + .26), V(.1, .06, .04), _m(col, .5))
        S.rs.ell(V(bx, by, z + .28), V(.04, .04, .04), _m(col, .5))
        S.rs.box(V(bx, by - .15, z + .24), V(.25, .02, .01), _m('#e8e0c8', .2), Rz(.5 * (b % 2 - .5)))

def hole_glow(img, S, x, y, z=WZ, k=1.0, r=180):
    """2D cold glow around a point of the calendar"""
    if k <= 0: return img
    try: px, py, d = proj(S, V(x, y, z + .15))
    except Exception: return img
    H, W = img.shape[:2]; yy, xx = np.ogrid[:H, :W]
    rr = r / max(d, .8) * 3
    g = np.exp(-((xx - px) ** 2 + (yy - py) ** 2) / (2 * rr * rr))[..., None] * k
    return np.clip(img + g * np.array([60, 110, 200], np.float32), 0, 255).astype(np.uint8)

def tinsel_hand(S, base, tip, k=1.0, t=0.0, wrap=0.0):
    """long thin hand of silver tinsel from base to tip (k = extension). wrap>0 = scarf wrapped around it"""
    B = np.asarray(base, f32); Tp = np.asarray(tip, f32); E = B + (Tp - B) * k
    n = 7
    for i in range(n):
        a = B + (E - B) * i / n; b = B + (E - B) * (i + 1) / n
        wob = V(0, .03 * math.sin(t * 9 + i), 0)
        S.rs.cap(a + wob, b + wob, .045, _m('#d8dde8', .95, .25))
    # fingers
    d = (E - B) / (np.linalg.norm(E - B) + 1e-6)
    for j, (sy, sl) in enumerate(((.07, .32), (.0, .42), (-.07, .3), (-.13, .22))):
        f0 = E + V(0, sy, 0); f1 = f0 + d * sl + V(0, sy * .6 + .04 * math.sin(t * 7 + j), 0)
        S.rs.cap(f0, f1, .022, _m('#e8edf6', .95, .35))
    if wrap > 0:   # striped scarf winding around the arm (helix), then a bow at the hand
        u_ = d; a_ = norm(np.cross(u_, V(0, 1, 0))); b_ = np.cross(u_, a_)
        turns = 7; m = max(2, int(80 * min(1, wrap)))
        L = float(np.linalg.norm(E - B))
        hel = [B + u_ * (L * j / 80) + (a_ * math.cos(j / 80 * turns * 2 * PI) + b_ * math.sin(j / 80 * turns * 2 * PI)) * .1 for j in range(m)]
        knit_tube(S, hel, .06, seg_per_stripe=5)
        if wrap >= 1:
            for sx in (-1, 1):
                S.rs.ell(E + V(.16 * sx, .22, .05), V(.16, .09, .05), _m('#e63946', .4), Rz(.4 * sx))
            S.rs.ell(E + V(0, .22, .07), V(.06, .06, .06), _m('#c0392b', .4))
            knit_tube(S, [E + V(-.04, .18, .06), E + V(-.12, -.05, .08), E + V(-.08, -.22, .1)], .035, ('#e63946',), 9)
            knit_tube(S, [E + V(.04, .18, .06), E + V(.12, -.03, .08), E + V(.16, -.2, .1)], .035, ('#e63946',), 9)



def knit_tube(S, pts, r=.085, cols=('#e63946', '#f4f0e6'), seg_per_stripe=2):
    """continuous scarf tube: overlapping capsules along pts, stripes every few segments, knit ribs"""
    for i in range(len(pts) - 1):
        col = cols[(i // seg_per_stripe) % len(cols)]
        S.rs.cap(np.asarray(pts[i], f32), np.asarray(pts[i + 1], f32), r, _m(col, .12))
def scarf_neck(S, P, yaw, ny, rad=.3, k=1.0, t=0.0, tail=True):
    """scarf hugging the neck (ny = neck height), knits itself in with k, two tails hanging in front"""
    R = Ry(yaw); P = np.asarray(P, f32)
    n = max(2, int(28 * k))
    ring = [P + R @ V(rad * math.sin(a), ny + .02 * math.sin(a * 3), rad * .9 * math.cos(a)) for a in np.linspace(0, 2 * PI * k, n)]
    knit_tube(S, ring, .09)
    if tail and k >= 1:
        for sx, L in ((-.08, .55), (.1, .42)):
            sw = .04 * math.sin(t * 2.2 + sx * 20)
            tl = [P + R @ V(sx + .05 * j * (1 if sx > 0 else -1) * .3 + sw * j, ny - .05 - j * L / 6, rad * .95 + .03 * j) for j in range(7)]
            knit_tube(S, tl, .075)
            S.rs.box(tl[-1] + V(0, -.05, 0), V(.08, .03, .03), _m('#f4f0e6', .1), R)   # fringe

def gift(S, p, s=.35, col='#e63946', rib='#f4d35e', R=None):
    P = np.asarray(p, f32)
    S.rs.box(P + V(0, s, 0), V(s, s, s), _m(col, .3), R)
    S.rs.box(P + V(0, s, 0), V(s * 1.02, s * 1.02, s * .15), _m(rib, .5), R)
    S.rs.box(P + V(0, s, 0), V(s * .15, s * 1.02, s * 1.02), _m(rib, .5), R)
    S.rs.ell(P + V(0, 2 * s + .05, 0), V(.12, .07, .07), _m(rib, .5))

def tree(S, x, z, h=2.6):
    S.rs.cap(V(x, 0, z), V(x, .35, z), .1, _m('#5a3a22', .2))
    for i in range(4):
        r = .9 - i * .2; y = .45 + i * .5
        S.rs.ell(V(x, y + .25, z), V(r, .38, r), _m('#1e6b3a', .25))
    S.rs.ell(V(x, .45 + 2.25, z), V(.13, .13, .05), _m('#f4d35e', .6, .8))
    for i in range(9):
        a = i * 2.1; y = .6 + (i % 4) * .5; r = .85 - (i % 4) * .2
        S.rs.ell(V(x + r * math.cos(a), y, z + r * math.sin(a)), V(.07, .07, .07), _m(['#e63946', '#f4d35e', '#4ea8de'][i % 3], .6, .4))

def bed(S, x, z, w=1.1, col='#3a4a8a'):
    S.rs.box(V(x, .3, z), V(w, .3, .9), _m('#5a3a28', .3))
    S.rs.box(V(x, .66, z + .1), V(w - .05, .08, .8), _m(col, .2))
    S.rs.box(V(x, .72, z - .65), V(w * .6, .1, .2), _m('#f4f0e6', .2))
    S.rs.box(V(x, .8, z - .95), V(w, .8, .06), _m('#5a3a28', .3))

def bedroom(S, wall='#2a2f5a', floor=True):
    S.rs.box(V(0, 3, WZ - .1), V(6, 3, .1), _m(wall, .3))
    S.rs.box(V(-4.2, 3, 0), V(.1, 3, 6), _m(wall, .3))

def flashlight(S, pos, yaw, on=1.0):
    R = Ry(yaw); P = np.asarray(pos, f32)
    S.rs.cap(P + R @ V(.42, 1.55, .55), P + R @ V(.42, 1.55, .85), .05, _m('#2a2a30', .5))
    S.rs.ell(P + R @ V(.42, 1.55, .88), V(.06, .06, .02), _m('#fff6c8', .2, 2.0 * on))
FLASH_P = lambda t: dict(armR=(-1.4, .2, .3), armL=(0, .15, .1), head=(0, .05 * math.sin(t * 2), 0))
THROW = lambda k: dict(armR=(lerp(-2.6, -1.2, k), .3, lerp(1.2, .2, k)), armL=(-.6, -.3, .3))

def clock_hud12(img, txt, t, y=.075, red=True):
    pim = Image.fromarray(img).convert('RGBA'); d = ImageDraw.Draw(pim); W, H = pim.size
    box = (W // 2 - 160, int(H * y) - 50, W // 2 + 160, int(H * y) + 50)
    d.rounded_rectangle(box, 18, fill=(10, 10, 14, 235), outline=(255, 40, 40) if red else (120, 200, 255), width=4)
    if int(t * 2) % 2: txt = txt.replace(':', ' ')
    d.text((W // 2, int(H * y)), txt, font=fb(64), fill=(255, 50, 50) if red else (180, 220, 255), anchor='mm')
    return np.array(pim.convert('RGB'))

def house_front(S, x, z, col='#7a4a3a', lit=True):
    S.rs.box(V(x, 2.2, z), V(1.6, 2.2, .3), _m(col, .3))
    S.rs.box(V(x, 4.7, z), V(1.8, .3, .5), _m('#e8eef8', .3))   # snowy roof edge
    for wx in (-.8, .8):
        S.rs.box(V(x + wx, 2.8, z + .31), V(.35, .4, .02), _m('#ffd27a' if lit else '#0a0c18', .2, 1.2 if lit else 0))
    S.rs.box(V(x, 1.0, z + .31), V(.45, 1.0, .02), _m('#4a2a1a', .3))

# ---------------------------------------------------------------- s01 HOOK: every calendar gives a gift... except mine
@shot('s01')
def _(u, t, T_):
    ke = W_('s01', 'except', d=8.0) - .15
    k1 = W_('s01', 'at', d=4.0) - .1
    c = cut(t, k1, ke); lt = t - [0, k1, ke][c]
    cams = [((-.3 + .4 * ease(lt / 4), 2.5, 7.8 - 1.2 * ease(lt / 4)), (.4, 2.1, -.6), 46),
            ((4.2 - .4 * lt, 3.0, 8.6), (-.5, 2.3, -1.5), 48),
            cface(1.2, .6, d=lerp(3.2, 2.6, ease(lt / 2)), fov=36, up=-.25)]
    S = sc(cams[c], 'night', sun=(.3, .6, .7))
    night_set(S, t)
    S.rs.box(V(0, 3, WZ - .2), V(6, 3, .1), _m('#3a2a3a', .3))
    advent(S, 0, 2.5, opened=(0, 1, 2) if c else (0, 1), person_k=0, glow=1.0, t=t)
    if c == 1:   # neighbours' glowing calendars down the street
        for i, hx in enumerate((-4.6, 4.8)):
            house_front(S, hx, -3.0, ['#7a4a3a', '#4a6a8a'][i])
            S.rs.box(V(hx, 2.8, -2.6), V(.8, .8, .05), _m('#ffcc66', .2, 1.4))
    if c == 0:
        P, pz, yw = walkto(lt, .0, 1.6, (2.4, 0, .8), (1.2, 0, .6))
        ch(S, 'otto', P, yw if yw is not None else lerp(-1.2, -.3, ML.ease_out_cubic((lt - 1.6) / .5)), pz, 'worry')
    else:
        ch(S, 'otto', (1.2, 0, .6), -.3 + (.3 if c == 2 else 0), C.idle(t) if c < 2 else C.shock_pose(t), 'worry' if c < 2 else 'shock')
    img = creepy(out(S, ground_n()), .2)
    img = hole_glow(img, S, -1.2, 3.6, k=.8)
    if c < 2:
        img = BT(img, 'EVERY CALENDAR', t + .5, y=.08, fs=74, col=(255, 255, 255), rot=-2)
        return BT(img, 'GIVES A GIFT', t + .5, y=.15, fs=86, col=(120, 230, 120), rot=-2)
    return BT(img, '...EXCEPT MINE', lt, y=.1, fs=84, col=(255, 70, 70), rot=-3, shake=1)

# ---------------------------------------------------------------- s02 Pepper: cocoa / s03 Bob: self-knitting scarf
def gift_shot(sh, nm, prop, col):
    @shot(sh)
    def _(u, t, T_):
        kp = W_(sh, 'perfect', d=3.0) - .1
        S = sc(((-.4 + .5 * t / 4, 2.5, 5.8 - .5 * t / 4), (.6, 2.0, -.2), 44), 'night', sun=(.3, .6, .7))
        night_set(S, t)
        S.rs.box(V(0, 3, WZ - .2), V(6, 3, .1), _m(col, .3))
        advent(S, -1.4, 2.6, w=1.2, h=1.2, opened=tuple(range(12)), dark=False, t=t)
        ch(S, nm, (1.0, 0, .2), -.35 + .25 * math.sin(t * .8), dict(prop(S, t), bob=.03 * math.sin(t * 5)), 'happy')
        img = xmas(out(S, ground_n()), .15)
        return stamp(img, 'PERFECT', t - kp, y=.15, fs=110, col=(60, 200, 90)) if t > kp else img
    return _
def cocoa(S, t):
    P = V(1.0, 0, .2); R = Ry(-.35)
    m = P + R @ V(.35, 1.75, .55)
    S.rs.cap(m - V(0, .12, 0), m + V(0, .1, 0), .13, _m('#f4f0e6', .4))
    S.rs.ell(m + V(0, .12, 0), V(.11, .03, .11), _m('#6a3a1a', .3, .2))
    for i in range(3):
        y = (t * .6 + i / 3) % 1
        S.rs.ell(m + V(.05 * math.sin(t * 3 + i), .25 + .5 * y, 0), V(.06, .06, .06) * (1 - y * .5), _m('#ffffff', .1, .6))
    return dict(armR=(-1.3, .3, .5), armL=(-.4, .3, .2))
def scarf_bob(S, t):
    P = V(1.0, 0, .2); yaw = -.35 + .25 * math.sin(t * .8)
    k = min(1.0, .15 + t / 2.6)
    scarf_neck(S, P, yaw, 1.47, rad=.31, k=k, t=t)
    R = Ry(yaw)
    for s_ in (-1, 1):   # knitting needles clicking in front of the chest
        nb = P + R @ V(.18 * s_, 1.05 + .05 * math.sin(t * 10 + s_), .55)
        S.rs.cap(nb, nb + R @ V(-.2 * s_, .28, .08 * math.sin(t * 10)), .02, _m('#c9a24a', .8))
    return dict(armR=(-.9, .5, .9), armL=(-.9, .5, .9))
gift_shot('s02', 'pepper', cocoa, '#5a2a3a')
gift_shot('s03', 'bob', scarf_bob, '#2a3a5a')

# ---------------------------------------------------------------- s04 my name is Otto... it TAKES one
@shot('s04')
def _(u, t, T_):
    k1 = W_('s04', 'and', d=2.8) - .1; k2 = W_('s04', 'every', d=5.0) - .1
    c = cut(t, k1, k2); lt = t - [0, k1, k2][c]
    if c == 0:
        S = sc(cface(0, 0, d=lerp(3.4, 2.6, ease(lt / 2.5)), fov=36, up=-.2), 'night', sun=(.3, .6, .7))
        bedroom(S); advent(S, 0, 2.6, z=WZ, t=t, glow=.3)
        ch(S, 'otto', (0, 0, 0), 0, dict(C.idle(t), **talk(t)), 'neutral')
        img = creepy(out(S, ground_room()), .15)
        return BT(img, 'OTTO, 12', lt, y=.1, fs=90, col=(255, 230, 60), rot=-3)
    if c == 1:
        S = sc(((2.2 - .6 * ML.ease_in_out_sine(lt / 2.5), 2.4, 6.8), (.2, 2.0, -.6), 44), 'night', sun=(.3, .6, .7))
        bedroom(S); bed(S, 1.8, -.2); advent(S, -.4, 2.6, t=t, glow=.3)
        P, pz, yw = walkto(lt, .0, 2.2, (-.8, 0, 1.2), (.9, 0, .8))
        ch(S, 'otto', P, yw if yw is not None else -.6, pz, 'worry')
        img = creepy(out(S, ground_room()), .2)
        return BT(img, 'NO GIFTS', lt, y=.12, fs=96, col=(255, 255, 255), rot=-3)
    S = sc(((.2, 2.9, 1.4 - .4 * ease(lt / 3)), (-.4, 2.9, WZ), 34), 'night', sun=(.3, .6, .7), shake=.02, lt=lt)
    bedroom(S); advent(S, -.4, 2.6, opened=(0, 1, 2, 3), glow=min(1, lt), t=t)
    img = creepy(out(S, ground_room()), .3)
    img = hole_glow(img, S, -1.0, 3.6, k=min(1, lt))
    return BT(img, 'IT TAKES ONE', lt - .8, y=.12, fs=96, col=(255, 70, 70), rot=-4, shake=1) if lt > .8 else img

# ---------------------------------------------------------------- s05 glove / bike / toy ... dog under the bed
def bike(S, p, s=.5):
    P = np.asarray(p, f32)
    for dx in (-.55, .55): S.rs.ell(P + V(dx * s * 2, .45 * s * 2, 0), V(.42 * s * 2, .42 * s * 2, .05), _m('#1a1a20', .3))
    S.rs.cap(P + V(-.55 * s * 2, .45 * s * 2, 0), P + V(.1, .95 * s * 2, 0), .05, _m('#e63946', .5))
    S.rs.cap(P + V(.1, .95 * s * 2, 0), P + V(.55 * s * 2, .45 * s * 2, 0), .05, _m('#e63946', .5))
def dog_eyes(img, S, x, z, k=1.0):
    if k <= 0: return img
    im = img.copy()
    for dx in (-.09, .09):
        try: px, py, d = proj(S, V(x + dx, .2, z))
        except Exception: continue
        r = max(4, int(40 / max(d, 1)))
        cv2.circle(im, (int(px), int(py)), r, (255, 230, 120), -1, cv2.LINE_AA)
        cv2.circle(im, (int(px), int(py)), max(2, r // 2), (20, 20, 20), -1, cv2.LINE_AA)
    return im
@shot('s05')
def _(u, t, T_):
    k1 = W_('s05', 'night', 1, d=2.2) - .1; k2 = W_('s05', 'night', 2, d=4.4) - .1; k3 = W_('s05', 'and', d=6.4) - .1
    c = cut(t, k1, k2, k3); lt = t - [0, k1, k2, k3][c]
    if c < 3:
        pull = min(1, lt / .9)
        S = sc(((-.6 + .2 * c + .6 * ML.ease_in_out_sine(lt / 2.5), 2.4, 5.6), (-.2, 2.3, WZ), 42), 'night', sun=(.3, .6, .7))
        bedroom(S); advent(S, -.4, 2.6, opened=tuple(range(c + 1)), glow=1.0, t=t)
        start = [V(.8, .8, .6), V(1.2, 0, .4), V(.6, .75, .9)][c]
        end = V(-1.0 + .6 * c, 3.7, WZ + .3)
        P = start + (end - start) * ease(pull); s_ = 1 - .85 * ease(pull)
        if c == 0: S.rs.ell(P, V(.3 * s_, .2 * s_, .12 * s_), _m('#4ea8de', .3))
        if c == 1: bike(S, P, .7 * s_)
        if c == 2: S.rs.ell(P, V(.22 * s_, .22 * s_, .22 * s_), _m('#f4a261', .5))
        img = creepy(out(S, ground_room()), .3)
        img = hole_glow(img, S, -1.0 + .6 * c, 3.7, k=.9)
        return BT(img, ['MY GLOVE', 'MY BIKE', "MY DOG'S TOY"][c], lt, y=.12, fs=92, col=(255, 255, 255), rot=-3)
    S = sc(((1.0, .7, 2.6 - .4 * ease(lt / 3)), (1.8, .3, -.2), 40), 'night', sun=(.3, .6, .7))
    bedroom(S); bed(S, 1.8, -.2)
    img = creepy(out(S, ground_room()), .35)
    return dog_eyes(img, S, 1.8, .2, min(1, lt / .5))

# ---------------------------------------------------------------- s06 25 doors; the last is shaped like a person
@shot('s06')
def _(u, t, T_):
    k1 = W_('s06', 'but', d=3.6) - .1; k2 = W_('s06', 'and', d=5.6) - .1
    c = cut(t, k1, k2); lt = t - [0, k1, k2][c]
    n = min(24, int(lt * 9) + 1) if c == 0 else (25 if c else 24)
    if c < 2:
        S = sc(((1.0 - .6 * ML.ease_in_out_sine(lt / 2.5), 2.6, 7.0), (.3, 2.4, -.6), 42), 'night', sun=(.3, .6, .7))
        bedroom(S); advent(S, 0, 2.6, opened=(0, 1, 2), glow=.6, t=t)
        ch(S, 'otto', (1.0, 0, .9), -.5, FLASH_P(t), 'focus' if c == 0 else 'shock'); flashlight(S, (1.0, 0, .9), -.5)
        img = creepy(out(S, ground_room()), .25)
        img = countdown(img, n, t, pulse_t=k1 if c else None, y=.1) if c == 0 else BT(img, '25?!', lt, y=.12, fs=130, col=(255, 70, 70), rot=-5, shake=1)
        return img
    S = sc(((.3, .5, 2.4 - .5 * ease(lt / 3)), (0, 1.6, WZ), 50), 'night', sun=(.3, .6, .7), shake=.015, lt=lt)
    bedroom(S); advent(S, 0, 2.6, opened=(0, 1, 2), glow=.8, t=t)
    img = creepy(out(S, ground_room()), .35)
    img = hole_glow(img, S, 0, 1.4, k=.4 + .3 * math.sin(lt * 4) ** 2)
    return BT(img, 'SHAPED LIKE A PERSON', lt - .4, y=.1, fs=62, col=(255, 70, 70), rot=-3) if lt > .4 else img

# ---------------------------------------------------------------- s07 Mia: it's a countdown
@shot('s07')
def _(u, t, T_):
    k1 = W_('s07', 'that', d=2.2) - .1
    c = cut(t, k1); lt = t - [0, k1][c]
    S = sc(((.3 - .5 * c, 2.2, 5.4 - .5 * ease(t / 4)), (.05, 1.9, .1), 40), 'night', sun=(.3, .6, .7))
    bedroom(S); advent(S, .3, 2.7, opened=(0, 1, 2), glow=.6, t=t)
    ch(S, 'mia', (-.45, 0, .3), .35, dict(C.idle(t), armR=(-1.6, .4, .9), **(talk(t) if c else {})), 'worry')
    ch(S, 'otto', (.55, 0, .1), -.3, C.idle(t), 'worry' if c == 0 else 'shock')
    img = creepy(out(S, ground_room()), .3)
    if c == 0: return BT(img, '*whisper*', lt, y=.12, fs=70, col=(200, 220, 255), rot=-3)
    return speech(img, "IT'S A COUNTDOWN", lt, cx=.5, cy=.17, fs=54)

# ---------------------------------------------------------------- s08 11:59, street silent, lights stop blinking
@shot('s08')
def _(u, t, T_):
    k1 = W_('s08', 'eleven', d=1.8) - .1; k2 = W_('s08', 'the', d=3.2) - .1; k3 = W_('s08', 'even', d=5.0) - .1
    c = cut(t, k1, k2, k3); lt = t - [0, k1, k2, k3][c]
    if c < 2:
        S = sc(((-1.0 + .2 * c, 2.3, -5.0 + .6 * ML.ease_in_out_sine(lt / 2.5)), (0, 2.1, 0), 42), 'night', sun=(.3, .6, .7))
        window_wall(S, 0, -.6, '#3a3f7a', win=(0, 2.3, 1.1, .95))
        S.rs.box(V(0, 3, 3.0), V(4, 3, .1), _m('#2a2f5a', .3))
        ch(S, 'otto', (-.35, .2, .7), PI, C.idle(t), 'worry'); ch(S, 'mia', (.4, .2, .8), PI, C.idle(t + 1), 'worry')
        img = creepy(out(S, ground_room('#2a2a40')), .25)
        return clock_hud12(img, '11:59', t)
    on = 1.0 if c == 2 else (1.0 if (lt < 1.0 and int(lt * 8) % 2) else 0.0)
    S = sc(((0, 3.0 + .2 * lt, 10 - .6 * lt), (0, 2.2, 0), 46), 'night', sun=(.25, .55, .8))
    night_set(S, t)
    for i, hx in enumerate((-3.6, 0, 3.6)):
        house_front(S, hx, -3.5, ['#7a4a3a', '#4a6a8a', '#6a4a7a'][i], lit=on > 0)
        for j in range(6):
            S.rs.ell(V(hx - 1.5 + j * .6, 4.35 - .1 * (j % 2), -3.15), V(.07, .07, .07), _m(['#e63946', '#f4d35e', '#4ea8de'][j % 3], .5, 1.5 * on * (.5 + .5 * math.sin(t * 6 + j))))
    lamp_post(S, 1.8, -1.0, on)
    img = nightg(out(S, ground_n()), .2)
    if on: img = lamp_glow2d(img, S, 1.8, -1.0, on)
    img = clock_hud12(img, '11:59', t)
    return BT(img, 'SILENT', lt, y=.18, fs=100, col=(255, 255, 255), rot=-3) if c == 2 else BT(img, 'LIGHTS OUT', lt, y=.18, fs=90, col=(255, 70, 70), rot=-3)

# ---------------------------------------------------------------- s09 midnight: tinsel hand points at Lou
@shot('s09')
def _(u, t, T_):
    k1 = W_('s09', 'a', d=2.5) - .1; k2 = W_('s09', 'and', d=5.0) - .1
    c = cut(t, k1, k2); lt = t - [0, k1, k2][c]
    if c == 0:
        S = sc(((.2, 1.3, 2.2 - .5 * ease(lt / 2)), (0, 1.7, WZ), 46), 'night', sun=(.3, .6, .7), shake=.03, lt=lt)
        bedroom(S); advent(S, 0, 2.6, opened=tuple(range(20)), person_k=min(1, lt / 1.5), glow=1.0, t=t)
        img = creepy(out(S, ground_room()), .35)
        img = hole_glow(img, S, 0, 1.6, k=min(1, lt / 1.5))
        if lt < .25: img = flashw(img, .6 * (1 - lt / .25))
        return clock_hud12(img, '12:00', t)
    base = V(0, 1.9, WZ + .2)
    if c == 1:
        S = sc(((3.8 - .6 * ML.ease_in_out_sine(lt / 2.5), 2.6, 6.8), (-.2, 1.9, .2), 46), 'night', sun=(.3, .6, .7))
        bedroom(S); advent(S, 0, 2.6, opened=tuple(range(20)), person_k=1, glow=1.0, t=t)
        tinsel_hand(S, base, V(-.6, 1.6, 2.2), k=min(1, lt / 2.0), t=t)
        ch(S, 'otto', (1.5, 0, 1.4), -.6, C.shock_pose(t), 'shock')
        img = creepy(out(S, ground_room()), .35)
        img = hole_glow(img, S, 0, 1.6, k=.9)
        return BT(img, 'TINSEL HAND', lt, y=.12, fs=90, col=(200, 230, 255), rot=-4, shake=1)
    S = sc(((-3.8, 2.4, 7.2 - .6 * ML.ease_in_out_sine(lt / 2.5)), (-.6, 1.6, 1.2), 44), 'night', sun=(.3, .6, .7), shake=.02, lt=lt)
    bedroom(S); advent(S, 0, 2.6, opened=tuple(range(20)), person_k=1, glow=1.0, t=t)
    tinsel_hand(S, base, V(-.9, 1.3, 2.4), k=1, t=t)
    ch(S, 'sis', (-1.7, 0, 2.6), .5, C.shock_pose(t), 'shock')
    P, pz, yw = walkto(lt, .0, .8, (.6, 0, 1.6), (-.5, 0, 2.0))
    ch(S, 'otto', P, yw if yw is not None else -.4, pz if yw is not None else dict(armL=(-1.4, -.6, .2), armR=(-1.4, .6, .2)), 'shout')
    img = creepy(out(S, ground_room()), .35)
    return BT(img, 'LOU!', lt, y=.12, fs=130, col=(255, 70, 70), rot=-5, shake=1)

# ---------------------------------------------------------------- s10 Bob's scarf wraps the hand like a present
@shot('s10')
def _(u, t, T_):
    k1 = W_('s10', 'it', d=3.5) - .1; k2 = W_('s10', 'like', d=6.0) - .3
    c = cut(t, k1, k2); lt = t - [0, k1, k2][c]
    base = V(0, 1.9, WZ + .2); tip = V(-.6, 1.6, 2.2)
    if c == 0:
        S = sc(((3.8, 2.5, 7.4 - .4 * lt), (.3, 1.9, .6), 48), 'night', sun=(.3, .6, .7))
        bedroom(S); advent(S, 0, 2.6, opened=tuple(range(20)), person_k=1, glow=1.0, t=t)
        tinsel_hand(S, base, tip, t=t)
        ch(S, 'otto', (2.5, 0, 1.5), -1.1, THROW(min(1, lt / .6)), 'shout')
        k = min(1, max(0, (lt - .5) / 1.0))
        if k > 0:
            P = V(1.7, 2.2, 1.4) + (V(-.3, 1.75, 1.2) - V(1.7, 2.2, 1.4)) * k
            knit_tube(S, [P + V(.11 * i, .12 * math.sin(i * .9 + t * 12), .05 * math.cos(i + t * 7)) for i in range(12)], .08)
        img = creepy(out(S, ground_room()), .3)
        return BT(img, 'MAGIC SCARF', lt, y=.12, fs=90, col=(255, 230, 60), rot=-3)
    S = sc((((-.2 + .8 * math.sin(lt * .6)), 2.2, 5.0 - .6 * ML.ease_in_out_sine(lt / 2.5)), (-.2, 1.8, .8), 40), 'night', sun=(.3, .6, .7), shake=.02 if c == 1 else 0, lt=lt)
    bedroom(S); advent(S, 0, 2.6, opened=tuple(range(20)), person_k=1, glow=1.0, t=t)
    tinsel_hand(S, base, tip, t=t if c == 1 else 0, wrap=min(1, lt / 1.8) if c == 1 else 1.0)
    img = creepy(out(S, ground_room()), .25)
    if c == 1: return BT(img, 'KNIT KNIT KNIT', lt, y=.12, fs=84, col=(255, 255, 255), rot=-3, shake=1)
    return stamp(img, 'WRAPPED!', lt, y=.15, fs=110, col=(230, 50, 50))

# ---------------------------------------------------------------- s11 slam + bows: safe
@shot('s11')
def _(u, t, T_):
    k1 = W_('s11', 'i', d=1.5) - .1; ks = W_('s11', 'safe', d=4.5)
    c = cut(t, k1); lt = t - [0, k1][c]
    if c == 0:
        S = sc(((1.8, 2.4, 6.6), (0, 2.1, -.6), 44), 'night', sun=(.3, .6, .7), shake=.08 if lt < .4 else 0, lt=lt)
        bedroom(S); advent(S, 0, 2.6, opened=tuple(range(20)), person_k=max(0, 1 - lt / .25), glow=1 - min(1, lt / .4), t=t)
        ch(S, 'mia', (-.4, 0, .9), .3, PUSH(t) if callable(PUSH) else dict(armR=(-1.5, .3, 0), armL=(-1.5, .3, 0)), 'shout')
        img = out(S, ground_room())
        if lt < .2: img = flashw(img, .5)
        return BT(img, 'SLAM!', lt, y=.12, fs=120, col=(255, 255, 255), rot=-5, shake=1)
    S = sc(((1.6 - .6 * ML.ease_in_out_sine(lt / 2.5), 2.6, 6.8), (.1, 2.4, -.8), 44), 'night', sun=(.3, .6, .7))
    bedroom(S); advent(S, 0, 2.6, bows=min(12, int(lt * 6) + 1), dark=False, t=t)
    sw = math.sin(lt * 6)
    ch(S, 'otto', (1.4, 0, .7), -.4, dict(C.idle(t), armL=(-1.2 - .4 * sw, .3, .3), armR=(-1.2 + .4 * sw, .3, .3)) if lt < 2.2 else dict(C.idle(t), armL=(-.1, .4, .3), armR=(-.1, .4, .3)), 'focus' if lt < 2.2 else 'happy')
    img = out(S, ground_room())
    return stamp(img, 'SAFE', t - ks, y=.15, fs=120, col=(60, 200, 90)) if t > ks else img

# ---------------------------------------------------------------- s12 morning: stuff back, wrapped, "thank you for playing"
@shot('s12')
def _(u, t, T_):
    k1 = W_('s12', 'with', d=3.0) - .1
    c = cut(t, k1); lt = t - [0, k1][c]
    if c == 0:
        S = sc(((-.4 + .6 * ML.ease_in_out_sine(lt / 2.5), 2.7, 7.6 - .6 * ML.ease_in_out_sine(lt / 2.5)), (.3, 1.5, -.6), 44), 'morning', sun=(.3, .6, .7))
        S.rs.box(V(0, 3, -2.6), V(6, 3, .1), _m('#f2d8a8', .3))
        tree(S, -.4, -1.4)
        gift(S, (.6, 0, -.6), .3, '#4ea8de'); gift(S, (-1.3, 0, -.4), .22, '#e63946'); gift(S, (.2, 0, .1), .4, '#2a9d8f')
        P, pz, yw = walkto(lt, .0, 2.0, (2.9, 0, .7), (1.4, 0, .5))
        ch(S, 'otto', P, yw if yw is not None else -.7, pz, 'happy')
        img = xmas(out(S, ground_room('#c89a6a')), .12)
        return BT(img, 'ALL BACK?', lt, y=.12, fs=96, col=(255, 230, 60), rot=-3)
    S = sc(((.7, 2.0, 3.4 - .4 * ease(lt / 2)), (.3, .6, 0), 40), 'morning', sun=(.3, .6, .7))
    S.rs.box(V(0, 3, -2.6), V(6, 3, .1), _m('#f2d8a8', .3))
    gift(S, (.2, 0, .1), .4, '#2a9d8f')
    S.rs.box(V(.75, .55, .35), V(.22, .14, .01), _m('#e8d8b0', .2), Rz(-.3))
    img = xmas(out(S, ground_room('#c89a6a')), .12)
    img = BT(img, '"THANK YOU', lt, y=.12, fs=86, col=(255, 255, 255), rot=-3)
    return BT(img, 'FOR PLAYING"', lt - .3, y=.2, fs=86, col=(255, 70, 70), rot=-3) if lt > .3 else img

# ---------------------------------------------------------------- s13 door 26 ... on Mia's wall
@shot('s13')
def _(u, t, T_):
    k1 = W_('s13', 'and', d=2.6) - .1
    c = cut(t, k1); lt = t - [0, k1][c]
    S = sc(((-.4 + .2 * lt, 2.2, 5.8 - .6 * ease(t / 4)), (-.1, 2.1, WZ), 42), 'night', sun=(.3, .6, .7))
    S.rs.box(V(0, 3, WZ - .1), V(6, 3, .1), _m('#4a2f5a', .3))
    # single new little door on the bare wall
    S.rs.box(V(.3, 2.4, WZ + .02), V(.3, .38, .02), _m('#020306', .0, .6))
    S.rs.box(V(.3 - .25 * min(1, lt / 2) * c, 2.4, WZ + .08 + .2 * c * min(1, lt / 2)), V(.3 * (1 - .6 * c * min(1, lt / 2)), .38, .03), _m('#8e2a2a', .35))
    if c:
        P, pz, yw = walkto(lt, .0, 2.0, (-2.6, 0, .6), (-.9, 0, .3))
        ch(S, 'mia', P, yw if yw is not None else .4, pz, 'neutral')
    img = creepy(out(S, ground_room('#3a2a40')), .3)
    img = hole_glow(img, S, .3, 2.4, k=.6 + .3 * math.sin(t * 3) ** 2)
    if c == 0: return BT(img, 'DOOR 26', lt, y=.12, fs=110, col=(255, 70, 70), rot=-4, shake=1)
    return BT(img, "MIA'S WALL", lt, y=.12, fs=96, col=(255, 255, 255), rot=-3)

# ---------------------------------------------------------------- s14 CTA
@shot('s14')
def _(u, t, T_):
    S = sc(cface(0, 0, d=lerp(3.2, 2.4, t / 5), fov=36, up=-.2), 'night', sun=(.3, .6, .7))
    bedroom(S); advent(S, 0, 2.7, opened=(0, 1, 2, 3, 4), glow=.8, bows=4, t=t)
    ch(S, 'otto', (0, 0, 0), 0, C.idle(t), 'worry')
    img = creepy(out(S, ground_room()), .3)
    img = hole_glow(img, S, -.9, 3.7, k=.7)
    img = BT(img, 'LIKE BEFORE YOUR', t, y=.08, fs=64, col=(255, 255, 255), rot=-2)
    img = BT(img, 'DOOR OPENS', t - .2, y=.145, fs=80, col=(255, 70, 70), rot=-2)
    kc = W_('s14', 'comment', d=2.4)
    return BT(img, 'WHAT WOULD IT TAKE?', t - kc, y=.24, fs=58, col=(255, 220, 50), rot=-2) if t > kc else img
