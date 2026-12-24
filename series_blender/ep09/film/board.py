import cv2,numpy as np,sys
out=sys.argv[1];F=sys.argv[2:];n=3;w,h=720,1280
R=[]
for q in range(0,len(F),n):R.append(np.hstack([cv2.copyMakeBorder(cv2.resize(cv2.imread(f),(w,h),interpolation=cv2.INTER_AREA),6,6,6,6,cv2.BORDER_CONSTANT) for f in F[q:q+n]]))
cv2.imwrite(out,np.vstack(R),[1,92])
