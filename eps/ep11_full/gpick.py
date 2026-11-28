import sys; sys.path.insert(0, '/home/claude/ep8')
import cv2, numpy as np
from cshots import *
pairs = [p.split(':') for p in sys.argv[1].split(',')]
ims = []
for n, f in pairs:
    f = float(f); st = SHT[n]; T_ = nxt(n) - st
    try: im = SH[n](f, f * T_, T_)
    except Exception as e:
        import traceback; traceback.print_exc(); im = np.zeros((1280, 720, 3), np.uint8)
    im = cv2.resize(im, (240, 427)); cv2.putText(im, n + ' ' + str(f), (5, 20), 0, .6, (255, 0, 0), 2); ims.append(im)
while len(ims) % 6: ims.append(np.zeros_like(ims[0]))
cv2.imwrite(sys.argv[2], cv2.cvtColor(np.vstack([np.hstack(ims[i:i + 6]) for i in range(0, len(ims), 6)]), cv2.COLOR_RGB2BGR))
