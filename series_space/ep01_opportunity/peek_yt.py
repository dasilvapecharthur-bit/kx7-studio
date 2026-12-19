import sys, cv2, numpy as np
sys.argv_ = sys.argv; import os, render_yt as R
ts = [float(x) for x in sys.argv[1:]]
ims = [cv2.resize(R.frame(t), (480, 270)) for t in ts]
cv2.imwrite('/tmp/claude-0/-home-claude/d797be26-edc0-5418-a05e-6ffca2d7b1c6/scratchpad/peek.png', np.vstack([np.hstack(ims[i:i+4]) for i in range(0,len(ims),4)])[..., ::-1])
