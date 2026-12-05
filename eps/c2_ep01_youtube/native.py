# ================================================================== v5 NATIVE 1080 output (05/12): rend.out downsampled every frame to 720x1280.
# With NATIVE=1 the 3D frame stays at the render size (RSCALE 1.5 -> 1080x1920); 2D overlays written for a 720 canvas
# are drawn on a 720 copy and blended back (upscaled) only where they changed, so the 3D stays native-sharp.
import os as _os2
NATIVE = _os2.environ.get('NATIVE') == '1'
if NATIVE:
    import rend as _rend
    def _native_out(S, gfn=None, **kw):
        if gfn is not False: S.draw_ground(gfn or _rend.plaza_fn())
        im = S.finish(**kw)
        try: S.W, S.H = 720, 1280          # overlays project in 720 coordinates
        except Exception: pass
        return im
    CL._out0 = _native_out
    import light3 as _l3
    _l3.eng.OUT_W, _l3.eng.OUT_H = _rend.W_, _rend.H_
def _ov(fn):
    def w(img, *a, **k):
        H_, W_ = img.shape[:2]
        if W_ == 720: return fn(img, *a, **k)
        small = cv2.resize(img, (720, 1280), interpolation=cv2.INTER_AREA)
        o = fn(small.copy(), *a, **k)
        d = (np.abs(o.astype(np.int16) - small.astype(np.int16)).max(2) > 3).astype(np.float32)
        if not d.any(): return img
        d = cv2.dilate(d, np.ones((5, 5), np.uint8))
        up = cv2.resize(o, (W_, H_), interpolation=cv2.INTER_LANCZOS4)
        m = cv2.GaussianBlur(cv2.resize(d, (W_, H_), interpolation=cv2.INTER_LINEAR), (0, 0), 1.2)[..., None]
        return np.clip(img * (1 - m) + up * m, 0, 255).astype(np.uint8)
    return w
holo = _ov(holo); chips = _ov(chips); bubble = _ov(bubble); datehit = _ov(datehit); sparkle = _ov(sparkle)
