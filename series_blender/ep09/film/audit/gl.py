import cv2,numpy as np,json
S={round(a*24+.499) for n,a,d in json.load(open('cues.json'))['s']}
F=[cv2.resize(cv2.imread(f'fr/{i:05d}.jpg',cv2.IMREAD_REDUCED_GRAYSCALE_8),(68,120),interpolation=cv2.INTER_AREA).astype(np.int16) for i in range(3986)]
d=lambda a,b:np.abs(F[a]-F[b]).mean()
out=[]
for i in range(1,3985):
    a,b,c=d(i-1,i),d(i,i+1),d(i-1,i+1)
    if min(a,b)>2.2 and c<.62*min(a,b)*1.0:out.append((i,round(i/24,2),round(a,1),round(b,1),round(c,1)))
print('images isolees',out)
D=[d(i,i+1) for i in range(3985)];fz=[];r=0
for i,x in enumerate(D):
    r=r+1 if x<.03 else 0
    if r==12:fz.append(round(i/24,2))
print('gels',fz);import statistics
pk=[(i+1,round((i+1)/24,2),round(D[i],1)) for i in range(1,3984) if D[i]>4*max(D[i-1],D[i+1],.6) and (i+1) not in S and i+2 not in S and i not in S];print('sauts hors coupe',pk)
