import sys, os; os.environ.setdefault('RSCALE', '.5'); sys.path.insert(0, '/home/claude/c2e09')
import cv2, numpy as np, traceback
from multiprocessing import Pool
def rend(t):
    import cshots
    try: im = cshots.frame(t); err = ''
    except Exception as e: im = np.zeros((1280, 720, 3), np.uint8); err = traceback.format_exc().splitlines()[-3:]
    im = cv2.resize(im, (240, 427)); cv2.putText(im, '%.1f %s' % (t, cshots.at(t)[0]), (6, 20), 0, .55, (255, 255, 0), 2)
    return t, im, err
if __name__ == '__main__':
    ts = [float(x) for x in sys.argv[2].split(',')] if ',' in sys.argv[2] else list(np.arange(float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])))
    with Pool(4) as p: res = p.map(rend, ts)
    for t, im, e in res:
        if e: print('ERR', t, e)
    ims = [r[1] for r in res]
    while len(ims) % 6: ims.append(np.zeros_like(ims[0]))
    rows = [np.hstack(ims[i:i + 6]) for i in range(0, len(ims), 6)]
    for j in range(0, len(rows), 2):
        cv2.imwrite('%s_%d.png' % (sys.argv[1], j // 2), np.vstack(rows[j:j + 2])[..., ::-1])
    print('sheets', (len(rows) + 1) // 2)
