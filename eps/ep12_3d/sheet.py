import sys, os, traceback; sys.path.insert(0, '/home/claude/ep12_3d')
import cv2, numpy as np
from cshots import *
from multiprocessing import Pool
a, b, st = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3])
od = '/tmp/claude-0/sheet'; os.makedirs(od, exist_ok=True)
ts = list(np.arange(a, min(b, DUR), st))
def run(t):
    try: im = frame(t); err = ''
    except Exception as e:
        im = np.zeros((1280, 720, 3), np.uint8); err = traceback.format_exc().splitlines()[-3:]
    im = cv2.cvtColor(cv2.resize(im, (240, 427)), cv2.COLOR_RGB2BGR)
    n, lt, _ = at(t)
    cv2.putText(im, '%.1f %s' % (t, n), (5, 20), 0, .6, (255, 0, 255), 2)
    return im, (t, err)
if __name__ == '__main__':
    with Pool(4) as p: res = p.map(run, ts)
    for t, e in [r[1] for r in res]:
        if e: print(t, e)
    ims = [r[0] for r in res]
    while len(ims) % 6: ims.append(np.zeros_like(ims[0]))
    rows = [np.hstack(ims[i:i + 6]) for i in range(0, len(ims), 6)]
    for k in range(0, len(rows), 3):
        cv2.imwrite(f'{od}/sheet_{a:05.1f}_{k//3}.png', np.vstack(rows[k:k + 3]))
    print('done', len(ts))
