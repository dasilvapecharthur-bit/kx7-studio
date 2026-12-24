import cv2,numpy as np,sys,os
a,b,st,cols,w,o=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),sys.argv[6]
R=[];h=w*16//9
for i in range(a,b,st):
    p=f'fr/{i:05d}.jpg'
    if not os.path.exists(p):continue
    im=cv2.resize(cv2.imread(p,cv2.IMREAD_REDUCED_COLOR_2),(w,h),interpolation=cv2.INTER_AREA);cv2.putText(im,f'{i/24:.1f}',(4,16),0,.5,(255,255,255),1,cv2.LINE_AA);R.append(im)
while len(R)%cols:R.append(R[0]*0)
cv2.imwrite(o,np.vstack([np.hstack(R[k:k+cols]) for k in range(0,len(R),cols)]),[1,86])
