import sys, time, cv2
sys.path.insert(0, '/home/claude/v3')
import shots_a, shots_b, shots_c
from rend import *
names = sys.argv[2:]; out_ = sys.argv[1]
srt = sorted(SH.values())
tiles = []
for n in names:
    st = SH[n]; i = srt.index(st); T = (srt[i + 1] if i + 1 < len(srt) else DUR) - st
    t0 = time.time(); im = SHOTS[n](.5, .5 * T, T).copy(); print(n, round(time.time() - t0, 2), 's', flush=True)
    cv2.putText(im, n, (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255, 255, 255), 3)
    tiles.append(cv2.resize(im, (270, 480)))
rows = [np.concatenate(tiles[i:i + 6] + [np.zeros_like(tiles[0])] * (6 - len(tiles[i:i + 6])), 1) for i in range(0, len(tiles), 6)]
cv2.imwrite(out_, np.concatenate(rows, 0)[..., ::-1])
