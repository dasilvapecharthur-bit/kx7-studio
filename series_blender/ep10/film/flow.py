import cv2,numpy as np,json,sys,os
D=sys.argv[1];fps=float(sys.argv[2]);S=json.load(open('cues.json'))['s'];R=[]
for n,a,d in S:
    P=None;m=[]
    for i in range(int((a+.04)*fps)+1,int((a+d-.04)*fps)):
        p=f'{D}/{i:05d}.jpg';f=cv2.imread(p) if os.path.exists(p) else None
        if f is None:P=None;continue
        g=cv2.cvtColor(cv2.resize(f,(144,256),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY)
        if P is not None:
            fl=cv2.calcOpticalFlowFarneback(P,g,None,.5,3,15,3,5,1.2,0);c=np.median(fl.reshape(-1,2),0);r=np.linalg.norm(fl-c,axis=2);m.append((np.linalg.norm(c)*fps/2.56,np.percentile(r,90)*fps/2.56))
        P=g
    if m:q=np.mean(m,0);R.append((n,d,q[0],q[1]))
X=np.array([r[2:] for r in R]);print('camera moy %.1f med %.1f | sujets moy %.1f med %.1f'%(X[:,0].mean(),np.median(X[:,0]),X[:,1].mean(),np.median(X[:,1])))
print(' | '.join(f'{n} {c:.1f}/{s:.0f}' for n,d,c,s in R))
