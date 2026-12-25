import json,sys,subprocess,os,glob,cv2,numpy as np,shutil
n=int(sys.argv[2]);names=sys.argv[3:];S={s[0]:s for s in json.load(open('cues.json'))['s']}
W=300;D='lbs';shutil.rmtree(D,ignore_errors=True);os.makedirs(D);T=[]
for q in names:
    _,a,d=S[q];T.append([round(a+d*(i+.25)/(n-.5),2) for i in range(n)])
A=[t for r in T for t in r]
P=[subprocess.Popen(['node','drive.js','peek',','.join(map(str,A[i::2]))],env={**os.environ,'WW':str(W),'PK':D,'FAST':'1','N':os.environ.get('N','1,2,3,4')},stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True) for i in(0,1)]
O=''.join(p.communicate()[0] for p in P)
print('\n'.join([l[:300] for l in O.split('\n') if 'rror' in l and '404' not in l][:8]))
R=[]
for q,ts in zip(names,T):
    r=[]
    for t in ts:
        f=cv2.imread(f'{D}/{t:06.2f}.jpg');f=np.zeros((W*16//9,W,3),np.uint8) if f is None else f;f=cv2.resize(f,(260,462));cv2.putText(f,f'{q} {t:.2f}',(4,18),0,.55,(255,255,255),2);r.append(f)
    R.append(np.hstack(r))
cv2.imwrite(sys.argv[1],np.vstack(R),[1,88])
