import shapefile,cv2,numpy as np
from scipy.ndimage import distance_transform_edt as edt
W,H=4320,2160
def ras(f):
    m=np.zeros((H,W),np.uint8)
    for s in shapefile.Reader(f).shapes():
        P=s.points;ps=list(s.parts)+[len(P)]
        rings=[np.round(np.stack([(np.array(P[a:b])[:,0]+180)/360*W*16,(90-np.array(P[a:b])[:,1])/180*H*16],1)).astype(np.int32) for a,b in zip(ps,ps[1:])]
        cv2.fillPoly(m,rings,1,shift=4)   # even-odd => holes ok
    return m
L=[('L_0',0),('K_200',200),('J_1000',1000),('I_2000',2000),('H_3000',3000),('G_4000',4000),('F_5000',5000),('E_6000',6000),('D_7000',7000),('C_8000',8000),('B_9000',9000),('A_10000',10000)]
M=[(ras(f+'.shp'),d) for f,d in L]
dep=np.zeros((H,W),np.float32)
for i,(m,d) in enumerate(M):
    nx=M[i+1][0] if i+1<len(M) else np.zeros_like(m); dn=M[i+1][1] if i+1<len(M) else d+900
    band=(m>0)&(nx==0)
    a=edt(m>0); b=edt(nx==0) if nx.any() else np.full(m.shape,60.)
    dep[band]=(d+(dn-d)*np.clip(a/(a+b),0,1))[band]
top=cv2.resize(cv2.imread('../node_modules/three-globe/example/img/earth-topology.png',-1),(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)
sea=M[0][0]>0
land=np.clip(top,0,255)/248*8000
el=np.where(sea,-dep,np.maximum(land,5)); el=cv2.GaussianBlur(el,(0,0),1.2)*(1)+0
el=np.where(sea,np.minimum(el,-2),np.maximum(el,2)).astype(np.float32)
np.save('elev.npy',el.astype(np.int16))
lat=np.deg2rad(90-(np.arange(H)+.5)/H*180);w=np.cos(lat)[:,None]*np.ones((1,W));A=5.1007e8*w/w.sum()
print('ocean frac',A[sea].sum()/5.1007e8,'mean depth',-(el*A)[sea].sum()/A[sea].sum(),'vol Mkm3',-(el*A)[sea].sum()/1e9,'mean land',(el*A)[~sea].sum()/A[~sea].sum())
def lon(x):return int((x+180)/360*W)
def pt(la,lo):return el[int((90-la)/180*H),lon(lo)]
for n,a,b in[('Everest',27.99,86.92),('Quito',-.2,-78.5),('Denver',39.7,-105),('Lhasa',29.6,91),('Mariana',11.35,142.2),('SPole',-89.5,0),('Greenland',72,-40)]:print(n,pt(a,b))
V=-(el*A)[sea].sum()
for HH in(11.03,):
  for s in(1,.9,.75,.5,.25,0):
    off=-(1-s*s)*HH*1000*np.cos(lat)[:,None]**2
    lo,hi=-3000,14000
    for _ in range(40):
        C=(lo+hi)/2;d=np.maximum(C+off-el,0)
        if (d*A).sum()>V:hi=C
        else:lo=C
    sl=C+off;wet=sl>el
    eq=wet[H//2-12:H//2+12].mean()
    print('spin',s,'pole',round(C),'equator',round(float(sl[H//2,0])),'land%',round(100*(1-(A*wet).sum()/5.1007e8),1),'eq wet',round(float(eq),2),{n:round(float(sl[int((90-a)/180*H),0]-pt(a,b))) for n,a,b in[('London',51.5,-.1),('Paris',48.85,2.35),('NYC',40.7,-74),('Chicago',41.9,-87.6),('Rome',41.9,12.5),('LA',34,-118.2),('Tokyo',35.7,139.7),('Cairo',30,31.2),('Miami',25.8,-80.2),('BA',-34.6,-58.4),('Sydney',-33.9,151.2),('Moscow',55.75,37.6)]})
