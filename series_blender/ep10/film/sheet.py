import cv2,sys,numpy as np,glob
n,w=[int(x) for x in sys.argv[1].split('x')];F=sorted(sys.argv[3:]);R=[]
for q in range(0,len(F),n):
    r=[]
    for f in F[q:q+n]:i=cv2.resize(cv2.imread(f),(w,w*16//9),interpolation=cv2.INTER_AREA);cv2.putText(i,f.split('/')[-1][:-4],(6,20),0,.55,(255,255,255),2);r.append(i)
    r+=[r[0]*0]*(n-len(r));R.append(np.hstack(r))
cv2.imwrite(sys.argv[2],np.vstack(R),[1,90])
