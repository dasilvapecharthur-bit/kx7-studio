import cv2,numpy as np
c=cv2.VideoCapture('final/In_My_Town_Whale.mp4'); F=[]; big={}
want=[0,95,190,240,382,410,470,540,650,745,850,985,1110,1150,1184,1194,1205,1214,1222,1235,1250,1262,1268,1274,1282,1295,1310,1324,1335,1360,1380,1400,1440,1455,1475,1493]
i=0
while True:
    ok,f=c.read()
    if not ok: break
    F.append(cv2.resize(f,(108,192)).astype(np.float32))
    if i in want: big[i]=cv2.resize(f,(200,356))
    i+=1
F=np.array(F); d=np.abs(np.diff(F,axis=0)).mean((1,2,3)); cut=[round(x*24) for x in [3.1,4.8,7.22,8,8.93,12.42,15.3,16.42,17.75,18.75,21.72,22.83,26.25,27.6,29.08,34.42,38.2,40.12,41.6,44.5,46.68,49.25,50.5833,52.5833,55.25,58.15,61.75]]
sp=[(k+1,round(float(d[k]),1)) for k in range(2,len(d)-2) if d[k]>2.6*np.median(d[max(0,k-6):k+7])+2 and min(abs(k+1-q) for q in cut)>2]
print(i,'spikes',sp,'loop',round(float(np.abs(F[-1]-F[0]).mean()),2),'dups',int((d<.05).sum()))
K=sorted(big); cv2.imwrite('out/s.png',np.vstack([np.hstack([big[k] for k in K[r:r+12]]) for r in range(0,36,12)]))
