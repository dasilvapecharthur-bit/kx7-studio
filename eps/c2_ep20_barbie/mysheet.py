import sys,os; os.environ.setdefault('RSCALE','.5'); sys.path.insert(0,'/home/claude/c2e20')
import cv2,numpy as np, traceback
from multiprocessing import Pool
def f(t):
    from cshots import frame
    try: im=cv2.resize(frame(t),(270,480))
    except Exception as e:
        traceback.print_exc(); im=np.zeros((480,270,3),np.uint8); im[...,0]=255
    cv2.putText(im,'%.1f'%t,(5,470),0,.8,(255,255,0),2); return im
if __name__=='__main__':
    ts=[float(x) for x in sys.argv[2:]]
    with Pool(int(os.environ.get('NP','4'))) as p: ims=p.map(f,ts)
    while len(ims)%8: ims.append(np.zeros_like(ims[0]))
    rows=[np.hstack(ims[i:i+8]) for i in range(0,len(ims),8)]
    cv2.imwrite(sys.argv[1],np.vstack(rows)[...,::-1])
