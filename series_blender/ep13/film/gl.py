# single-frame flashes: frame differs from both neighbours much more than neighbours differ
import os;os.environ['OPENCV_LOG_LEVEL']='OFF'
import cv2,numpy as np,json,math,os,sys
C=json.load(open('cues.json'))['s'];N=round(122.74*30)
cut={math.ceil(c[1]*30-1e-6) for c in C}
nm=lambda i:[c[0] for c in C if c[1]*30<=i+1e-6][-1]
T={}
def g(i):
    if i not in T:
        im=cv2.imread(f'fr/{i:05d}.jpg',cv2.IMREAD_REDUCED_COLOR_8);T[i]=None if im is None else cv2.resize(im,(68,120),interpolation=cv2.INTER_AREA).astype(np.float32)
    return T[i]
D=[None]*N
for i in range(1,N):
    a,b=g(i-1),g(i);T.pop(i-3,None)
    if a is None or b is None or i in cut:continue
    D[i]=float(np.abs(a-b).mean())
bad=[];fz=[]
for i in range(1,N-1):
    if D[i] is None or D[i+1] is None or i+1 in cut:continue
    s=float(np.abs(g(i-1)-g(i+1)).mean()) if g(i-1) is not None and g(i+1) is not None else 9
    if min(D[i],D[i+1])>5 and s<.55*min(D[i],D[i+1]):bad.append((i,nm(i),round(D[i],1),round(s,1)))
    if D[i]<.12:fz.append((i,nm(i)))
print('eclairs',bad);print('figees',len(fz),fz[:20])
mx=[(round(d,1),i,nm(i)) for i,d in enumerate(D) if d and d>16];print('sauts',mx[:60])
pk=[(i,nm(i),round(D[i],1)) for i in range(2,N-1) if D[i] and D[i]>9 and D[i]>2.0*max(D[i-1] or 0,D[i+1] or 0) and (D[i-1] and D[i+1])]
print('PICS',pk)
