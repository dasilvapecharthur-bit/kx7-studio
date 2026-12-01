"""hq.py - sharper/prettier shading patched into r3.shade (soft 25-tap shadows, stronger AO, rim light, ink outlines, unsharp)."""
import inspect, numpy as np, cv2, r3
f32 = np.float32
src = inspect.getsource(r3.shade)
def rep(a, b):
    global src
    assert a in src, a[:40]
    src = src.replace(a, b)
rep("for dx in (-1.5, 0, 1.5):\n            for dy in (-1.5, 0, 1.5):", "for dx in (-2, -1, 0, 1, 2):\n            for dy in (-2, -1, 0, 1, 2):")
rep("sh = cv2.GaussianBlur(sh, (0, 0), 1.2)", "sh = cv2.GaussianBlur(sh, (0, 0), 1.7)")
rep("for sig, kk in ((3, .5), (12, .45), (30, .3)):", "for sig, kk in ((2, .6), (6, .5), (14, .45), (34, .3)):")
rep("ao = np.clip(ao, .35, 1)", "ao = np.clip(ao, .28, 1)")
rep("col += (fr * .25 * ao)[..., None] * L.sky_hor[None, None]", "col += (fr * .55 * ao)[..., None] * (L.sky_hor[None, None] * .6 + L.fill[None, None] * .5)")
rep("    # DOF\n", """    if OUTLINE:
        zl = np.log(np.minimum(gb.z, 400) + .5); idm = gb.id; e = np.zeros((H, W), f32)
        for ax in (0, 1):
            a = np.roll(zl, 1, ax); i2 = np.roll(idm, 1, ax); n2 = np.roll(n, 1, ax)
            dz = np.abs(zl - a)
            e = np.maximum(e, np.clip((dz - .045) / .07, 0, 1))
            e = np.maximum(e, (idm != i2) * np.clip((dz - .01) / .03, 0, 1) * .85)
            e = np.maximum(e, np.clip((1 - (n * n2).sum(2) - .4) / .5, 0, 1) * .3 * (dz < .02))
        e[0, :] = 0; e[:, 0] = 0
        e = cv2.GaussianBlur(e, (0, 0), .75) * 1.5
        e = np.clip(e, 0, 1) * np.clip(1.25 - np.minimum(gb.z, 400) / 70, .3, 1)
        oc = np.array([.015, .015, .05], f32)
        img = img * (1 - e * .6)[..., None] + oc[None, None] * (e * .6)[..., None]
    # DOF
""")
rep("    if vign:", "    if SHARP:\n        bl_ = cv2.GaussianBlur(img, (0, 0), 1.1); img = np.clip(img + (img - bl_) * SHARP, 0, None)\n    if vign:")
OUTLINE = True; SHARP = .45
_ns = {}
exec(src, {**r3.__dict__, 'OUTLINE': True, 'SHARP': .45}, _ns)
r3.shade = _ns['shade']
