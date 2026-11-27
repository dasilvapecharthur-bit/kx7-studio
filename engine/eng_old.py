import numpy as np, math, cv2
f32 = np.float32

def norm(v):
    v = np.asarray(v, f32); return v / (np.linalg.norm(v) + 1e-9)

def Rx(a):
    c, s = math.cos(a), math.sin(a); return np.array([[1,0,0],[0,c,-s],[0,s,c]], f32)
def Ry(a):
    c, s = math.cos(a), math.sin(a); return np.array([[c,0,s],[0,1,0],[-s,0,c]], f32)
def Rz(a):
    c, s = math.cos(a), math.sin(a); return np.array([[c,-s,0],[s,c,0],[0,0,1]], f32)
def hexc(h):
    h = h.lstrip('#'); return np.array([int(h[i:i+2], 16)/255. for i in (0,2,4)], f32)

class Cam:
    def __init__(s, pos, target, fov=50, roll=0.0):
        s.pos = np.array(pos, f32); s.fov = fov
        f = norm(np.array(target, f32) - s.pos)
        r = norm(np.cross(f, [0,1,0])); u = np.cross(r, f)
        if roll:
            c, sn = math.cos(roll), math.sin(roll)
            r, u = r*c + u*sn, -r*sn + u*c
        s.f, s.r, s.u = f, r, u

class Scene:
    def __init__(s, W, H, cam, sky=('#7ec8ff', '#fff2d0'), sun=(-0.5, 0.8, 0.35),
                 sun_col='#fff4e0', amb_col='#8fa4c8', ground=None, fog=0.0, fogc='#cfe6ff'):
        s.W, s.H, s.cam = W, H, cam
        s.col = np.zeros((H, W, 3), f32); s.z = np.full((H, W), 1e9, f32)
        s.id = np.zeros((H, W), np.int32); s.nid = 1
        s.sun = norm(sun); s.sun_col = hexc(sun_col); s.amb = hexc(amb_col)
        s.sky = (hexc(sky[0]), hexc(sky[1])); s.fog = fog; s.fogc = hexc(fogc)
        t = math.tan(math.radians(cam.fov) / 2)
        ys, xs = np.mgrid[0:H, 0:W].astype(f32)
        u = (xs + .5) / W * 2 - 1; v = 1 - (ys + .5) / H * 2
        asp = W / H
        s.D = (cam.f[None, None] + (u * t * asp)[..., None] * cam.r[None, None] + (v * t)[..., None] * cam.u[None, None]).astype(f32)
        s.D /= np.linalg.norm(s.D, axis=2, keepdims=True)
        s.Dp = [np.ascontiguousarray(s.D[..., i]) for i in range(3)]
        s.t_, s.asp = t, asp
        s.blobs = []; s.sboxes = []
        s.ground = ground
        s.sky_fill()

    def sky_fill(s):
        y = np.clip(s.D[..., 1], 0, 1)[..., None]
        k = np.clip(y * 1.8, 0, 1)
        s.col[:] = s.sky[1][None, None] * (1 - k) + s.sky[0][None, None] * k
        s.z[:] = 1e9

    def project(s, P):
        c = s.cam; d = P - c.pos
        z = d @ c.f
        x = (d @ c.r) / (np.maximum(z, 1e-3) * s.t_ * s.asp)
        y = (d @ c.u) / (np.maximum(z, 1e-3) * s.t_)
        return (x + 1) * .5 * s.W, (1 - y) * .5 * s.H, z

    # ---------- ground plane ----------
    def draw_ground(s, fn, y0=0.0):
        O = s.cam.pos; D = s.D
        with np.errstate(divide='ignore', invalid='ignore'):
            t = (y0 - O[1]) / D[..., 1]
        m = (D[..., 1] < -1e-4) & (t > 0) & (t < 400)
        t = np.where(m, t, 1e9).astype(f32)
        m &= t < s.z
        idx = np.nonzero(m)
        tt = t[idx]
        P = O[None] + D[idx] * tt[:, None]
        col = fn(P[:, 0], P[:, 2])  # base color
        # shadows (blobs + box shadows)
        sh = np.zeros(len(tt), f32)
        for (bx, bz, r, k) in s.blobs:
            d2 = (P[:, 0]-bx)**2 + (P[:, 2]-bz)**2
            sh = np.maximum(sh, k * np.exp(-d2 / (r*r)))
        for (c, h) in s.sboxes:
            Ld = s.sun
            Hh = float(c[1] + h[1]); ex_ = -Ld[0] / Ld[1] * Hh; ez_ = -Ld[2] / Ld[1] * Hh
            lox = min(c[0] - h[0], c[0] - h[0] + ex_); hix = max(c[0] + h[0], c[0] + h[0] + ex_)
            loz = min(c[2] - h[2], c[2] - h[2] + ez_); hiz = max(c[2] + h[2], c[2] + h[2] + ez_)
            sel = np.nonzero((P[:, 0] > lox) & (P[:, 0] < hix) & (P[:, 2] > loz) & (P[:, 2] < hiz))[0]
            if len(sel) == 0: continue
            o = P[sel] - c[None]
            with np.errstate(divide='ignore', invalid='ignore'):
                t1 = (-h[None] - o) / Ld[None]; t2 = (h[None] - o) / Ld[None]
            tn = np.minimum(t1, t2).max(1); tf = np.maximum(t1, t2).min(1)
            sh[sel] = np.maximum(sh[sel], ((tn < tf) & (tf > 0)).astype(f32) * .55)
        lit = (1 - sh)[:, None]
        sunl = s.sun_col[None] * lit * max(s.sun[1], .2)
        col = col * (s.amb[None] * .62 + sunl * .5)
        if s.fog:
            f = np.clip(1 - np.exp(-tt * s.fog), 0, .9)[:, None]
            col = col * (1 - f) + s.fogc[None] * f
        s.col[idx] = col; s.z[idx] = tt
        s.id[idx] = 0

    # ---------- rounded box ----------
    def box(s, c, h, R=None, color='#ffffff', r=0.12, tex=None, tp=None, ident=None, rim=0.0, emissive=0.0):
        c = np.asarray(c, f32); h = np.asarray(h, f32)
        R = np.eye(3, dtype=f32) if R is None else R
        color = hexc(color) if isinstance(color, str) else np.asarray(color, f32)
        r = float(min(r, h.min() * .98))
        cam = s.cam
        ext = np.abs(R) @ h
        corners = np.array([[i, j, k] for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)], f32)
        P = c[None] + (corners * h[None]) @ R.T
        zc = (P - cam.pos) @ cam.f
        if (zc < 0.15).any():
            if (zc < -ext.max() * 2).all(): return
            x0, x1, y0, y1 = 0, s.W, 0, s.H
        else:
            px, py, _ = s.project(P)
            x0 = max(int(px.min()) - 1, 0); x1 = min(int(px.max()) + 2, s.W)
            y0 = max(int(py.min()) - 1, 0); y1 = min(int(py.max()) + 2, s.H)
        if x1 <= x0 or y1 <= y0: return
        ww = x1 - x0
        Dx = s.Dp[0][y0:y1, x0:x1].reshape(-1); Dy = s.Dp[1][y0:y1, x0:x1].reshape(-1); Dz = s.Dp[2][y0:y1, x0:x1].reshape(-1)
        o = ((cam.pos - c) @ R).astype(f32)
        ident = np.allclose(R, np.eye(3))
        if ident:
            dl_ = [Dx, Dy, Dz]
        else:
            dl_ = [Dx * R[0, j] + Dy * R[1, j] + Dz * R[2, j] for j in range(3)]
        tmin = []; tmax = []
        for j in range(3):
            dj = dl_[j]
            inv = 1.0 / np.where(np.abs(dj) < 1e-7, f32(1e-7), dj)
            t1 = (-h[j] - o[j]) * inv; t2 = (h[j] - o[j]) * inv
            tmin.append(np.minimum(t1, t2)); tmax.append(np.maximum(t1, t2))
        tn = np.maximum(np.maximum(tmin[0], tmin[1]), tmin[2])
        tf = np.minimum(np.minimum(tmax[0], tmax[1]), tmax[2])
        zb = s.z[y0:y1, x0:x1].reshape(-1)
        hit = (tn < tf) & (tn > 0.05) & (tn < zb)
        if not hit.any(): return
        hi = np.nonzero(hit)[0]
        tt = tn[hi]
        dsub = np.stack([dl_[0][hi], dl_[1][hi], dl_[2][hi]], 1)
        p = o[None] + dsub * tt[:, None]
        axs = np.stack([tmin[0][hi], tmin[1][hi], tmin[2][hi]], 1).argmax(1)
        D = np.stack([Dx[hi], Dy[hi], Dz[hi]], 1)
        inner = np.maximum(h - r, 0)[None]
        q = p - np.clip(p, -inner, inner)
        ql = np.sqrt((q * q).sum(1, keepdims=True))
        keep = (ql[:, 0] <= r * 1.5 + 1e-4)
        nl = q / np.maximum(ql, 1e-6)
        ar = np.arange(len(hi))
        sgn_ = -np.sign(dsub[ar, axs])
        face_n = np.zeros_like(p); face_n[ar, axs] = sgn_
        nl = np.where(ql > 1e-4, nl, face_n)
        n = nl @ R.T
        ax = axs
        base = np.broadcast_to(color[None], (len(hi), 3)).copy()
        if tex is not None:
            base = tex(p, ax, sgn_, base, h, tp or {})
        # toon shading
        dl = n @ s.sun
        band = np.where(dl > .5, 1.0, np.where(dl > .05, .8, .6)).astype(f32)
        band = band * .35 + (np.clip(dl, -1, 1) * .5 + .5) * .65 * .0 + band * .0 + .0
        band = np.where(dl > .5, 1.0, np.where(dl > .05, .82, .64)).astype(f32)
        sky_l = (n[:, 1] * .5 + .5)[:, None]
        ambc = s.amb[None] * (.55 + .35 * sky_l)
        out = base * (ambc * .62 + s.sun_col[None] * band[:, None] * .55)
        # soft bevel highlight
        spec = np.clip((dl - .78) / .22, 0, 1)[:, None] * .12
        out = out + spec
        if rim:
            vd = -D
            rm = np.clip(1 - (n * vd).sum(1), 0, 1) ** 3
            out = out + rm[:, None] * rim
        if emissive: out = out * (1 - emissive) + base * emissive
        if s.fog:
            f = np.clip(1 - np.exp(-tt * s.fog), 0, .9)[:, None]
            out = out * (1 - f) + s.fogc[None] * f
        # write (only keep pixels inside rounded silhouette)
        hi = hi[keep]; out = out[keep]; tt = tt[keep]
        yy = hi // ww + y0; xx = hi % ww + x0
        s.col[yy, xx] = out; s.z[yy, xx] = tt
        s.id[yy, xx] = ident if ident is not None else s.nid
        if ident is None: s.nid += 1

    def finish(s, outline=True, ocol=(0.07, 0.05, 0.08), thick=1, vign=0.18, bloom=0.0):
        img = s.col
        if outline:
            idb = s.id; z = s.z
            e = np.zeros(idb.shape, bool)
            e[:, :-1] |= idb[:, :-1] != idb[:, 1:]
            e[:-1, :] |= idb[:-1, :] != idb[1:, :]
            zz = np.minimum(z, 300)
            dz = np.zeros_like(zz)
            dz[:, :-1] = np.abs(zz[:, :-1] - zz[:, 1:]); dz[:-1, :] = np.maximum(dz[:-1, :], np.abs(zz[:-1, :] - zz[1:, :]))
            e |= dz > 0.06 * np.maximum(zz, 1) ** 1.0 * 0.5
            if thick > 0:
                e = cv2.dilate(e.astype(np.uint8), np.ones((2, 2), np.uint8), iterations=thick).astype(bool)
            img = img.copy()
            img[e] = img[e] * .25 + np.array(ocol, f32)[None] * .75
        if bloom:
            b = cv2.GaussianBlur(np.clip(img - .75, 0, 1), (0, 0), 6)
            img = img + b * bloom
        if vign:
            H, W = img.shape[:2]
            ys, xs = np.mgrid[0:H, 0:W].astype(f32)
            d = ((xs / W - .5) ** 2 + (ys / H - .5) ** 2) * 1.6
            img = img * (1 - vign * d)[..., None]
        # gentle AA: blur slightly then sharpen via blending
        img = np.clip(img, 0, 1)
        out = (img * 255).astype(np.uint8)
        return out
