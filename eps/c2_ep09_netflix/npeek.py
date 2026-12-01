import sys, os, time; os.environ.setdefault('RSCALE', '.5'); sys.path.insert(0, '/home/claude/c2e09')
import cv2, numpy as np
import nflx_sets as N
ims = []
for a in sys.argv[2:]:
    nm, cam = a.split(':'); t0 = time.time()
    im = N.demo(nm, cam, 1.0); print(nm, cam, round(time.time() - t0, 1), 's', im.shape)
    ims.append(cv2.resize(im, (360, 640)))
cv2.imwrite(sys.argv[1], np.hstack(ims)[..., ::-1])
