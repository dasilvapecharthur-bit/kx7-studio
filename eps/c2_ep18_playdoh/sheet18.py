import sys,os; os.environ.setdefault('RSCALE','.5'); sys.path.insert(0,'/home/claude/c2e18')
import cv2,numpy as np, json, traceback
from multiprocessing import Pool
ts=[float(x) for x in sys.argv[2:]]
def f(t):
    from cshots import frame
    try: return cv2.resize(frame(t),(270,480))
    except Exception: traceback.print_exc(); return np.zeros((480,270,3),np.uint8)
with Pool(int(os.environ.get('NP','4'))) as p: ims=p.map(f,ts)
rows=[np.hstack(ims[i:i+6]+[np.zeros((480,270,3),np.uint8)]*(6-len(ims[i:i+6]))) for i in range(0,len(ims),6)]
img=np.vstack(rows)
for j,t in enumerate(ts): cv2.putText(img,'%.1f'%t,((j%6)*270+5,(j//6)*480+20),0,.6,(255,255,0),2)
cv2.imwrite(sys.argv[1],img[...,::-1])
