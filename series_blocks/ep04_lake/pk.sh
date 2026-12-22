rm -rf pk; mkdir pk; timeout ${2:-250} node drive.js peek $1 2>&1 | grep -v "404\|^[0-9.]* [0-9]*$" | cut -c1-900
python3 - <<'P'
import cv2,glob,numpy as np
f=sorted(glob.glob('pk/*.jpg'));I=[]
for a in f:
    i=cv2.resize(cv2.imread(a),(324,576),interpolation=3);cv2.putText(i,a[3:9],(8,24),0,.7,(0,255,255),2);I.append(i)
c=7
while len(I)%c:I.append(I[0]*0)
cv2.imwrite('/tmp/s.jpg',np.vstack([np.hstack(I[i:i+c]) for i in range(0,len(I),c)]))
P
