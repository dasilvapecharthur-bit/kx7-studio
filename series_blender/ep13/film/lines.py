import json,subprocess,numpy as np
SR=48000;K=1.04
def ld(f,af='anull'):return np.frombuffer(subprocess.run(f'ffmpeg -v error -i snd/{f}.mp3 -ac 1 -ar {SR} -af {af} -f f32le -'.split(),capture_output=True).stdout,np.float32)
W=json.load(open('snd/max_b_w.json'));KW=json.load(open('snd/mon_b_w.json'))
M=dict(m1=(0,3.9),m2=(4.1,5.3),m3=(5.6,7.3),m4=(7.5,9.1),m5=(9.2,13.3),m6=(13.4,16.3),m7a=(16.5,17.5),m7b=(17.6,18.5),m7c=(18.6,19.7),m8=(19.9,23.9),m9a=(24.1,25.6),m9b=(25.75,27.2),m9c=(27.35,28.9),m10=(29.25,31.65),m11a=(31.8,32.6),m11b=(32.8,33.5),m11c=(33.7,34.6),m11d=(34.8,35.6),m12a=(35.8,38.0),m12b=(38.2,40.8),m12c=(41.0,42.1),m13=(42.2,46.6),m13c=(46.75,48.7),m14a=(48.85,50.2),m14b=(50.3,51.95),m14c=(52.05,54.4),m14d=(54.45,56.2),m14e=(56.25,57.2),m14f=(57.28,58.1),m14g=(58.2,59.2),m15=(59.3,60.85),m16a=(60.95,62.55),m16b=(62.6,64.45),m17=(64.55,66.78),m17c=(66.8,69.48),m18=(69.45,72.55),m18d=(72.58,76.35),m19=(76.45,78.95),m19c=(79.0,80.45),m20a=(80.5,81.65),m20b=(81.7,82.95),m21=(83.0,85.55),m22a=(85.56,87.9),m22b=(87.95,89.7),m23a=(89.75,91.6),m23b=(91.7,93.2),m24=(93.3,97.7),m25a=(97.8,100.75),m25b=(100.82,102.2),m25c=(102.22,103.5),m26a=(103.6,104.3),m26b=(104.65,106.6),m26c=(106.75,107.8),m27=(107.9,109.5))
def S(t,a,b):
    w=t.split();n=[len(q)+1.5 for q in w];s=sum(n);o=[];p=a
    for q,k in zip(w,n):o.append(dict(text=q,start=p,end=p+(b-a)*k/s-.02));p+=(b-a)*k/s
    return o
KG=lambda a,b:[w for w in KW if a<=w['start']<b]
OT=dict(k1=('mon_b',KG(0,2.3)),k2=('mon_b',KG(2.9,4.0)),k3=('mon_b',KG(4.7,6.9)),k4=('mon_b',KG(7.2,9.6)),
 c1=('kid_b',S('Mom...',.29,.60)+S('why is the floor warm?',1.17,2.55)),c2=('kid_b',S("It's not the knocking.",3.2,4.22)),c3=('kid_b',S("It's the house.",4.81,5.70)),c4=('kid_b',S('Pull!',6.1,6.55)+S('Pull!',6.85,7.5)),
 p1=('dad_b',S("Don't move.",.12,.9)+S("Don't even breathe.",1.2,2.42)),p2=('dad_b',S("It won't open!",3.21,4.15)+S("The door won't open!",4.43,5.75)))
L={}
def cut(i,a,c,k,lo,hi,sq=None):
    s,e=c[0]['start'],c[-1]['end'];s0=max(lo+.005,s-.06,0);e0=min(hi,e+.20);w=[[q['text'],q['start'],q['end']] for q in c]
    x=a[int(s0/k*SR):int(e0/k*SR)].copy();ww=[[t,(p-s0)/k,(q-s0)/k] for t,p,q in w]
    if sq:
        for t0,cutd in sq:
            i0=int((t0-s0)/k*SR);n=int(cutd*SR);f=int(.02*SR);y=np.concatenate([x[:i0],x[i0+n:]]);y[i0-f:i0]=x[i0-f:i0]*np.linspace(1,0,f)+x[i0+n-f:i0+n]*np.linspace(0,1,f);x=y;ww=[[t,p-cutd if p>(t0-s0)/k else p,q-cutd if p>(t0-s0)/k else q] for t,p,q in ww]
    f=int(.012*SR);x[:f]*=np.linspace(0,1,f);x[-3*f:]*=np.linspace(1,0,3*f);x.astype(np.float32).tofile(f'snd/v_{i}.f32');h=SR//48;env=[float(np.sqrt((x[j*h:(j+1)*h+h]**2).mean())) for j in range(len(x)//h)];m=np.percentile(env,96);L[i]=dict(d=round(len(x)/SR,3),w=[[t,round(p,3),round(q,3)] for t,p,q in ww],e=[round(min(1.1,v/m),3) for v in env])
a=ld('max_b',f'rubberband=tempo={K}')
for i,(p,q) in M.items():cut(i,a,[w for w in W if p-.02<=w['start']<q-.05],K,p,q)
SQ=dict(c1=[(.72,.32)],p1=[],k1=[(.85,.28)],k3=[],k4=[(8.08,.2)])
for i,(f,c) in OT.items():cut(i,ld(f),c,1.,0,99,SQ.get(i))
json.dump(L,open('lines.json','w'));print({k:(v['d'],' '.join(q[0] for q in v['w'])) for k,v in L.items()});print(sum(v['d'] for v in L.values()))
