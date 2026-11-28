import sys, time
sys.path.insert(0, '/home/claude/ep4')
import numpy as np, cv2
from ep4shots import *
names = sys.argv[1].split(',') if len(sys.argv) > 1 else [n for n, _ in ORDER]
fr = float(sys.argv[2]) if len(sys.argv) > 2 else .7
outp = sys.argv[3] if len(sys.argv) > 3 else '/home/claude/ep4/sheet.png'
ims = []
for n in names:
    st = SHT[n]; i = [m for m, _ in ORDER].index(n); en = ORDER[i + 1][1] if i + 1 < len(ORDER) else DUR
    t = st + (en - st) * fr
    try: im = frame(t)
    except Exception as e:
        import traceback; traceback.print_exc(); im = np.zeros((1280, 720, 3), np.uint8)
    im = cv2.resize(im, (180, 320)); cv2.putText(im, n, (5, 20), 0, .6, (255, 0, 0), 2); ims.append(im)
while len(ims) % 8: ims.append(np.zeros_like(ims[0]))
rows = [np.hstack(ims[i:i + 8]) for i in range(0, len(ims), 8)]
cv2.imwrite(outp, cv2.cvtColor(np.vstack(rows), cv2.COLOR_RGB2BGR))
