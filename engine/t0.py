import time, cv2
from r3 import *
S = Scene()
grass = lambda x, z: (np.broadcast_to(hexc('#8fd36a')[None], (len(x), 3)).copy(), np.zeros(len(x), f32) + .05)
S.ground = grass
S.box(V(0, 1.5, -4), V(2, 1.5, 2), Mat('#f6c28b', .1))
S.box(V(0, 3.6, -4), V(2.3, .6, 2.3), Mat('#d9583e', .2), R=Rz(.0))
S.ell(V(3, 1.2, 0), V(1.2, 1.2, 1.2), Mat('#4fb85a', .1))
S.cap(V(-3, .2, 0), V(-3, 2.5, 0), .4, Mat('#3a7bff', .5))
cam = PCam((0, 3, 12), (0, 1.5, -1), 45, 540, 960)
L = Light()
t0 = time.time()
gb = raster(S, cam)
sm = shadow_map(S, L, V(0, 0, -2), 12, 1024)
img = shade(gb, L, sm, dof=(12, .4))
print(time.time() - t0)
cv2.imwrite('t0.png', to8(img)[..., ::-1])
