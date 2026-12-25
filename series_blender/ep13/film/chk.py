import cv2,numpy as np,sys,json,math
C=json.load(open('cues.json'))['s'];R=[]
for nm in sys.argv[2:]:
    n,a,d=[c for c in C if c[0]==nm][0]
    for k in(.12,.4,.68,.94):
        f=int((a+d*k)*30);im=cv2.imread(f'fr/{f:05d}.jpg')
        im=cv2.resize(im,(380,676),interpolation=cv2.INTER_AREA) if im is not None else np.zeros((676,380,3),np.uint8)
        cv2.putText(im,f'{nm} {f}',(6,22),0,.7,(255,255,255),2);R.append(im)
W=8;R+=[np.zeros_like(R[0])]*(-len(R)%W)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(R[i:i+W]) for i in range(0,len(R),W)]),[1,88])
