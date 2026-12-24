import cv2,numpy as np,sys
a,b,st,n,w=[int(x) for x in sys.argv[1:6]];L=list(range(a,b,st));h=w*16//9;R=[]
for q in range(0,len(L),n):
    r=[]
    for i in L[q:q+n]:
        x=cv2.imread(f'pv/{i:05d}.jpg');x=np.zeros((h,w,3),np.uint8) if x is None else cv2.resize(x,(w,h),interpolation=cv2.INTER_AREA);cv2.putText(x,f'{i/12:.1f}',(3,12),0,.38,(255,255,255),1);r.append(x)
    r+=[r[0]*0]*(n-len(r));R.append(np.hstack(r))
cv2.imwrite(sys.argv[6],np.vstack(R),[1,88])
