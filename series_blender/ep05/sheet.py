import cv2,numpy as np,sys,glob
F=sys.argv[2:];h=int(sys.argv[1].split('x')[1]) if 'x' in sys.argv[1] else 640;w=h*9//16;n=int(sys.argv[1].split('x')[0])
R=[]
for q in range(0,len(F),n):
    r=[]
    for f in F[q:q+n]:a=cv2.resize(cv2.imread(f),(w,h),interpolation=cv2.INTER_AREA);cv2.putText(a,f.split('/')[-1][:-4],(6,20),0,.55,(255,255,255),2);r.append(a)
    r+=[r[0]*0]*(n-len(r));R.append(np.hstack(r))
cv2.imwrite('sheet.jpg',np.vstack(R),[1,90])
