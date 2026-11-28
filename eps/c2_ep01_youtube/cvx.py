"""Faceted convex-polyhedron primitive for the r3 ray-cast renderer (monkeypatched, r3.py untouched).
A shape = set of half-spaces N.x <= d (local space) + its vertices (for the screen bbox).
Flat shading per facet -> crisp low-poly look (sharp edges, unlike r3 'box' which is rounded)."""
import numpy as np, r3
from scipy.spatial import ConvexHull
f32 = np.float32

class Shape:
    __slots__ = ('N', 'd', 'V')
    def __init__(s, N, d, V):
        s.N = np.ascontiguousarray(N, f32); s.d = np.ascontiguousarray(d, f32); s.V = np.ascontiguousarray(V, f32)

def hull(pts):
    pts = np.asarray(pts, np.float64)
    h = ConvexHull(pts)
    eq = h.equations
    # merge coplanar facets (scipy splits quads into triangles)
    key = np.round(eq, 4)
    _, idx = np.unique(key, axis=0, return_index=True)
    eq = eq[np.sort(idx)]
    return Shape(eq[:, :3], -eq[:, 3], pts[h.vertices])

_BOX = {}
def box_shape(h):
    h = np.asarray(h, f32)
    N = np.array([[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]], f32)
    d = np.array([h[0], h[0], h[1], h[1], h[2], h[2]], f32)
    V = r3.CORN * h[None]
    return Shape(N, d, V)

_draw0 = r3.draw
CHUNK = 160000
def draw(gb, pr, oid):
    if pr[0] != 'cvx':
        return _draw0(gb, pr, oid)
    _, c, R, shp, m = pr
    cam = gb.cam
    Nw = shp.N @ R.T                       # (k,3)
    dw = shp.d + Nw @ c                    # (k,)
    Pw = shp.V @ R.T + c[None]
    bb = r3._bbox(cam, Pw)
    if bb is None: return
    y0, y1, x0, x1 = bb
    O, D = cam.rays(y0, y1, x0, x1)
    W = x1 - x0
    zb_all = gb.z[y0:y1, x0:x1].reshape(-1)
    n = D[0].shape[0]
    for s0 in range(0, n, CHUNK):
        s1 = min(n, s0 + CHUNK)
        Dm = np.stack([D[0][s0:s1], D[1][s0:s1], D[2][s0:s1]], 0)     # (3,n)
        nd = Nw @ Dm                                                   # (k,n)
        if O is None:
            no = (dw - Nw @ cam.pos)[:, None]
        else:
            no = dw[:, None] - Nw @ O[s0:s1].T
        with np.errstate(divide='ignore', invalid='ignore'):
            t = no / nd
        ent = nd < -1e-9; ext = nd > 1e-9
        tin_m = np.where(ent, t, -np.inf)
        ai = tin_m.argmax(0)
        tin = tin_m[ai, np.arange(s1 - s0)]
        tout = np.where(ext, t, np.inf).min(0)
        par_out = ((~ent) & (~ext) & (no < 0)).any(0)
        hit = (tin < tout) & (tin > .01) & (~par_out)
        hi = np.nonzero(hit)[0]
        if not len(hi): continue
        tt = tin[hi]
        g = hi + s0
        ok = tt < zb_all[g]
        hi = hi[ok]; g = g[ok]; tt = tt[ok]
        if not len(hi): continue
        yy = g // W + y0; xx = g % W + x0
        gb.z[yy, xx] = tt
        if not gb.full: continue
        nn = Nw[ai[hi]]
        col = np.broadcast_to(m.col[None], (len(hi), 3))
        if m.tex is not None:
            if O is None: P = cam.pos[None] + Dm[:, hi].T * tt[:, None]
            else: P = O[g] + Dm[:, hi].T * tt[:, None]
            col = m.tex((P - c[None]) @ R, nn @ R, col.copy(), m.tp, shp)
        gb.col[yy, xx] = col; gb.n[yy, xx] = nn; gb.gl[yy, xx] = m.gloss; gb.em[yy, xx] = m.emis
        gb.ss[yy, xx] = m.sss; gb.id[yy, xx] = oid
r3.draw = draw

def _cvx(s, c, shape, m, R=None):
    s.prims.append(('cvx', np.asarray(c, f32), r3.I3 if R is None else np.asarray(R, f32), shape, m))
def _pbox(s, c, h, m, R=None):
    _cvx(s, c, box_shape(h), m, R)
r3.Scene.cvx = _cvx
r3.Scene.pbox = _pbox
