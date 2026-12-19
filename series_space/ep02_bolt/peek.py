import sys, os, cv2, numpy as np
import render2 as R
ts = [float(x) for x in sys.argv[1:]]
sz = (480, 270) if R.FMT == 'yt' else (270, 480)
ims = [cv2.resize(R.frame(t), sz) for t in ts]
rows = [np.hstack(ims[i:i + 4] + [np.zeros_like(ims[0])] * (4 - len(ims[i:i + 4]))) for i in range(0, len(ims), 4)]
cv2.imwrite('/tmp/claude-0/-home-claude/d797be26-edc0-5418-a05e-6ffca2d7b1c6/scratchpad/peek.png', np.vstack(rows)[..., ::-1])
