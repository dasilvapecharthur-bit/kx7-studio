# ---- EP15 "THE WALL" shots
WALLZ = -15.0
def wall(S, h=30.0, z=WALLZ, x=0.0, w=34.0, col='#f4f1ea', yaw=0.0):
    if h <= .05: return
    R = Ry(yaw)
    S.rs.box(V(x, h / 2, z), V(w, h / 2, .8), _m(col, .3, .5), R)
    for yy in np.arange(4.0, h, 4.0):
        S.rs.box(V(x, yy, z) + R @ V(0, 0, .82), V(w, .07, .02), _m('#b9b4a8', .4), R)
    for xx in np.arange(-w + 4, w, 6.0):
        S.rs.box(V(x, 0, z) + R @ V(xx, h / 2, .82), V(.07, h / 2, .02), _m('#b9b4a8', .4), R)
def walls3(S, k):
    h = 26 * k
    wall(S, h, WALLZ); wall(S, h, z=0, x=-18, w=34, yaw=PI / 2); wall(S, h, z=0, x=18, w=34, yaw=PI / 2); wall(S, h, z=14)
def bars(S, y0=20, y1=60, n=26, col='#15151c'):
    for i in range(n):
        x = -40 + i * 3.2
        S.rs.cap(V(x, y0, -30), V(x, y1, -30), .35, _m(col, .5))
    S.rs.cap(V(-45, y1 - 4, -30), V(45, y1 - 4, -30), .4, _m(col, .5))
def eye(S, p, s=1.0, blink=0.0, look=(0, 0)):
    P = np.asarray(p, f32)
    S.rs.ell(P, V(3.2 * s, 2.3 * s * max(.08, 1 - blink), 1.6 * s), _m('#fff8f0', .3))
    S.rs.ell(P + V(look[0] * s, look[1] * s, 1.2 * s), V(1.3 * s, 1.3 * s * max(.08, 1 - blink), .5 * s), _m('#3a8a4a', .3))
    S.rs.ell(P + V(look[0] * s, look[1] * s, 1.6 * s), V(.6 * s, .6 * s * max(.08, 1 - blink), .3 * s), _m('#101010', .2))
def sub(t, T_, n):
    c = min(n - 1, int(t / T_ * n)); d = T_ / n; return c, t - c * d, d
def crowd(S, t, pts, face=0.0, pose=None, ex='worry'):
    nms = ['c1', 'c2', 'c3', 'c5', 'c9', 'c10', 'c13', 'c15']
    for i, (x, z) in enumerate(pts):
        ch(S, nms[i % len(nms)], (x, 0, z), face + .15 * math.sin(i), (pose or C.idle)(t + i * .3), ex)
def Sd(cam, k=1.3): 
    S = sc(cam, 'morning', sun=(-.5, .55, .7)); strong_sun(S, k, .45); return S
def sky_white(img, k): return cv2.addWeighted(img, 1 - k, np.full_like(img, 245), k, 0)
GR = lambda: plaza_fn('#e9d7a8', '#e2cf9e', '#e9d7a8', ext=1000, size=2.0)
CRW = [(-2.6, -2.0), (2.8, -1.4), (-4.4, -4.0), (4.6, -3.6), (-1.0, -5.6), (1.6, -6.4)]

