"""Compatibility layer: keeps the old shot API (Scene.box, draw_ground, finish...)
but renders everything with the smooth cartoon renderer r3."""
from eng_old import hexc as _hexc_old, norm, Rx, Ry, Rz, f32, Cam
import numpy as np, math, cv2
import r3

SS = 1.5          # supersampling factor
OUT_W, OUT_H = 720, 1280
hexc = _hexc_old

def _wrap_tex(old):
    def f(lp, n, col, tp, sz):
        R = tp['_R']
        nl = n @ R
        ax = np.abs(nl).argmax(1)
        sg = np.sign(nl[np.arange(len(nl)), ax])
        return old(lp, ax, sg, col, sz, tp['_tp'])
    return f
_TW = {}

class Scene:
    def __init__(s, W, H, cam, sky=('#7ec8ff', '#fff2d0'), sun=(-.5, .8, .35), sun_col='#fff4e0', amb_col='#8fa4c8',
                 ground=None, fog=0.0, fogc='#cfe6ff'):
        s.W, s.H, s.cam = W, H, cam
        s.t_ = math.tan(math.radians(cam.fov) / 2); s.asp = W / H
        s.sun = norm(sun)
        s.blobs = []; s.sboxes = []; s.nid = 1
        s.rs = r3.Scene()
        s.pc = r3.PCam(cam.pos, cam.pos + cam.f, cam.fov, int(W * SS), int(H * SS))
        # roll: rebuild basis exactly as old cam
        s.pc.r, s.pc.u = cam.r.astype(f32), cam.u.astype(f32)
        _rebuild_dirs(s.pc)
        sc = r3.hexc(sun_col); amb = r3.hexc(amb_col)
        night = float(np.mean(r3.hexc(sky[0]))) < .25
        s.L = r3.Light(sun=s.sun, sun_col=sun_col, sun_k=1.15 if not night else .7, sky_top=sky[0], sky_hor=sky[1],
                       fill=amb_col, fill_k=.62 if not night else .75, fog=fogc, fog_d=fog * .55,
                       bounce='#ffd9a8' if not night else '#4a5a9a', sun_disk=not night and sun[1] < .9)
        s.night = night

    def box(s, c, h, R=None, color='#ffffff', r=0.12, tex=None, tp=None, ident=None, rim=0.0, emissive=0.0):
        c = np.asarray(c, f32); h = np.asarray(h, f32)
        R = np.eye(3, dtype=f32) if R is None else np.asarray(R, f32)
        col = hexc(color) if isinstance(color, str) else np.asarray(color, f32)
        if tex is not None:
            m = r3.Mat(col, .12 + rim, emissive, _wrap_tex(tex), 0, {'_R': R, '_tp': tp or {}})
        else:
            m = r3.Mat(col, .12 + rim, emissive)
        s.rs.box(c, h, m, R)

    def ell(s, c, r, m, R=None): s.rs.ell(c, r, m, R)
    def cap(s, a, b, r, m): s.rs.cap(a, b, r, m)

    def draw_ground(s, fn, y0=0.0):
        def g(x, z):
            col = fn(x, z)
            return np.asarray(col, f32), np.full(len(x), .05, f32)
        s.rs.ground = g

    def finish(s, outline=True, ocol=None, thick=1, vign=0.18, bloom=0.0, dof=None):
        gb = r3.raster(s.rs, s.pc)
        # shadow map around what the camera looks at
        cp = s.pc.pos; f = s.pc.f
        if f[1] < -.05:
            t = -cp[1] / f[1]; t = min(t, 80)
        else:
            t = 25
        ctr = cp + f * t; ctr[1] = 0
        dist = float(np.linalg.norm(ctr - cp))
        half = float(np.clip(dist * .9 + 6, 10, 75))
        smap = r3.shadow_map(s.rs, s.L, ctr, half, 1400)
        if dof is None:
            H_, W_ = gb.z.shape
            zc = gb.z[int(H_ * .3):int(H_ * .75), int(W_ * .3):int(W_ * .7)]
            zc = zc[zc < 1e8]
            foc = float(np.percentile(zc, 30)) if zc.size else dist
            dof = (max(foc, 2.0), .45 if foc < 20 else .2)
        img = r3.shade(gb, s.L, smap, dof=dof, bloom=.15 + bloom, vign=vign)
        return r3.to8(img, OUT_W, OUT_H)

def _rebuild_dirs(pc):
    H, W = pc.H, pc.W
    ys, xs = np.mgrid[0:H, 0:W].astype(f32)
    uu = ((xs + .5) / W * 2 - 1) * pc.t * pc.asp; vv = (1 - (ys + .5) / H * 2) * pc.t
    D = pc.f[None, None] + uu[..., None] * pc.r[None, None] + vv[..., None] * pc.u[None, None]
    D /= np.linalg.norm(D, axis=2, keepdims=True)
    pc.D = D.astype(f32); pc.Dp = [np.ascontiguousarray(pc.D[..., i]) for i in range(3)]
