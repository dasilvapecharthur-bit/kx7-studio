import sys,os; os.environ.setdefault('RSCALE','.3'); sys.path.insert(0,'/home/claude/c2e13')
import cv2,numpy as np
from cshots import frame, DUR
ts=[float(x) for x in sys.argv[2:]] if len(sys.argv)>2 else list(np.arange(.9,DUR-.5,1.7))
ims=[]
for t in ts:
    im=cv2.resize(frame(t),(216,384)); cv2.putText(im,'%.1f'%t,(4,16),0,.5,(255,255,0),1); ims.append(im)
while len(ims)%9: ims.append(np.zeros_like(ims[0]))
rows=[np.hstack(ims[i:i+9]) for i in range(0,len(ims),9)]
cv2.imwrite(sys.argv[1],np.vstack(rows)[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,85])
