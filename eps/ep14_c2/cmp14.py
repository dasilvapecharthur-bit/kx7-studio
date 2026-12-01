import sys,os; os.environ['RSCALE']=sys.argv[1]; sys.path.insert(0,'/home/claude/c2e14')
import cv2,numpy as np,time
if sys.argv[2]=='old':
    import r3; _o=None
import cshots
if sys.argv[2]=='old':
    import hq,r3 as R
ts=[float(x) for x in sys.argv[4:]]
t0=time.time();ims=[cshots.frame(t) for t in ts];print('s/frame',(time.time()-t0)/len(ts))
cv2.imwrite(sys.argv[3],np.hstack(ims)[...,::-1])
