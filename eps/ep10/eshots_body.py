
# =============================================================== EP10 "THE ECHO THAT TELLS THE TRUTH"
C.CAST['lou'] = dict(C.CAST['sis'])
EYE_H['lou'] = 1.62
def ground_r(): return plaza_fn('#e8a868', '#df9c5c', '#e8a868', ext=1000, size=2.4)
def canyon_set(S, t, x0=0.0, k=1.0, z=-24):
    plate9(S, 'canyon', (x0 * .25, 8.0, z), 16.0, 9.0, k=k)
    rnd = random.Random(7)
    for i in range(7):
        x = -6 + i * 2.1 + rnd.uniform(-.4, .4)
        S.rs.ell(V(x, .1, -3.2 + rnd.uniform(-.4, .4)), V(.7 + rnd.random() * .4, .45, .5), _m('#d98a50', .2))
def fog_set(S, t, k=1.0):
    plate9(S, 'fog', (0, 1.0, -14), 18.0, 10.1, k=k)
def warm(img, k=.18): return grade(img, (255, 170, 90), k)
def coldfog(img, k=.25): return grade(img, (120, 160, 255), k)

CUP = lambda t: dict(armL=(-1.2, .55, 2.3), armR=(-1.2, .55, 2.3), head=(.15, 0, 0), lean=-.08, bob=.03 * math.sin(t * 20))
PULL = lambda t: dict(armL=(-1.4, .25, .3), armR=(-1.4, .25, .3), lean=-.28 - .05 * math.sin(t * 8))
HUG = lambda t: dict(armL=(-1.3, .5, 1.2), armR=(-1.3, .5, 1.2))
SAD = lambda t: dict(armL=(0, .1, .1), armR=(0, .1, .1), head=(.35, 0, 0))

def scarf(S, pos, yaw, h, col, tail=0.0):
    R = Ry(yaw); P = np.asarray(pos, f32)
    S.rs.ell(P + V(0, h, 0), V(.42, .12, .42), _m(col, .4), R)
    S.rs.cap(P + R @ V(.2, h - .05, .32), P + R @ V(.25 + tail, h - .55, .38), .09, _m(col, .4))

def echo_text(img, txt, lt, y=.24, col=(255, 236, 90), fs=86, src=(.32, .40)):
    """the canyon shouts back: text flies out of the canyon, trailed by fading echo copies"""
    if lt <= 0: return img
    k = min(1.0, lt / .25)
    yy = lerp(src[1], y, eout(k))
    for d, a in ((.12, .25), (.06, .45)):
        img = _ghost(img, txt, yy + d, int(fs * (1 - d * 2.5)), a * min(1, lt / .4))
    return bigtext(img, txt, 1, y=yy, fs=int(fs * (.6 + .4 * k)), col=col, rot=-3, shake=1)
def _ghost(img, txt, y, fs, a):
    pim = Image.fromarray(img).convert('RGBA'); ov = Image.new('RGBA', pim.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    f = fnt(fs); W, H = pim.size
    d.text((W // 2, int(H * y)), txt, font=f, fill=(255, 255, 255, int(150 * a)), anchor='mm')
    return np.array(Image.alpha_composite(pim, ov).convert('RGB'))
def heart_meter(img, k, t, y=.86):
    pim = Image.fromarray(img).convert('RGBA'); d = ImageDraw.Draw(pim); W, H = pim.size
    x0, x1, yy = 120, W - 60, int(H * y)
    d.rounded_rectangle((x0 - 6, yy - 18, x1 + 6, yy + 18), 18, fill=(20, 16, 30, 230))
    d.rounded_rectangle((x0, yy - 12, x0 + int((x1 - x0) * max(.02, min(1, k))), yy + 12), 12, fill=(255, 70, 110, 255))
    s = 1 + .15 * math.sin(t * 12)
    hx, hy, r = 70, yy, int(30 * s)
    d.ellipse((hx - r, hy - r, hx, hy), fill=(255, 70, 110)); d.ellipse((hx, hy - r, hx + r, hy), fill=(255, 70, 110))
    d.polygon([(hx - r, hy - r // 2), (hx + r, hy - r // 2), (hx, hy + r)], fill=(255, 70, 110))
    d.text(((x0 + x1) // 2, yy), "EVERY LIKE = 1 MORE METER", font=fb(26), fill=(255, 255, 255), anchor='mm', stroke_width=3, stroke_fill=(20, 10, 30))
    return np.array(pim.convert('RGB'))
def timer(img, secs, t, y=.075):
    pim = Image.fromarray(img).convert('RGBA'); d = ImageDraw.Draw(pim); W, H = pim.size
    s = max(0, secs); txt = "0:%02d" % int(math.ceil(s))
    urgent = s < 10.5
    box = (W // 2 - 210, int(H * y) - 58, W // 2 + 210, int(H * y) + 58)
    d.rounded_rectangle(box, 22, fill=(200, 20, 40, 235) if urgent and int(t * 4) % 2 else (25, 18, 35, 235), outline=(255, 255, 255), width=4)
    d.text((W // 2, int(H * y) - 24), "LEDGE BREAKS IN", font=fb(36), fill=(255, 220, 220), anchor='mm')
    d.text((W // 2, int(H * y) + 22), txt, font=fb(56), fill=(255, 255, 255), anchor='mm', stroke_width=3, stroke_fill=(60, 0, 10))
    return np.array(pim.convert('RGB'))
T_FALL = None
def ledge_secs(gt):
    """45-second countdown that starts when Lou lands on the ledge (s07 'forty-five'), compressed to reach 0:01 at s13 'one second left'"""
    a = S0('s07') + W_('s07', 'forty-five', d=3.28); b = S0('s13') + W_('s13', 'one', d=.98)
    if gt < a: return 45
    return max(1, 45 - 44 * (gt - a) / (b - a))
def S0(sh): return TIM['shots'][sh]

def edge_yeller(t, nm, yell_pose, echo, lt, kecho, extra=None, expr='shout', after='shock', cam=None, scale_note=None):
    S = gday(cam or K(min(1, lt / 4), ((-2.2, 2.5, 4.6), (.3, 1.8, -2), 46), ((-1.7, 2.4, 3.9), (.3, 1.8, -2), 46)), sun=(.5, .45, .75), k=1.3, fill=.5)
    canyon_set(S, t)
    yell = lt < kecho
    actor(S, nm, (0, 0, 0), -.45, yell_pose(t) if yell else dict(C.shock_pose(t)), expr if yell else after)
    if extra: extra(S, yell)
    img = warm(done(S, ground_r()), .12)
    return img, S

# ---------------------------------------------------------------- s01 HOOK / COVER
@shot('s01')
def _(u, t, T_):
    kc = W_('s01', 'comment', d=3.49) - .1
    S = gday(((-2.0 + .4 * ease(t / 5), 2.5, 5.2 - 1.2 * ease(t / 5)), (.3, 2.0, -2), 46), sun=(.5, .45, .75), k=1.3, fill=.5)
    canyon_set(S, t)
    actor(S, 'otto', (0, 0, 0), -.45, CUP(t) if .3 < t < 3.0 else C.idle(t), 'shout' if .3 < t < 3.0 else 'happy')
    scarf(S, (0, 0, 0), -.45, 1.86, '#e8202a')
    img = warm(done(S, ground_r()), .12)
    if .3 < t < .62:
        k = 1 - (t - .3) / .32
        img = zoompunch(img, 1 - k, .35); img = flashw(img, .7 * k)
    if t < .3:
        img = BT(img, 'THE ECHO ALWAYS', t + .5, y=.08, fs=76, col=(255, 255, 255), rot=-2)
        img = BT(img, 'TELLS THE TRUTH', t + .5, y=.155, fs=84, col=(255, 220, 50), rot=-2)
        return BT(img, '...EXCEPT MINE', t + .5, y=.23, fs=64, col=(255, 140, 140), rot=-2)
    if t < kc:
        img = echo_text(img, 'THE TRUTH!', t - .45, y=.18)
        return img
    img = BT(img, 'COMMENT WHAT YOUR', t - kc, y=.08, fs=56, col=(255, 255, 255), rot=-2)
    return BT(img, 'ECHO WOULD SAY', t - kc, y=.14, fs=62, col=(255, 220, 50), rot=-2)

# ---------------------------------------------------------------- s02 Bob / s03 mayor / s04 Timmy
def yell_shot(sh, nm, w_echo, d_echo, echo, sticker=None, extra=None, setup=None):
    @shot(sh)
    def _(u, t, T_):
        ke = W_(sh, w_echo, d=d_echo) - .05
        kp = W_(sh, 'the', d=2.5) - .1
        c = cut(t, kp)
        if c == 0:
            S = gday(cface(0, 0, d=lerp(2.9, 2.5, t / max(.5, kp)), fov=36, up=-.15 if nm != 'timmy' else -.35, side=-.6, base=0 if nm != 'timmy' else -.85), sun=(.5, .45, .75), k=1.3, fill=.5)
            canyon_set(S, t)
            actor(S, nm, (0, 0, 0), -.35, CUP(t), 'shout')
            if setup: setup(S, t)
            img = warm(done(S, ground_r()), .12)
            return BT(img, sticker, t, y=.1, fs=80, col=(255, 255, 255), rot=-3) if sticker else img
        lt = t - kp
        img, S = edge_yeller(t, nm, lambda tt: dict(armL=(-.2, .3, .3), armR=(-.2, .3, .3), head=(.1, .3, 0)), echo, lt, 0, extra=lambda S, y: setup and setup(S, t), after='shock')
        return echo_text(img, echo, t - ke, y=.2, fs=78 if len(echo) < 14 else 62)
    return _
yell_shot('s02', 'bob', 'THEY\'RE', 3.79, "SUPERMARKET!", sticker='BEST CAKES!', setup=lambda S, t: chef_hat(S, (0, 0, 0), -.35, 3.25))
yell_shot('s03', 'mayor', 'I', 3.41, "I LOVE MY POOL!", sticker='I LOVE YOU ALL!', setup=lambda S, t: sash_low(S, (0, 0, 0), -.35))
yell_shot('s04', 'timmy', 'HE', 3.11, "HE DID IT.", sticker="I DIDN'T DO IT!")

# ---------------------------------------------------------------- s05 nobody goes near... except me; silence
@shot('s05')
def _(u, t, T_):
    k1 = W_('s05', 'except', d=1.89) - .1; k2 = W_('s05', 'because', d=2.75) - .1
    c = cut(t, k1, k2)
    st = [0, k1, k2][c]; lt = t - st
    if c == 0:
        S = gday(((0, 5.0, 9 - .6 * lt), (0, 1.2, -2), 48), sun=(.5, .45, .75), k=1.3, fill=.5)
        canyon_set(S, t)
        for x in (-2.2, 0, 2.2): S.rs.cap(V(x, 0, -1.5), V(x, 1.1, -1.5), .08, _m('#7a4a2a', .3))
        S.rs.box(V(0, .9, -1.5), V(2.4, .05, .05), _m('#7a4a2a', .3))
        img = warm(done(S, ground_r()), .12)
        return stamp(img, 'DANGER: TRUTH', lt, y=.18, fs=80)
    if c == 1:
        S = gday(cface(0, 0, d=2.6 - .2 * lt, fov=36, up=-.15, side=.5), sun=(.5, .45, .75), k=1.3, fill=.5)
        canyon_set(S, t)
        actor(S, 'otto', (0, 0, 0), .2, C.idle(t), 'smug')
        scarf(S, (0, 0, 0), .2, 1.86, '#e8202a')
        img = warm(done(S, ground_r()), .12)
        return BT(img, 'EXCEPT ME', lt, y=.1, fs=96, col=(255, 220, 50), rot=-4)
    img, S = edge_yeller(t, 'otto', CUP, '', lt, 1.0, extra=lambda S, y: scarf(S, (0, 0, 0), -.45, 1.86, '#e8202a'), after='worry')
    if lt > 1.1:
        img = BT(img, '. . .', lt - 1.1, y=.2, fs=120, col=(255, 255, 255), rot=0)
    if lt > W_('s05', 'nothing', d=4.67) - k2: img = BT(img, '*CRICKETS*', lt - (W_('s05', 'nothing', d=4.67) - k2), y=.3, fs=60, col=(200, 255, 160), rot=-6)
    return img

# ---------------------------------------------------------------- s06 the ground cracks, Lou slips
def crack2d(img, S, k, P0=(-1.5, 0, -.5), P1=(2.5, 0, -1.6)):
    if k <= 0: return img
    rnd = random.Random(4); pts = []
    for i in range(12):
        a = i / 11 * k
        P = V(*P0) * (1 - a) + V(*P1) * a + V(0, 0, rnd.uniform(-.25, .25))
        try: x, y, _ = proj(S, P); pts.append((int(x), int(y)))
        except Exception: pass
    im = img.copy()
    if len(pts) > 1: cv2.polylines(im, [np.array(pts, np.int32)], False, (40, 20, 10), 10, cv2.LINE_AA)
    return im
@shot('s06')
def _(u, t, T_):
    k1 = W_('s06', 'ground', d=1.51) - .1; k2 = W_('s06', 'my', d=2.47) - .1; k3 = W_('s06', 'fell', d=4.03) - .15
    c = cut(t, k1, k2, k3)
    st = [0, k1, k2, k3][c]; lt = t - st
    if c == 0:
        S = gday(((-2.4, 2.6, 5.2 - .3 * lt), (0, 1.6, -1.5), 46), sun=(.5, .45, .75), k=1.3, fill=.5)
        canyon_set(S, t)
        actor(S, 'otto', (-.6, 0, .6), .5, C.idle(t), 'happy'); scarf(S, (-.6, 0, .6), .5, 1.86, '#e8202a')
        actor(S, 'lou', (.9, 0, -.6), -.4, dict(C.walk(lt * 1.2)), 'happy')
        img = warm(done(S, ground_r()), .12)
        return BT(img, 'LOU', lt, y=.12, fs=90, col=(255, 160, 200), rot=4)
    sh = .08 if c >= 1 else 0
    S = gday(((-1.6, 3.6, 5.6), (.4, .9, -1.2), 48), sun=(.5, .45, .75), k=1.3, fill=.5)
    S.cam.pos = S.cam.pos + V(math.sin(t * 60) * sh, math.cos(t * 47) * sh, 0)
    canyon_set(S, t)
    actor(S, 'otto', (-1.0, 0, .6), .5, C.shock_pose(t), 'shock'); scarf(S, (-1.0, 0, .6), .5, 1.86, '#e8202a')
    if c < 3: actor(S, 'lou', (1.4, 0, -.9), -.4, C.shock_pose(t), 'shock')
    img = warm(done(S, ground_r()), .12)
    img = crack2d(img, S, min(1, (t - k1) / .6))
    if c == 1: img = BT(img, 'CRACK!', lt, y=.14, fs=120, col=(255, 230, 60), rot=-6, shake=1)
    if c == 3:
        img = poof(img, min(1, lt / .5), .62, .55, .3, seed=5)
        img = BT(img, 'LOU!!', lt, y=.14, fs=120, col=(255, 90, 90), rot=-6, shake=1)
    return img

# ---------------------------------------------------------------- s07 fog, ledge breaking, 45 s
def ledge_scene(t, cam, lou=True, rope=0.0, rope_len=1.0, crumble=0.0, lou_pose=None, lou_y=0.0):
    S = sc(cam, 'sunset', sun=(.4, .6, .7))
    fog_set(S, t, k=.9)
    LP = V(-1.2, -.5, -3.0)
    S.rs.box(LP + V(0, -.35 - crumble * 1.5, 0), V(1.0, .35, .7), _m('#c87840', .3), Rz(.25 * crumble))
    S.rs.box(V(-2.6, -2.5, -3.6), V(.6, 3.2, 1.2), _m('#b8683a', .3))
    if lou: actor(S, 'lou', LP + V(.1, lou_y, 0), .3, lou_pose or dict(C.shock_pose(t), armL=(-.1, 2.6, .3), armR=(-.1, 2.6, .3)), 'cry' if not lou_pose else 'shock')
    if rope > 0:
        top = V(-1.0, 6.0, -2.6); bot = top + (LP + V(.1, 1.6, 0) - top) * rope * rope_len
        S.rs.cap(top, bot, .05, _m('#d8b878', .3))
    return S
def fog2d(img, t, k=.35):
    H, W = img.shape[:2]; yy, xx = np.mgrid[0:H:8, 0:W:8]
    n = (np.sin(xx * .012 + t * .6) + np.sin(yy * .017 - t * .4) + np.sin((xx + yy) * .008 + t)) / 3
    m = cv2.resize(((n * .5 + .5) * k).astype(np.float32), (W, H))
    return (img.astype(np.float32) * (1 - m[..., None]) + np.array([210, 225, 255], np.float32) * m[..., None]).astype(np.uint8)
@shot('s07')
def _(u, t, T_):
    k1 = W_('s07', 'the', 1, d=2.12) - .1
    c = cut(t, k1); lt = t - (0 if c == 0 else k1)
    gt = S0('s07') + t
    if c == 0:
        S = ledge_scene(t, ((0, 4.2, 4.5 - .4 * lt), (-.6, -.2, -3.5), 50))
        img = fog2d(coldfog(done(S, False), .2), t, .4)
        return timer(img, ledge_secs(gt), t)
    S = ledge_scene(t, ((.6, 1.2, 2.2 - .3 * lt), (-1.1, .5, -3.0), 40), crumble=.05 * math.sin(t * 30))
    img = fog2d(coldfog(done(S, False), .2), t, .3)
    return timer(img, ledge_secs(gt), t)

# ---------------------------------------------------------------- s08 I yelled; the echo answers for the first time
@shot('s08')
def _(u, t, T_):
    k1 = W_('s08', 'and', d=2.1) - .1
    c = cut(t, k1); lt = t - (0 if c == 0 else k1)
    gt = S0('s08') + t
    if c == 0:
        S = sc(cface(0, 0, d=2.4 - .2 * lt, fov=36, up=.35, side=-.4), 'sunset', sun=(.4, .6, .7))
        fog_set(S, t, .7)
        actor(S, 'otto', (0, 0, 0), 0, CUP(t), 'shout'); scarf(S, (0, 0, 0), 0, 1.86, '#e8202a')
        img = coldfog(done(S, ground_r()), .15)
        img = BT(img, 'LOU?!', lt, y=.2, fs=110, col=(255, 255, 255), rot=-4, shake=1)
        return timer(img, ledge_secs(gt), t)
    S = sc(((0, 2.6, 4.4 - .4 * lt), (0, 2.0, -3), 44), 'sunset', sun=(.4, .6, .7))
    fog_set(S, t, .8)
    actor(S, 'otto', (0, 0, 0), .2, C.shock_pose(t), 'shock'); scarf(S, (0, 0, 0), .2, 1.86, '#e8202a')
    img = coldfog(done(S, ground_r()), .15)
    img = sparkles2d(img, lt, n=10, seed=2)
    if lt > 1.2: img = BT(img, 'FIRST TIME EVER', lt - 1.2, y=.24, fs=70, col=(255, 220, 50), rot=-3)
    return timer(img, ledge_secs(gt), t)

# ---------------------------------------------------------------- s09 LEFT. TWELVE METERS. SHE'S SCARED.
def arrow2d(img, k, cx=.3, cy=.5):
    if k <= 0: return img
    H, W = img.shape[:2]; im = img.copy(); x = int(W * cx - 80 * k); y = int(H * cy)
    pts = np.array([[x - 90, y], [x, y - 70], [x, y - 30], [x + 110, y - 30], [x + 110, y + 30], [x, y + 30], [x, y + 70]], np.int32)
    cv2.fillPoly(im, [pts], (255, 220, 50)); cv2.polylines(im, [pts], True, (40, 20, 10), 6, cv2.LINE_AA)
    return im
@shot('s09')
def _(u, t, T_):
    gt = S0('s09') + t
    k2 = W_('s09', 'twelve', d=.62); k3 = W_('s09', "she's", d=1.55)
    c = cut(t, k2 - .05, k3 - .05)
    if c < 2:
        S = ledge_scene(t, ((1.6 - .3 * t, 3.4, 4.0), (-.9, .2, -3.2), 46))
        img = fog2d(coldfog(done(S, False), .2), t, .4 * (1 - min(1, t / 1.2)) + .1)
        img = arrow2d(img, min(1, t / .3), .42, .46) if c == 0 else img
        img = echo_text(img, 'LEFT.' if c == 0 else '12 METERS.', t if c == 0 else t - k2, y=.2, col=(140, 230, 255))
        return timer(img, ledge_secs(gt), t)
    S = ledge_scene(t, ((-.4, 1.2, -1.0), (-1.1, .9, -3.0), 32))
    img = coldfog(done(S, False), .15)
    img = echo_text(img, "SHE'S SCARED.", t - k3, y=.2, col=(140, 230, 255), fs=72)
    return timer(img, ledge_secs(gt), t)

# ---------------------------------------------------------------- s10 Mia, rope, too short
@shot('s10')
def _(u, t, T_):
    k1 = W_('s10', 'we', d=1.75) - .1; k2 = W_('s10', 'it', d=2.76) - .1
    c = cut(t, k1, k2)
    st = [0, k1, k2][c]; lt = t - st
    gt = S0('s10') + t
    if c == 0:
        S = sc(((-1.4, 2.4, 5.4), (lerp(2.5, .3, ease(lt / 1.6)), 1.6, 0), 46), 'sunset', sun=(.4, .6, .7))
        mx = lerp(4.5, .8, eout(min(1, lt / 1.5)))
        actor(S, 'mia', (mx, 0, .3), -1.0, C.run(t) if lt < 1.5 else C.idle(t), 'focus')
        actor(S, 'otto', (-.8, 0, 0), .6, C.idle(t), 'worry'); scarf(S, (-.8, 0, 0), .6, 1.86, '#e8202a')
        img = coldfog(done(S, ground_r()), .12)
        img = BT(img, 'MIA', lt, y=.2, fs=90, col=(200, 140, 255), rot=4)
        return timer(img, ledge_secs(gt), t)
    if c == 1:
        S = ledge_scene(t, ((.8, 3.6, 3.6), (-1.0, 1.0, -3.0), 46), rope=min(1, lt / .6), rope_len=.78)
        img = fog2d(coldfog(done(S, False), .15), t, .15)
        return timer(img, ledge_secs(gt), t)
    S = ledge_scene(t, ((-.4, 2.2, 1.0), (-1.1, 1.6, -3.0), 36), rope=1, rope_len=.78)
    img = coldfog(done(S, False), .15)
    img = stamp(img, 'TOO SHORT', lt, y=.24, fs=100)
    if lt > W_('s10', 'two', d=3.79) - k2: img = BT(img, '-2 M', lt - (W_('s10', 'two', d=3.79) - k2), y=.34, fs=110, col=(255, 90, 90), rot=-4, shake=1)
    return timer(img, ledge_secs(gt), t)

# ---------------------------------------------------------------- s11 ten seconds; "I can't" / "YES YOU CAN"
@shot('s11')
def _(u, t, T_):
    k1 = W_('s11', 'i', d=1.19) - .1; k2 = W_('s11', 'yes', d=4.03) - .2
    c = cut(t, k1, k2)
    st = [0, k1, k2][c]; lt = t - st
    gt = S0('s11') + t
    if c == 0:
        S = ledge_scene(t, ((.3, 1.4, 1.6 - .3 * lt), (-1.1, .8, -3.0), 36), crumble=.1 + .05 * math.sin(t * 40))
        img = coldfog(done(S, False), .15)
        return timer(img, ledge_secs(gt), t)
    S = sc(cface(0, 0, d=lerp(3.2, 2.9, lt / 2.5), fov=36, up=-.25, side=.4), 'sunset', sun=(.4, .6, .7))
    fog_set(S, t, .6)
    actor(S, 'otto', (0, 0, 0), 0, SAD(t) if c == 1 else dict(C.idle(t), head=(-.25, 0, 0)), 'cry' if c == 1 else 'shock')
    scarf(S, (0, 0, 0), 0, 1.86, '#e8202a')
    img = coldfog(done(S, ground_r()), .2 if c == 1 else .05)
    if c == 2:
        img = grade(img, (255, 210, 90), .25 * min(1, lt / .4))
        img = sparkles2d(img, lt, n=14, seed=6)
        img = echo_text(img, 'YES YOU CAN.', lt, y=.17, col=(255, 220, 60), fs=76)
        if lt > W_('s11', 'you', 1, d=5.02) - k2: img = BT(img, 'YOU ALWAYS COULD.', lt - (W_('s11', 'you', 1, d=5.02) - k2), y=.25, fs=58, col=(255, 255, 255), rot=-2)
    return timer(img, ledge_secs(gt), t)

# ---------------------------------------------------------------- s12 scarves, heart meter, pull
@shot('s12')
def _(u, t, T_):
    k1 = W_('s12', 'mia', d=1.68) - .1; k2 = W_('s12', 'every', d=2.88) - .1; k3 = W_('s12', 'we', d=4.67) - .1
    c = cut(t, k1, k2, k3)
    st = [0, k1, k2, k3][c]; lt = t - st
    gt = S0('s12') + t
    if c < 2:
        nm, col, yaw = ('otto', '#e8202a', .3) if c == 0 else ('mia', '#9a5ae0', -.3)
        S = sc(cface(0, 0, d=3.0, fov=36, up=-.6, side=.5 if c == 0 else -.5, base=0 if c == 0 else -.4), 'sunset', sun=(.4, .6, .7))
        actor(S, nm, (0, 0, 0), yaw, dict(armL=(-1.3, .3, 1.0 + .4 * math.sin(t * 14)), armR=(-1.3, .3, 1.0 + .4 * math.sin(t * 14 + 1))), 'focus')
        h = 1.86 if c == 0 else 1.5
        scarf(S, (0, 0, 0), yaw, h, col, tail=.3 + .4 * min(1, lt / .8))
        S.rs.cap(V(-1.5, 1.05, .7), V(1.5, 1.0, .7), .05, _m('#d8b878', .3))
        img = done(S, ground_r())
        return timer(img, ledge_secs(gt), t)
    k = min(1, (t - k2) / max(.5, (S0('s13') - S0('s12')) - (k2) + 1.2))
    S = sc(((0, 1.9, 5.4 - .3 * lt), (0, 1.5, 0), 46), 'sunset', sun=(.4, .6, .7), shake=.05 if c == 3 else 0, lt=lt)
    fog_set(S, t, .5)
    for i, (nm, x, col, h) in enumerate((('otto', -.7, '#e8202a', 1.86), ('mia', .7, '#9a5ae0', 1.5))):
        p = PULL(t + i * .3) if c == 3 else dict(armL=(-1.4, .25, .3), armR=(-1.4, .25, .3))
        actor(S, nm, (x, 0, -.4), 0, p, 'shout' if c == 3 else 'focus')
        scarf(S, (x, 0, -.4), 0, h, col)
    S.rs.cap(V(0, 1.3, 2.4), V(0, 1.25, -1.6), .05, _m('#d8b878', .3))
    S.rs.cap(V(0, 1.28, .9), V(0, 1.28, 1.6), .07, _m('#e8202a', .4)); S.rs.cap(V(0, 1.28, 1.6), V(0, 1.27, 2.3), .07, _m('#9a5ae0', .4))
    img = warm(done(S, ground_r()), .1)
    img = heart_meter(img, .15 + .85 * k, t)
    if c == 3: img = BT(img, 'PULL!', lt, y=.24, fs=130, col=(255, 230, 60), rot=-6, shake=1)
    return timer(img, ledge_secs(gt), t)

# ---------------------------------------------------------------- s13 one second left; ledge falls; we didn't
@shot('s13')
def _(u, t, T_):
    k1 = W_('s13', 'the', d=2.03) - .1; k2 = W_('s13', 'we', d=3.06) - .1
    c = cut(t, k1, k2)
    st = [0, k1, k2][c]; lt = t - st
    gt = S0('s13') + t
    if c == 0:
        S = ledge_scene(t, ((-.3, 1.4, 1.2), (-1.1, 1.2, -3.0), 34), rope=1, rope_len=.98, lou_pose=dict(armL=(-.2, 2.8, .1), armR=(-.2, 2.8, .1)), lou_y=.05 * math.sin(t * 9))
        img = coldfog(done(S, False), .12)
        img = BT(img, 'GRAB IT!', lt, y=.25, fs=100, col=(255, 255, 255), rot=-4, shake=1)
        return timer(img, ledge_secs(gt), t)
    if c == 1:
        S = ledge_scene(t, ((.6, 3.2, 3.4), (-1.1, .3, -3.0), 46), lou=False, rope=1, rope_len=.98, crumble=min(1, lt / .6))
        actor(S, 'lou', V(-1.1, -.45 + 1.6 * eout(min(1, lt / .9)), -3.0), .3, dict(armL=(-.2, 2.8, .1), armR=(-.2, 2.8, .1)), 'shock')
        img = fog2d(coldfog(done(S, False), .12), t, .15)
        return BT(img, 'CRASH', lt, y=.28, fs=120, col=(255, 230, 60), rot=-6, shake=1)
    S = gday(((0, 2.4, 5.4 - .3 * lt), (0, 1.6, -1), 44), sun=(.5, .45, .75), k=1.25, fill=.5)
    canyon_set(S, t)
    actor(S, 'otto', (-.9, 0, 0), .3, C.jumpjoy(t), 'happy'); scarf(S, (-.9, 0, 0), .3, 1.86, '#e8202a')
    actor(S, 'lou', (.1, 0, .2), 0, C.jumpjoy(t + .3), 'happy')
    actor(S, 'mia', (1.1, 0, -.1), -.3, C.cheer(t), 'happy'); scarf(S, (1.1, 0, -.1), -.3, 1.5, '#9a5ae0')
    img = warm(done(S, ground_r()), .18)
    img = sparkles2d(img, lt, n=18, seed=3)
    return BT(img, 'SAVED!', lt, y=.12, fs=120, col=(255, 230, 60), rot=-5)

# ---------------------------------------------------------------- s14 hug + whisper
@shot('s14')
def _(u, t, T_):
    k1 = W_('s14', 'your', d=1.44) - .1
    c = cut(t, k1); lt = t - (0 if c == 0 else k1)
    S = gday(((.2 - .2 * lt, 2.0, 6.4 - .3 * lt), (0, 1.35, 0), 44) if c == 0 else ((.5, 1.9, 5.4 - .2 * lt), (0, 1.4, 0), 40),
             sun=(.5, .45, .75), k=1.2, fill=.55)
    canyon_set(S, t)
    actor(S, 'otto', (-.45, 0, 0), PI / 2 - .3, HUG(t), 'cry')
    scarf(S, (-.45, 0, 0), PI / 2 - .3, 1.86, '#e8202a')
    actor(S, 'lou', (.42, 0, .05), -PI / 2 + .3, HUG(t), 'smile')
    img = warm(done(S, ground_r()), .25)
    if c == 0: return BT(img, '<3', lt, y=.08, fs=100, col=(255, 110, 170), rot=-6)
    return img

# ---------------------------------------------------------------- s15 "I'm glad I have a big brother" / silence (hold)
@shot('s15')
def _(u, t, T_):
    k1 = W_('s15', 'and', d=3.5) - .15; k2 = W_('s15', 'because', d=4.95) - .1; ky = W_('s15', "i'm", d=1.77) - .05
    c = cut(t, k1, k2)
    st = [0, k1, k2][c]; lt = t - st
    if c == 0:
        img, S = edge_yeller(t, 'lou', CUP, '', lt, 99, expr='shout', cam=((-1.4, 1.9, 3.8 - .3 * lt), (.2, 1.3, -2), 44))
        if t < ky: return BT(img, 'LOU', t, y=.1, fs=80, col=(255, 160, 200), rot=3)
        img = BT(img, "I'M GLAD I HAVE", t - ky, y=.09, fs=66, col=(255, 255, 255), rot=-2)
        return BT(img, 'A BIG BROTHER!', t - ky - .25, y=.16, fs=76, col=(255, 160, 200), rot=-2)
    if c == 1:
        S = gday(((0, 3.0, 6.5 - .5 * lt), (0, 2.4, -8), 44), sun=(.5, .45, .75), k=1.2, fill=.55)
        canyon_set(S, t)
        img = warm(done(S, ground_r()), .22)
        return BT(img, '. . .', lt + .3, y=.22, fs=130, col=(255, 255, 255), rot=0)
    S = gday(((.1, 2.0, 5.6 - .3 * lt), (.1, 1.5, 0), 42), sun=(.5, .45, .75), k=1.2, fill=.55)
    canyon_set(S, t)
    actor(S, 'otto', (-.5, 0, 0), .2, dict(C.idle(t), head=(-.1, 0, 0)), 'smile')
    scarf(S, (-.5, 0, 0), .2, 1.86, '#e8202a')
    actor(S, 'lou', (.75, 0, -.2), -.3, C.idle(t, 1), 'happy')
    return warm(done(S, ground_r()), .25)

# ---------------------------------------------------------------- s16 Timmy tag + laugh, loops to s01
@shot('s16')
def _(u, t, T_):
    ke = W_('s16', 'the', d=2.12) - .1
    c = cut(t, ke); lt = t - (0 if c == 0 else ke)
    if c == 0:
        S = gday(cface(0, 0, d=2.6, fov=36, up=-.35, side=-.6, base=-.85), sun=(.5, .45, .75), k=1.3, fill=.5)
        canyon_set(S, t)
        actor(S, 'timmy', (0, 0, 0), -.35, CUP(t), 'smug')
        img = warm(done(S, ground_r()), .12)
        return BT(img, "I'M A GOOD PERSON!", lt, y=.1, fs=62, col=(255, 255, 255), rot=-3)
    img, S = edge_yeller(t, 'timmy', CUP, '', lt, 0, after='shock')
    for i in range(4):
        img = echo_text(img, 'HA', lt - .25 * i, y=.14 + .07 * i, col=(255, 230, 60), fs=90 - i * 10, src=(.2 + .2 * i, .4))
    return img
