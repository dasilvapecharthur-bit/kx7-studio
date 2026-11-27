
# =============================================================== EP11 "THE REFLECTION THAT'S ONE SECOND LATE" (horror)
C.CAST['otto_r'] = dict(C.CAST['otto'], skin='#cfdcec')
EYE_H['otto_r'] = 2.5
def ground_room(col='#4a3a5a'): return plaza_fn(col, col, col, ext=1000, size=2.0)
def mirrored(pose):
    p = dict(pose)
    if 'armL' in pose or 'armR' in pose:
        p['armL'], p['armR'] = pose.get('armR', (0, .15, .1)), pose.get('armL', (0, .15, .1))
    return p
MZ = -1.6   # mirror plane z
def mirror_room(S, t, wall='#2a2f5a', mx=0.0, mw=1.2, mh=1.35, my=1.9, room=True, fog=0.0):
    w = 6.0
    S.rs.box(V(0, (my - mh) / 2, MZ - .1), V(w, (my - mh) / 2, .1), _m(wall, .3))
    S.rs.box(V(0, (my + mh + 6.0) / 2, MZ - .1), V(w, (6.0 - my - mh) / 2, .1), _m(wall, .3))
    S.rs.box(V(mx - mw - (w - mw) / 2 - .01, my, MZ - .1), V((w - mw) / 2 - .5 + .5, mh, .1), _m(wall, .3))
    S.rs.box(V(mx + mw + (w - mw) / 2 + .01, my, MZ - .1), V((w - mw) / 2, mh, .1), _m(wall, .3))
    for dx, dy, ex, ey in ((0, mh, mw + .12, .1), (0, -mh, mw + .12, .1), (-mw, 0, .1, mh), (mw, 0, .1, mh)):
        S.rs.box(V(mx + dx, my + dy, MZ + .02), V(ex, ey, .07), _m('#c9a24a', .7))
    if room:   # the room inside the mirror (reflected)
        S.rs.box(V(0, 3, MZ - 5.2), V(6, 3, .1), _m(wall, .3))
        S.rs.box(V(0, -.02, MZ - 2.6), V(6, .02, 2.6), _m('#4a3a5a', .2))
def refl(S, nm, pos, yaw, pose, expr, ex=None, **kw):
    """character + its reflection behind the mirror plane"""
    P = np.asarray(pos, f32)
    ch(S, nm, P, yaw, pose, expr, ex=ex, **kw)
def reflection(S, nm, pos, yaw, pose, expr, **kw):
    P = np.asarray(pos, f32); R = V(P[0], P[1], 2 * MZ - P[2])
    ch(S, nm, R, PI - yaw, mirrored(pose), expr, **kw)
def mirror_fog(img, S, k, word=None, mx=0.0, mw=1.2, mh=1.35, my=1.9):
    if k <= 0: return img
    try:
        x0, y0, _ = proj(S, V(mx - mw, my + mh, MZ)); x1, y1, _ = proj(S, V(mx + mw, my - mh, MZ))
    except Exception: return img
    x0, x1 = sorted((int(x0), int(x1))); y0, y1 = sorted((int(y0), int(y1)))
    im = img.copy(); H, W = im.shape[:2]
    x0, x1, y0, y1 = max(0, x0), min(W, x1), max(0, y0), min(H, y1)
    if x1 - x0 < 4 or y1 - y0 < 4: return img
    reg = im[y0:y1, x0:x1].astype(np.float32)
    reg = cv2.GaussianBlur(reg, (0, 0), 9) * (1 - .6 * k) + np.array([215, 225, 235], np.float32) * .6 * k
    im[y0:y1, x0:x1] = reg.astype(np.uint8)
    if word:
        pim = Image.fromarray(im); d = ImageDraw.Draw(pim)
        fs = max(18, int((x1 - x0) / max(4, len(word)) * 1.3))
        d.text(((x0 + x1) // 2, (y0 + y1) // 2), word, font=fnt(fs), fill=(120, 20, 30), anchor='mm')
        im = np.array(pim)
    return im
def creepy(img, k=.3): return grade(img, (70, 110, 200), k)
def clock_hud(img, mins, t, y=.075):
    pim = Image.fromarray(img).convert('RGBA'); d = ImageDraw.Draw(pim); W, H = pim.size
    box = (W // 2 - 150, int(H * y) - 50, W // 2 + 150, int(H * y) + 50)
    d.rounded_rectangle(box, 18, fill=(10, 10, 14, 235), outline=(255, 40, 40), width=4)
    blink = int(t * 2) % 2
    d.text((W // 2, int(H * y)), "3%s%02d" % (':' if blink else ' ', mins), font=fb(64), fill=(255, 50, 50), anchor='mm')
    return np.array(pim.convert('RGB'))
def footprints(img, S, k, n=6):
    im = img.copy()
    for i in range(int(n * k)):
        z = MZ + .3 + i * .45; x = -.15 + (.3 if i % 2 else 0)
        try: px, py, d = proj(S, V(x, .01, z))
        except Exception: continue
        r = max(4, int(110 / max(d, 1)))
        cv2.ellipse(im, (int(px), int(py)), (r, int(r * .45)), 0, 0, 360, (40, 50, 70), -1, cv2.LINE_AA)
    return im
def otto_r_eyes(img, S, pos, yaw, k=1.0):
    return eyes2d(img, S, pos, yaw, 2.5, 1.0, k, sz=.8, col=(255, 255, 255))

# ---------------------------------------------------------------- s01 HOOK / COVER: reflection smiles, Otto doesn't
@shot('s01')
def _(u, t, T_):
    S = sc(((-1.2 + .3 * ease(t / 5), 2.4, 4.4 - .6 * ease(t / 5)), (.4, 1.9, MZ), 46), 'night', sun=(.3, .6, .7))
    mirror_room(S, t)
    ch(S, 'otto', (1.3, 0, -.5), PI + .35, C.idle(t), 'worry')
    reflection(S, 'otto_r', (1.3, 0, -.5), PI + .35, C.idle(t - .6), 'smug' if t > .3 else 'worry')
    img = creepy(out(S, ground_room()), .25)
    if .3 < t < .6:
        k = 1 - (t - .3) / .3
        img = zoompunch(img, 1 - k, .35); img = flashw(img, .6 * k); img = glitch(img, 1, seed=int(t * 60))
    if t < W_('s01', 'everyone', d=2.6):
        img = BT(img, "MY REFLECTION", t + .5, y=.08, fs=78, col=(255, 255, 255), rot=-2)
        return BT(img, "ISN'T ME", t + .5, y=.155, fs=96, col=(255, 70, 70), rot=-2)
    return BT(img, '...EXCEPT MINE', t - W_('s01', 'everyone', d=2.6), y=.1, fs=80, col=(255, 70, 70), rot=-3)

# ---------------------------------------------------------------- s02 Pepper / s03 Bob: perfect copies
def perfect_shot(sh, nm, pose_fn, wall, extra=None):
    @shot(sh)
    def _(u, t, T_):
        kp = W_(sh, 'perfect', d=2.6) - .1
        S = sc(((-1.2 + .3 * t / 3, 2.3, 4.4), (.4, 1.8, MZ), 46), 'morning', sun=(.3, .6, .7))
        mirror_room(S, t, wall=wall)
        p = pose_fn(t)
        ch(S, nm, (1.3, 0, -.5), PI + .35, p, 'smile')
        reflection(S, nm, (1.3, 0, -.5), PI + .35, p, 'smile')
        if extra: extra(S, t)
        img = out(S, ground_room('#d8c0a0'))
        return stamp(img, 'PERFECT', t - kp, y=.15, fs=110, col=(60, 200, 90)) if t > kp else img
    return _
perfect_shot('s02', 'pepper', lambda t: WAVE(t), '#f2b8c8')
def bob_extra(S, t):
    chef_hat(S, (1.3, 0, -.5), PI + .35, 3.25)
    R = V(1.3, 0, 2 * MZ + .5); chef_hat(S, R, -.35, 3.25)
perfect_shot('s03', 'bob', lambda t: dict(armR=(-.3, 2.5, 1.6 + .2 * math.sin(t * 6)), armL=(0, .15, .1)), '#c8e0f0', extra=bob_extra)

# ---------------------------------------------------------------- s04 one second late; it smiled
@shot('s04')
def _(u, t, T_):
    k1 = W_('s04', 'and', d=1.9) - .1
    c = cut(t, k1); lt = t - (0 if c == 0 else k1)
    if c == 0:
        S = sc(((-1.1, 2.4, 4.4 - .2 * lt), (.4, 1.9, MZ), 46), 'night', sun=(.3, .6, .7))
        mirror_room(S, t)
        pz = lambda tt: dict(armR=(-.3, 2.4, .4 + .5 * math.sin(tt * 3)), armL=(0, .15, .1))
        ch(S, 'otto', (1.3, 0, -.5), PI + .35, pz(t), 'worry')
        reflection(S, 'otto_r', (1.3, 0, -.5), PI + .35, pz(t - 1.0), 'neutral')
        img = creepy(out(S, ground_room()), .2)
        return BT(img, '1 SECOND LATE', lt, y=.12, fs=86, col=(255, 255, 255), rot=-3)
    S = sc(((.2, 2.5, 1.4 - .3 * lt), (0, 2.4, MZ - 2), 36), 'night', sun=(.3, .6, .7))
    mirror_room(S, t)
    reflection(S, 'otto_r', (.0, 0, .3), PI, C.idle(t), 'smug' if lt > .8 else 'neutral')
    img = creepy(out(S, ground_room()), .3)
    if lt > .8: img = otto_r_eyes(img, S, V(0, 0, 2 * MZ - .3), 0.0, min(1, (lt - .8) / .4))
    return img

# ---------------------------------------------------------------- s05 3 AM, all mirrors fog: SWITCH
@shot('s05')
def _(u, t, T_):
    k1 = W_('s05', 'every', d=1.2) - .1; k2 = W_('s05', 'and', d=2.9) - .1
    c = cut(t, k1, k2); lt = t - [0, k1, k2][c]
    if c == 0:
        S = sc(((.2, 1.5, 1.6 - .3 * lt), (0, 1.2, -.3), 36), 'night')
        S.rs.box(V(0, .55, -.5), V(1.2, .55, .6), _m('#3a2a2a', .4))
        clock_digital(S, (0, 1.32, -.3), '3:00')
        S.rs.box(V(0, 3, -1.4), V(4, 3, .1), _m('#1a1d3a', .3))
        return creepy(out(S, ground_room()), .2)
    wall = ['#f2b8c8', '#c8e0f0', '#2a2f5a'][int(lt / .7) % 3] if c == 1 else '#2a2f5a'
    S = sc(((.6, 2.2, 3.2 - .4 * lt), (0, 1.9, MZ), 40), 'night', sun=(.3, .6, .7))
    mirror_room(S, t, wall=wall)
    img = creepy(out(S, ground_room()), .3)
    img = mirror_fog(img, S, min(1, lt / .6), 'SWITCH' if c == 2 else None)
    return BT(img, 'SWITCH', lt - .5, y=.15, fs=110, col=(255, 60, 60), rot=-4, shake=1) if c == 2 and lt > .5 else img

# ---------------------------------------------------------------- s06 Mia at the window
@shot('s06')
def _(u, t, T_):
    k1 = W_('s06', 'otto', d=1.5) - .1
    c = cut(t, k1); lt = t - (0 if c == 0 else k1)
    S = sc(((-1.0 + .3 * c, 2.3, -3.8 + .3 * lt), (0, 2.1, 0), 42), 'night', sun=(.3, .6, .7))
    window_wall(S, 0, -.6, '#3a3f7a', win=(0, 2.3, 1.1, .95))
    S.rs.box(V(0, 3, 3.0), V(4, 3, .1), _m('#2a2f5a', .3))
    ch(S, 'mia', (0, .2, .6), PI, dict(armR=(-1.4, .4, .9 + .5 * math.sin(t * 16)), armL=(0, .15, .1)) if c == 0 else C.shock_pose(t), 'worry' if c == 0 else 'shock')
    img = creepy(out(S, ground_room('#2a2a40')), .25)
    if c == 0: return BT(img, 'KNOCK KNOCK', lt, y=.12, fs=80, col=(255, 255, 255), rot=-4)
    return speech(img, 'IT KNOCKED ON MY DOOR', lt, cx=.5, cy=.18, fs=50)

# ---------------------------------------------------------------- s07 not in my mirror; wet footprints
@shot('s07')
def _(u, t, T_):
    k1 = W_('s07', 'just', d=1.7) - .1; k2 = W_('s07', 'and', d=2.9) - .1
    c = cut(t, k1, k2); lt = t - [0, k1, k2][c]
    if c < 2:
        S = sc(((-1.1, 2.4, 4.4 - .3 * lt), (.4, 1.9, MZ), 46), 'night', sun=(.3, .6, .7))
        mirror_room(S, t)
        ch(S, 'otto', (1.3, 0, -.5), PI + .35, C.shock_pose(t), 'shock')
        img = creepy(out(S, ground_room()), .3)
        return BT(img, 'EMPTY', lt, y=.12, fs=100, col=(255, 255, 255), rot=-4) if c == 1 else img
    S = sc(((.0, 3.4, 2.8 - .3 * lt), (0, .2, MZ + .5), 46), 'night', sun=(.3, .6, .7))
    mirror_room(S, t)
    img = creepy(out(S, ground_room()), .3)
    return footprints(img, S, min(1, lt / 1.2))

# ---------------------------------------------------------------- s08 3:13 ... at 3:15 it stays out forever
@shot('s08')
def _(u, t, T_):
    k1 = W_('s08', 'mia', d=1.4) - .1
    c = cut(t, k1); lt = t - (0 if c == 0 else k1)
    if c == 0:
        S = sc(((.2, 1.5, 1.4 - .2 * lt), (0, 1.25, -.3), 32), 'night')
        S.rs.box(V(0, .55, -.5), V(1.2, .55, .6), _m('#3a2a2a', .4))
        clock_digital(S, (0, 1.32, -.3), '3:13')
        S.rs.box(V(0, 3, -1.4), V(4, 3, .1), _m('#1a1d3a', .3))
        return clock_hud(creepy(out(S, ground_room()), .2), 13, t)
    S = sc(cface(0, 0, d=lerp(2.6, 2.3, lt / 2), fov=36, up=-.4, base=-.45), 'night', sun=(.3, .6, .7))
    S.rs.box(V(0, 3, -1.6), V(4, 3, .1), _m('#2a2f5a', .3))
    ch(S, 'mia', (0, 0, 0), 0, C.idle(t), 'worry')
    img = creepy(out(S, ground_room()), .3)
    img = BT(img, 'FOREVER', lt - 1.0, y=.24, fs=100, col=(255, 60, 60), rot=-4) if lt > 1.0 else img
    return clock_hud(img, 13, t)

# ---------------------------------------------------------------- s09 street, last lamp, it waves at mom's window
@shot('s09')
def _(u, t, T_):
    k1 = W_('s09', 'wearing', d=1.9) - .1; k2 = W_('s09', 'waving', d=3.2) - .1
    c = cut(t, k1, k2); lt = t - [0, k1, k2][c]
    eyes = []
    S = sc([((0, 3.2, 10 - .8 * lt), (0, 1.8, 0), 44), ((1.6, 2.4, 3.6), (0, 2.2, 0), 38), ((-2.2, 2.2, 3.4 - .2 * lt), (0, 2.0, 0), 42)][c], 'night', sun=(.25, .55, .8))
    night_set(S, t)
    lamp_post(S, 1.2, -.4, 1.0)
    ch(S, 'otto_r', (0, 0, 0), [PI - .3, PI - .9, -.6][c], WAVE(t) if c == 2 else C.idle(t), 'smug')
    if c == 0:
        ch(S, 'otto', (-.9, 0, 3.6), PI, C.walk(lt * .6, .6, .3), 'shock'); ch(S, 'mia', (.9, 0, 4.0), PI, C.walk(lt * .6 + .3, .6, .3), 'worry')
    img = nightg(out(S, ground_n()), .15)
    img = lamp_glow2d(img, S, 1.2, -.4, 1.0)
    if c == 2: img = otto_r_eyes(img, S, (0, 0, 0), -.6)
    img = BT(img, 'MY BEANIE', lt, y=.14, fs=86, col=(120, 230, 120), rot=-4) if c == 1 else img
    return clock_hud(img, 14, t)

# ---------------------------------------------------------------- s10 hand mirror: look at yourself
@shot('s10')
def _(u, t, T_):
    k1 = W_('s10', 'i', d=1.6) - .1; k2 = W_('s10', 'it', d=3.2) - .1; k3 = W_('s10', 'and', d=3.8) - .1
    c = cut(t, k1, k2, k3); lt = t - [0, k1, k2, k3][c]
    if c < 2:
        S = sc(((0, 2.4, 6.2), (-.1, 1.6, 0), 44), 'night', sun=(.25, .55, .8))
        night_set(S, t)
        ch(S, 'mia', (-.9, 0, .6), PI / 2 + .3, dict(armR=(-1.5, .3, 0), armL=(0, .15, .1)), 'focus')
        S.rs.cap(V(-.35, 1.32, .95), V(-.33, 1.32, 1.0), .28, _m('#dfe8f5', .95, .3))
        ch(S, 'otto', (1.0, 0, .8), -.6, CUP(t) if c == 1 else C.idle(t), 'shout' if c == 1 else 'focus')
        img = nightg(out(S, ground_n()), .15)
        return BT(img, 'LOOK AT YOURSELF!', lt, y=.14, fs=70, col=(255, 255, 255), rot=-3, shake=1) if c == 1 else img
    s_ = 1.0 if c == 2 else max(.05, 1 - lt / .8)
    S = sc(((.4, 2.2, 3.6), (0, 2.0, 0), 40), 'night', sun=(.25, .55, .8), shake=.06 if c == 3 else 0, lt=lt)
    night_set(S, t)
    lamp_post(S, 1.2, -.4, 1.0)
    ch(S, 'otto_r', (lerp(0, -1.0, 1 - s_), 0, 0), .3, C.shock_pose(t) if c == 3 else C.idle(t), 'shock' if c == 3 else 'neutral', sc=s_)
    img = nightg(out(S, ground_n()), .15)
    img = lamp_glow2d(img, S, 1.2, -.4, 1.0)
    if c == 3:
        img = flashw(img, .5 * max(0, 1 - lt / .4))
        img = BT(img, 'AAAAH!', lt, y=.14, fs=120, col=(255, 60, 60), rot=-5, shake=1)
    return clock_hud(img, 14, t)

# ---------------------------------------------------------------- s11 covered mirrors, safe
@shot('s11')
def _(u, t, T_):
    S = sc(((1.3 - .2 * t, 2.4, 3.4), (-.2, 1.9, MZ), 44), 'morning', sun=(.3, .6, .7))
    mirror_room(S, t, room=False)
    S.rs.box(V(0, 1.9, MZ + .15), V(1.25, 1.55, .05), _m('#f4f0e6', .2))
    ch(S, 'otto', (.8, 0, .3), -.3, dict(C.idle(t), armL=(-.1, .4, .3), armR=(-.1, .4, .3)), 'happy')
    img = out(S, ground_room('#c89a6a'))
    return stamp(img, 'SAFE', t - W_('s11', 'safe', d=2.0), y=.16, fs=120, col=(60, 200, 90)) if t > W_('s11', 'safe', d=2.0) else img

# ---------------------------------------------------------------- s12 "why did you come home twice?"
@shot('s12')
def _(u, t, T_):
    k1 = W_('s12', 'otto', d=1.6) - .1; k2 = W_('s12', 'twice', d=3.0) - .2
    c = cut(t, k1, k2); lt = t - [0, k1, k2][c]
    S = sc([((.4, 2.6, 6.2), (0, 1.8, -.5), 44), cface(0, 0, d=2.8, fov=36, up=-.15, side=.4), ((-.4, 2.6, 7.2 - .5 * lt), (.6, 1.9, -1.5), 44)][c], 'morning', sun=(.3, .6, .7))
    S.rs.box(V(0, 3, -3.2), V(5, 3, .1), _m('#f2d8a8', .3))
    S.rs.box(V(1.8, 1.6, -3.05), V(.7, 1.6, .05), _m('#6a3a24', .3))
    if c != 1: ch(S, 'mom', (-.8 if c == 0 else -1.6, 0, -.6), .5, dict(SPEECH(t), **talk(t)), 'neutral')
    ch(S, 'otto', (0, 0, 0) if c == 1 else ((.7, 0, .8) if c == 0 else (-.3, 0, 1.0)), 0 if c == 1 else -.6, C.idle(t) if c < 2 else C.shock_pose(t), 'smile' if c < 2 else 'shock')
    if c == 2: ch(S, 'otto_r', (1.8, 0, -2.6), -.2, WAVE(t), 'smug')
    img = out(S, ground_room('#c89a6a'))
    if c == 2:
        img = otto_r_eyes(img, S, (1.8, 0, -2.6), -.2, min(1, lt / .5))
        img = BT(img, 'TWICE?!', lt, y=.12, fs=120, col=(255, 60, 60), rot=-5, shake=1)
    return img

# ---------------------------------------------------------------- s13 CTA, it looks at you
@shot('s13')
def _(u, t, T_):
    S = sc(cface(0, 0, d=lerp(3.0, 2.3, t / 4), fov=36, up=-.15), 'night', sun=(.3, .6, .7))
    S.rs.box(V(0, 3, -1.6), V(4, 3, .1), _m('#1a1d3a', .3))
    ch(S, 'otto_r', (0, 0, 0), 0, C.idle(t), 'smug')
    img = creepy(out(S, ground_room()), .35)
    img = otto_r_eyes(img, S, (0, 0, 0), 0)
    img = BT(img, 'LIKE BEFORE YOURS', t, y=.08, fs=64, col=(255, 255, 255), rot=-2)
    img = BT(img, 'BLINKS FIRST', t - .2, y=.145, fs=76, col=(255, 70, 70), rot=-2)
    kc = W_('s13', 'comment', d=2.0)
    return BT(img, 'CHECK YOUR MIRROR?', t - kc, y=.24, fs=60, col=(255, 220, 50), rot=-2) if t > kc else img
