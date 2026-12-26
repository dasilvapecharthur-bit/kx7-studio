import sys,numpy as np,cv2
sys.argv=[sys.argv[0]]+sys.argv[1:]
import types;b=types.ModuleType('blox');b.RJ={};b.NZ=4.44;b.HC=5.2;b.ELZ,b.WRZ,b.SHZ,b.LZ,b.KZ,b.AZ=3.2,2.32,4.1,2.5,1.42,.34;sys.modules['blox']=b;bp=types.ModuleType('bpy');sys.modules['bpy']=bp
from act import *
R=[]
for n in sys.argv[2:]:
    D=IDX[n][0]/40;row=[]
    for i in range(10):
        t=(i+.5)/10*D;f=raw(n,t);y=yawof(f['qh']);Q=Rz(-y+.55);im=np.full((130,95,3),245,np.uint8);p=np.array((0,0,f['p'][2]));pr=lambda v:(int(47+(Q@v)[0]*38),int(118-(Q@v)[2]*42))
        c=p+f['qc']@np.array((0,0,.55));h=p+f['qc']@np.array((0,0,.98));cv2.line(im,pr(p),pr(h),(60,60,60),7);cv2.circle(im,pr(h+f['qd']@np.array((0,0,.18))),9,(40,40,40),-1);cv2.circle(im,pr(h+f['qd']@np.array((0,-.22,.18))),3,(0,0,255),-1)
        for q,col in((0,(200,60,30)),(1,(30,120,220))):
            s=p+f['qc']@np.array(((-1,1)[q]*.25,0,.88));cv2.line(im,pr(s),pr(s+f[f'e{q}']*.72),col,3);cv2.line(im,pr(s+f[f'e{q}']*.72),pr(s+f[f'a{q}']*.72),col,3);s=p+f['qh']@np.array(((-1,1)[q]*.12,0,0));cv2.line(im,pr(s),pr(s+f[f'k{q}']),col,3);cv2.line(im,pr(s+f[f'k{q}']),pr(s+f[f'l{q}']),col,3)
        cv2.putText(im,f'{t:.1f}',(3,126),0,.32,(0,0,0),1);row.append(im)
    a=raw(n,0)['p'];b_=raw(n,D-.05)['p'];r=np.hstack(row);cv2.putText(r,f'{n} {D:.0f}s d{np.linalg.norm((b_-a)[:2]):.1f}',(3,12),0,.42,(0,0,200),1);R.append(r)
if len(R)%2:R.append(R[0]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(R[i:i+2]) for i in range(0,len(R),2)]))
