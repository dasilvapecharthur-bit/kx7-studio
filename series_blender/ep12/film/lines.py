import json,subprocess,numpy as np
SR=48000;K=1.04
def ld(f,af='anull'):return np.frombuffer(subprocess.run(f'ffmpeg -v error -i snd/{f}.mp3 -ac 1 -ar {SR} -af {af} -f f32le -'.split(),capture_output=True).stdout,np.float32)
W=json.load(open('snd/max_a_w.json'))
M=dict(m1=(0,3.7),m1b=(3.9,6.5),m2=(6.7,9.6),m3a=(9.9,11.2),m3b=(11.45,12.8),m3c=(13.1,16.1),m4=(16.35,18.6),m4b=(18.75,19.9),m5=(20.1,21.95),m5b=(22.1,24.3),m6=(24.5,26.95),m6b=(27.1,29.7),m7=(29.9,31.8),m8=(31.95,36.1),m9=(36.28,37.3),m9b=(37.4,38.5),m9c=(38.54,39.98),m10=(40.0,41.25),m10b=(41.25,42.95),m11=(42.97,44.04),m11b=(44.04,46.05),m11c=(46.15,47.4),m11d=(47.5,49.06),m12a=(49.08,50.05),m12b=(50.05,51.12),m12c=(51.12,52.4),m13=(52.45,53.64),m13b=(53.64,54.93),m13c=(54.93,57.3),m14=(57.35,59.8),m15=(59.84,61.2),m15b=(61.3,64.85),m16=(64.9,67.75),m17=(67.8,70.93),m17b=(70.92,73.6),m18=(73.68,76.5),m19=(76.6,78.95),m19b=(79.05,82.25),m20=(82.3,85.8),m21=(85.98,88.9),m21b=(89.1,90.4),m22=(90.5,93.95),m22b=(94.0,95.85),m22c=(95.9,97.55),m23=(97.6,100.2),m23b=(100.28,102.95),m23c=(103.03,104.1),m24a=(104.2,105.4),m24b=(105.42,106.7),m25=(106.78,108.3),m25b=(108.36,109.95))
KG=lambda f,a,b:[w for w in json.load(open(f'snd/{f}_w.json')) if a<=w['start']<b]
def S(t,a,b):
    w=t.split();n=[len(q)+1.5 for q in w];s=sum(n);o=[];p=a
    for q,k in zip(w,n):o.append(dict(text=q,start=p,end=p+(b-a)*k/s-.02));p+=(b-a)*k/s
    return o
OT=dict(b1=('boy_a',KG('boy_a',0,2.0)),b2=('boy_a',KG('boy_a',2.9,5.0)),
 s1=('boy_a',KG('boy_a',5.3,8.15)),s2=('boy_a',KG('boy_a',8.16,9.9)),s3=('boy_a',KG('boy_a',10.2,13.1)),
 g1=('old_a',KG('old_a',0,2.0)),g2=('old_a',KG('old_a',2.2,3.4)),g3=('old_a',KG('old_a',3.8,6.6)),g4=('old_a',KG('old_a',7.3,9.5)))
OT['j1']=('june_a',S('Barnaby?',.12,.74));OT['j1b']=('june_a',S('You came back!',1.24,2.28));OT['j2']=('june_a',S('Help me!',2.82,3.95));OT['j3']=('june_a',S('Bye bye, big boy!',5.24,6.62))
L={}
def cut(i,a,c,k,lo,hi,sq=None):
    s,e=c[0]['start'],c[-1]['end'];s0=max(lo+.005,s-.06,0);e0=min(hi,e+.20);w=[[q['text'],q['start'],q['end']] for q in c]
    x=a[int(s0/k*SR):int(e0/k*SR)].copy();ww=[[t,(p-s0)/k,(q-s0)/k] for t,p,q in w]
    if sq:
        for t0,cutd in sq:
            i0=int((t0-s0)/k*SR);n=int(cutd*SR);f=int(.02*SR);y=np.concatenate([x[:i0],x[i0+n:]]);y[i0-f:i0]=x[i0-f:i0]*np.linspace(1,0,f)+x[i0+n-f:i0+n]*np.linspace(0,1,f);x=y;ww=[[t,p-cutd if p>(t0-s0)/k else p,q-cutd if p>(t0-s0)/k else q] for t,p,q in ww]
    f=int(.012*SR);x[:f]*=np.linspace(0,1,f);x[-3*f:]*=np.linspace(1,0,3*f);x.astype(np.float32).tofile(f'snd/v_{i}.f32');h=SR//48;env=[float(np.sqrt((x[j*h:(j+1)*h+h]**2).mean())) for j in range(len(x)//h)];m=np.percentile(env,96);L[i]=dict(d=round(len(x)/SR,3),w=[[t,round(p,3),round(q,3)] for t,p,q in ww],e=[round(min(1.1,v/m),3) for v in env])
a=ld('max_a',f'rubberband=tempo={K}')
for i,(p,q) in M.items():cut(i,a,[w for w in W if p-.02<=w['start']<q-.05],K,p,q)
SQ={}
for i,(f,c) in OT.items():cut(i,ld(f),c,1.,0,99,SQ.get(i))
json.dump(L,open('lines.json','w'));print({k:(v['d'],' '.join(q[0] for q in v['w'])) for k,v in L.items()});print(sum(v['d'] for v in L.values()))
