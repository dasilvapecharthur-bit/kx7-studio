import sys,os; os.environ.setdefault('RSCALE','.5'); sys.path.insert(0,'/home/claude/c2e1')
import cv2,numpy as np
from cshots import frame
ts=[float(x) for x in sys.argv[1:]]
ims=[cv2.resize(frame(t),(360,640)) for t in ts]
cv2.imwrite('/tmp/peek.png',np.hstack(ims)[...,::-1])
