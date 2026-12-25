import os;os.environ['OPENCV_LOG_LEVEL']='OFF'
import cv2,numpy as np,sys
a,b,st,out=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];R=[]
for i in range(a,b,st):
    im=cv2.imread(f'fr/{i:05d}.jpg',cv2.IMREAD_REDUCED_COLOR_4);im=np.zeros((320,180,3),np.uint8) if im is None else cv2.resize(im,(180,320),interpolation=cv2.INTER_AREA)
    cv2.putText(im,str(i),(4,14),0,.45,(255,255,255),1);R.append(im)
W=16;R+=[R[0]*0]*(-len(R)%W);cv2.imwrite(out,np.vstack([np.hstack(R[i:i+W]) for i in range(0,len(R),W)]),[1,85])
