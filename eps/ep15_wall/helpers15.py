# =============================================================== EP15 "THE PRESENT" (old bright engine, HQ)
C.CAST['sis'] = C.CAST.get('sis', C.CAST['otto'])
SNOW = lambda: plaza_fn('#f4f8ff', '#e6eefa', '#f4f8ff', ext=1000, size=2.0)
def floor_r(col='#c88f5a'): return plaza_fn(col, col, col, ext=1000, size=2.0)
def snowfx(img, t, n=70, seed=1, sz=3):
    H, W = img.shape[:2]; r = np.random.RandomState(seed); im = img.copy()
    xs = r.rand(n) * W; ys = r.rand(n) * H; sp = 90 + r.rand(n) * 140; sw = r.rand(n) * 6
    for i in range(n):
        x = int((xs[i] + 30 * math.sin(t * 1.5 + sw[i])) % W); y = int((ys[i] + sp[i] * t) % H)
        cv2.circle(im, (x, y), int(sz * (.6 + r.rand())), (255, 255, 255), -1, cv2.LINE_AA)
    return im
def cyan(img, k=.2): return grade(img, (90, 210, 255), k)
def dark(img, k=.3): return grade(img, (20, 30, 90), k)
def shk(cam, amp, t):
    if amp <= 0: return cam
    a, b, f = cam
    d = V(amp * math.sin(t * 47), amp * .7 * math.sin(t * 61 + 1), amp * math.sin(t * 53 + 2))
    return (tuple(np.asarray(a, f32) + d), tuple(np.asarray(b, f32) + d * .4), f)
def tree(S, x, z, s=1.0, lit=1.0, t=0.0, snow=False):
    S.rs.cap(V(x, 0, z), V(x, .7 * s, z), .22 * s, _m('#6a3a1c', .4))
    for k, (y, r, h) in enumerate(((.5, 1.25, .55), (1.1, 1.0, .5), (1.65, .75, .45), (2.1, .5, .4))):
        S.rs.ell(V(x, y * s + .45 * s, z), V(r * s, h * s, r * s), _m('#2f9a4a' if not snow else '#e8f4ff', .35))
    S.rs.ell(V(x, 2.65 * s, z), V(.2 * s, .2 * s, .2 * s), _m('#ffd23f', .3, .8 * lit))
    cols = ('#ff3b3b', '#fff27a', '#47b4ff', '#ff6fd0', '#7dff8a')
    for i in range(16):
        a = i * 2.4 + .4; yy = .7 + (i % 8) * .24; rr = (1.15 - yy * .36) * s * .92
        on = lit * (.55 + .45 * math.sin(t * 5 + i * 1.7)) if lit < 1.01 else lit
        S.rs.ell(V(x + rr * math.cos(a), yy * s + .5 * s, z + rr * math.sin(a) + .05), V(.09 * s, .09 * s, .09 * s), _m(cols[i % 5], .3, max(0, on)))
def gift(S, x, z, col='#d8202a', s=1.0, lid=0.0, rib=1.0, y=0.0, bow=1.0, rc='#ffcf3f'):
    w = .55 * s; h = .5 * s
    S.rs.box(V(x, y + h / 2 + .02, z), V(w, h / 2, w), _m(col, .3))
    S.rs.box(V(x, y + h / 2 + .02, z), V(w * 1.03, h / 2 * 1.03, w * .16 * rib), _m(rc, .4))
    S.rs.box(V(x, y + h / 2 + .02, z), V(w * .16 * rib, h / 2 * 1.03, w * 1.03), _m(rc, .4))
    R = Rz(-.9 * lid)
    S.rs.box(V(x - lid * w * .9, y + h + .06 * s + lid * w * 1.1, z), V(w * 1.08, .06 * s, w * 1.08), _m(col, .3), R)
    if bow > 0:
        by = y + h + .2 * s + lid * w * 1.2; bx = x - lid * w
        S.rs.ell(V(bx - .13 * s, by, z), V(.15 * s, .1 * s, .1 * s), _m(rc, .3), Rz(.4)); S.rs.ell(V(bx + .13 * s, by, z), V(.15 * s, .1 * s, .1 * s), _m(rc, .3), Rz(-.4))
def tagcard(S, x, y, z, col='#fffbe8'): S.rs.box(V(x, y, z), V(.2, .13, .015), _m(col, .3))
def globe(S, p, s=1.0, t=0.0, glow=1.0, up=1.0):
    P = np.asarray(p, f32)
    S.rs.cap(P, P + V(0, .12 * s, 0), .62 * s, _m('#6b3d1c', .3)); S.rs.cap(P + V(0, .12 * s, 0), P + V(0, .2 * s, 0), .66 * s, _m('#e8c040', .3))
    S.rs.ell(P + V(0, .34 * s, 0), V(.52 * s, .12 * s, .52 * s), _m('#f4f8ff', .3))
    S.rs.box(P + V(-.12 * s, .62 * s, .02), V(.17 * s, .16 * s, .17 * s), _m('#d9742a', .3, .25 * glow))
    S.rs.ell(P + V(-.12 * s, .86 * s, .02), V(.24 * s, .14 * s, .24 * s), _m('#b8321e', .3))
    S.rs.ell(P + V(.22 * s, .66 * s, .08), V(.12 * s, .26 * s, .12 * s), _m('#2f9a4a', .3))
    S.rs.ell(P + V(.02 * s, .5 * s, .26), V(.05 * s, .1 * s, .05 * s), _m('#2a4a8a', .3)); S.rs.ell(P + V(.02 * s, .63 * s, .26), V(.05 * s, .05 * s, .05 * s), _m('#f2c9a0', .3)); S.rs.ell(P + V(.02 * s, .69 * s, .26), V(.06 * s, .035 * s, .06 * s), _m('#2f9a4a', .3))
    for i in range(14):
        a = i * 1.9 + t * .8
        S.rs.ell(P + V(.42 * s * math.cos(a) * ((i % 3 + 1) / 3), (.4 + ((i * .17 + t * .25) % .85)) * s, .42 * s * math.sin(a) * ((i % 3 + 1) / 3)), V(.03 * s, .03 * s, .03 * s), _m('#ffffff', .2, .8))
def dome2d(img, S, p, r, k=1.0, big=False):
    try: x, y, d = proj(S, V(*p))
    except Exception: return img
    R = int(r * 1.0 / max(d, .3) * 720 / 1.2) if not big else int(r)
    ov = img.copy(); cx, cy = int(x), int(y)
    cv2.circle(ov, (cx, cy), R, (170, 220, 255), -1, cv2.LINE_AA)
    img = cv2.addWeighted(ov, .13 * k, img, 1 - .13 * k, 0)
    cv2.circle(img, (cx, cy), R, (225, 245, 255), max(2, R // 45), cv2.LINE_AA)
    cv2.ellipse(img, (cx - R // 3, cy - R // 3), (R // 4, R // 7), -40, 0, 360, (255, 255, 255), -1, cv2.LINE_AA)
    return img
def lroom(S, t, lit=1.0, wall='#ffd9a8', night=False, gifts=True, xmas=True):
    room_box(S, wall); couch(S, -4.2, -6.0)
    if xmas:
        tree(S, 5.2, -5.2, 1.5, lit, t)
        if gifts:
            gift(S, 4.0, -3.7, '#2a6ad8', .8, y=0); gift(S, 6.4, -3.6, '#2fa84a', .7); gift(S, 3.3, -4.6, '#ff8fb0', .6)
    S.rs.box(V(-7.8, 4.0, -3.2), V(.15, 1.3, 1.6), _m('#bfe6ff', .1, .15 if night else .5))
BXP = (1.4, 0, -2.2)
def bigbox(S, lid=0.0, rib=1.0, y=0.0): gift(S, BXP[0], BXP[2], '#d8202a', 1.7, lid=lid, rib=rib, y=y)
def hand_giant(S, t, amp=1.0):
    ox = .5 * math.sin(t * 20) * amp; oy = .3 * math.sin(t * 17) * amp
    S.rs.box(V(ox, 6.4 + oy, 1.0), V(2.6, 1.0, 1.4), _m('#f2c9a0', .4))
    for i in range(4):
        S.rs.cap(V(ox - 2.1 + i * 1.4, 6.4 + oy, 2.2), V(ox - 2.1 + i * 1.4, 3.6 + oy, 3.4), .65, _m('#f2c9a0', .4))
    S.rs.cap(V(ox + 2.4, 6.2 + oy, 2.0), V(ox + 3.4, 4.2 + oy, 3.0), .7, _m('#f2c9a0', .4))
def W2(sh, w, d): return W_(sh, w, d=d)
def sstreet(S, t): town(S); world.clouds(S, t)

