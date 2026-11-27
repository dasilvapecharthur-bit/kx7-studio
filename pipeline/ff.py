import sys, os; sys.path.insert(0, '/home/claude/ep11')
import cv2, numpy as np
from cshots import *
ts = [float(x) for x in sys.argv[1].split(',')]
ims = [cv2.resize(frame(t), (360, 640)) for t in ts]
for t, im in zip(ts, ims): cv2.putText(im, '%.2f' % t, (5, 20), 0, .6, (255, 0, 255), 2)
cv2.imwrite('/tmp/claude-0/ff.png', cv2.cvtColor(np.hstack(ims), cv2.COLOR_RGB2BGR))
