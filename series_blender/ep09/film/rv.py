import cv2,numpy as np,sys,json
import os;FP=float(os.environ.get('FP','24'));D=sys.argv[1];o=sys.argv[2];w=int(sys.argv[3]);n=int(sys.argv[4]);F=[int(x) for x in sys.argv[5:]];S=json.load(open('/home/claude/e9/cues.json'))['s'];R=[]
for q in range(0,len(F),n):
    r=[]
    for i in F[q:q+n]:
        a=cv2.imread(f'{D}/{i:05d}.jpg');a=np.zeros((1920,1080,3),np.uint8) if a is None else a;a=cv2.resize(a,(w,w*16//9),interpolation=cv2.INTER_AREA);nm=[s[0] for s in S if s[1]<=i/FP+1e-6][-1];cv2.putText(a,f'{nm} {i/FP:.1f}',(8,24),0,.7,(255,255,255),2);r.append(a)
    r+=[r[0]*0]*(n-len(r));R.append(np.hstack(r))
cv2.imwrite(o,np.vstack(R),[1,90])
