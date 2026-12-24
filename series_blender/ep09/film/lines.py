import json,subprocess,numpy as np
SR=48000;K=1.045;W0=json.load(open('snd/max_words.json'));W=[];T_=0
for w in W0:
    if w['text'].startswith('['):T_=1
    if not T_:W.append(w)
    if w['text'].endswith(']'):T_=0
def ld(f,af='anull'):return np.frombuffer(subprocess.run(f'ffmpeg -v error -i snd/{f}.mp3 -ac 1 -ar {SR} -af {af} -f f32le -'.split(),capture_output=True).stdout,np.float32)
M=dict(m1=(0,5.4),m2=(5.9,13.4),m3=(13.6,21.5),m4=(21.65,24.4),m5=(24.6,27.8),m6=(27.8,29.33),m6b=(29.36,30.5),m8a=(32.25,35.46),m8b=(35.47,37.70),m8c=(37.72,39.85),m8d=(39.86,41.85),m8e=(41.86,45.72),m9a=(45.74,47.41),m9b=(47.41,50.1),m10=(50.12,52.5),m11a=(52.52,55.03),m11b=(55.06,59.08),m12a=(59.1,62.5),m12b=(62.52,66.2),m13=(66.25,71.3),m14=(71.33,73.4),m15a=(73.45,76.16),m15b=(76.18,80.76),m16=(80.8,84.28),m17a=(84.3,86.08),m17b=(86.1,93.06),m18a=(93.08,95.3),m18b=(95.32,96.87),m18c=(96.9,98.68))
# others : file, [(word,start,end)]
def S(t,a,b):
    w=t.split();n=[len(q)+1.5 for q in w];s=sum(n);o=[];p=a
    for q,k in zip(w,n):o.append(dict(text=q,start=p,end=p+(b-a)*k/s-.02));p+=(b-a)*k/s
    return o
OT=dict(b1=('boy_a',S('Mom?',.22,.64)),b2=('boy_a',S("What happens to the one who can't?",1.26,3.08)),b3=('boy_a',S('Mom...',6.5,6.78)+S("you're one of them.",7.48,8.40)),
 o1=('mom_a',S('Shh.',.26,.54)+S('Stay close to me.',1.08,1.74)),o2=('mom_a',S('Nobody saw anything.',2.52,4.0)),o3=('mom_a',S('Yes.',4.6,4.86)+S("And you're my son.",5.54,6.5)),o4=('mom_a',S('Now hold it tight.',7.0,7.98)+S('And never let it fall again.',8.38,9.82)),
 y1=('may_a',S('People of the town!',.06,1.1)+S('Masks...',1.7,2.32)+S('off!',2.66,2.92)),y2=('may_a',S('Ah.',3.94,4.24)+S('There you are.',5.12,5.88)))
L={}
def cut(i,a,c,k,lo,hi,sq=None):
    s,e=c[0]['start'],c[-1]['end'];s0=max(lo+.005,s-.06,0);e0=min(hi,e+.20);w=[[q['text'],q['start'],q['end']] for q in c]
    x=a[int(s0*k*0+s0/k*SR):int(e0/k*SR)].copy()
    ww=[[t,(p-s0)/k,(q-s0)/k] for t,p,q in w]
    if sq: # shorten the silence inside
        for t0,cutd in sq:
            i0=int((t0-s0)/k*SR);n=int(cutd*SR);f=int(.02*SR);y=np.concatenate([x[:i0],x[i0+n:]]);y[i0-f:i0]=x[i0-f:i0]*np.linspace(1,0,f)+x[i0+n-f:i0+n]*np.linspace(0,1,f);x=y;ww=[[t,p-cutd if p>(t0-s0)/k else p,q-cutd if q>(t0-s0)/k+.0 and p>(t0-s0)/k else q] for t,p,q in ww]
    f=int(.012*SR);x[:f]*=np.linspace(0,1,f);x[-3*f:]*=np.linspace(1,0,3*f);x.astype(np.float32).tofile(f'snd/v_{i}.f32');h=SR//48;env=[float(np.sqrt((x[j*h:(j+1)*h+h]**2).mean())) for j in range(len(x)//h)];m=np.percentile(env,96);L[i]=dict(d=round(len(x)/SR,3),w=[[t,round(p,3),round(q,3)] for t,p,q in ww],e=[round(min(1.1,v/m),3) for v in env])
a=ld('max_a',f'rubberband=tempo={K}')
for i,(p,q) in M.items():
    c=[w for w in W if w['start']>=p-.02 and w['start']<q-.05 and not w['text'].startswith('[')];cut(i,a,c,K,p,q)
SQ=dict(b3=[(6.95,.25)],o1=[(.75,.18)],o3=[(5.05,.22)],o4=[],y1=[(1.3,.2)],y2=[(4.5,.25)])
for i,(f,c) in OT.items():cut(i,ld(f),c,1.,0,99,SQ.get(i))
json.dump(L,open('lines.json','w'));print({k:(v['d'],' '.join(q[0] for q in v['w'])) for k,v in L.items()});print(sum(v['d'] for v in L.values()))
