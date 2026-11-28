"""plates/city2.png — far night skyline plate for sets_c2 (sky gradient, stars, haze glow, 3 skyline layers, bokeh).
Wide (2400x1600) because it is mapped on a 140x92 unit quad far behind (z=-80..-95)."""
import numpy as np, cv2, random
W, H = 2400, 1600
rng = random.Random(7)
y = np.linspace(0, 1, H)[:, None, None]
top = np.array([.02, .03, .11]); mid = np.array([.06, .09, .28]); hor = np.array([.22, .2, .45])
img = np.where(y < .6, top * (1 - y / .6) + mid * (y / .6), mid * (1 - (y - .6) / .4) + hor * ((y - .6) / .4))
img = np.broadcast_to(img, (H, W, 3)).astype(np.float32).copy()
# stars
for i in range(420):
    x, yy = rng.randrange(W), rng.randrange(int(H * .55)); b = rng.uniform(.4, 1)
    cv2.circle(img, (x, yy), 1 if rng.random() < .85 else 2, (b * .8, b * .85, b), -1)
# moon (soft)
cv2.circle(img, (int(W * .78), int(H * .16)), 46, (.85, .9, 1.0), -1)
cv2.circle(img, (int(W * .78) + 16, int(H * .16) - 10), 40, tuple(top * 1.3), -1)
def layer(base, hmin, hmax, col, p, scale, blur, spire=.3):
    L = np.zeros_like(img); A = np.zeros((H, W), np.float32)
    x = 0
    while x < W:
        w = rng.randint(int(50 * scale), int(150 * scale)); h = rng.randint(hmin, hmax); t = base - h
        c = np.array(col) * rng.uniform(.8, 1.2)
        L[t:base, x:x + w] = c; A[t:base, x:x + w] = 1
        if rng.random() < spire:
            sw = max(3, int(6 * scale)); sh = int(rng.uniform(30, 90) * scale)
            L[t - sh:t, x + w // 2 - sw // 2:x + w // 2 + sw // 2] = c; A[t - sh:t, x + w // 2 - sw // 2:x + w // 2 + sw // 2] = 1
            cv2.circle(L, (x + w // 2, t - sh), max(2, int(4 * scale)), (1, .2, .2), -1)
        ws = max(2, int(7 * scale)); gap = max(4, int(14 * scale))
        for wy in range(t + gap, base - ws, gap):
            for wx in range(x + int(6 * scale), x + w - ws, gap):
                if rng.random() < p:
                    wc = np.array(rng.choice([(1, .82, .5), (.6, .85, 1), (1, .95, .8), (.5, 1, 1)])) * rng.uniform(.5, 1.0)
                    L[wy:wy + ws, wx:wx + max(1, int(ws * .8))] = wc
        x += w + rng.randint(0, int(10 * scale))
    if blur: L = cv2.GaussianBlur(L, (0, 0), blur); A = cv2.GaussianBlur(A, (0, 0), blur)
    return L, A
# horizon haze glow
hz = np.exp(-((y[..., 0] - .82) / .12) ** 2)[..., None] * np.array([.25, .16, .3], np.float32)
img += hz
for base, hmin, hmax, col, p, s, b in [(H, 380, 900, (.08, .1, .25), .3, .7, 2.5), (H, 260, 700, (.05, .07, .18), .4, .9, 1.2), (H, 120, 460, (.03, .04, .12), .5, 1.1, 0)]:
    L, A = layer(base, hmin, hmax, col, p, s, b)
    img = img * (1 - A[..., None]) + L * A[..., None]
# bokeh blobs low
for i in range(70):
    x, yy = rng.randrange(W), rng.randrange(int(H * .7), H); r = rng.randint(6, 16)
    c = np.array(rng.choice([(1, .7, .35), (1, .85, .55), (.5, .8, 1)])) * rng.uniform(.3, .6)
    ov = np.zeros_like(img); cv2.circle(ov, (x, yy), r, tuple(c.tolist()), -1)
    img += cv2.GaussianBlur(ov, (0, 0), 2)
glow = cv2.GaussianBlur(img, (0, 0), 14); img = np.clip(img + glow * .5, 0, 1)
cv2.imwrite('/home/claude/c2e1/plates/city2.png', (img[..., ::-1] * 255).astype(np.uint8))
print('ok')
