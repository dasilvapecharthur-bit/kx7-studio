import json,subprocess,numpy as np
W=json.load(open('snd/w_raw.json'));SR=48000
def P(s):return [dict(text=a,start=float(b),end=float(c)) for a,b,c in(q.split('|') for q in s.split())]
AM=["No,|.16|.68 no,|.8|1.12 little|1.2|1.44 one.|1.52|2.04 Not|2.32|2.48 with|2.56|2.72 your|2.84|2.96 ears.|3.04|3.84","With|4.16|4.32 your|4.4|4.56 hand.|4.64|5.4","Only|6.8|7.12 the|7.16|7.2 echo.|7.36|8.08","One|8.48|8.64 day,|8.72|9.24 this|9.28|9.44 rope|9.52|9.84 will|9.92|10.0 be|10.08|10.16 yours.|10.24|11.04 Until|11.36|11.6 you're|11.68|11.84 big|11.92|12.0 enough...|12.08|12.72 start|13.04|13.28 with|13.36|13.44 this|13.52|13.68 one.|13.76|14.32","Sixty|15.76|16.24 years...|16.4|17.12 I|17.44|17.52 thought|17.6|17.84 it|17.92|18.0 was|18.08|18.24 the|18.28|18.32 echo.|18.4|19.04"]
NE=["What|.16|.4 is|.48|.72 that?|.88|1.44","Grandpa?|2.24|3.16","Grandpa!|3.52|4.28","Come|5.0|5.04 on...|5.12|5.56 come|5.76|5.92 on!|6.0|6.48 Please!|6.72|7.56","It|8.16|8.24 was|8.32|8.56 never|8.64|8.88 the|8.96|9.12 echo...|9.2|10.0","It|10.48|10.56 was|10.64|10.88 you.|10.96|11.68"]
def lines(n):
    if n=='amos_a':return [P(s) for s in AM]
    if n=='nell_a':return [P(s) for s in NE]
    out=[];tag=0;cur=[]
    for w in W[n]:
        t=w['text']
        if t.startswith('['):
            if cur:out.append(cur);cur=[]
            tag=1
        if not tag:cur.append(w)
        if t.endswith(']'):tag=0
    if cur:out.append(cur)
    return out
ids=dict(mx1=['m%d'%i for i in range(1,16)],amos_a=['a1','a2','a3','a4','a5'],nell_a=['n1','n2','n3','n4','n5','n6'])
L={}
for n,I in ids.items():
    a=np.frombuffer(subprocess.run(f'ffmpeg -v error -i snd/{n}.mp3 -ac 1 -ar {SR} -f f32le -'.split(),capture_output=True).stdout,np.float32);ls=lines(n);assert len(ls)==len(I),(n,len(ls))
    for k,(i,c) in enumerate(zip(I,ls)):
        s=c[0]['start'];e=c[-1]['end'];lo=ls[k-1][-1]['end'] if k else 0;hi=ls[k+1][0]['start'] if k+1<len(ls) else len(a)/SR
        if i=='a3':lo=5.45;s=5.6 # keep the chuckle
        if i=='a5':s=14.6;lo=14.4
        if i=='a2':hi=5.6
        if i=='a4':hi=14.6
        s0=max(lo+.02,s-.06);e0=min(hi-.02,e+.22);x=a[int(s0*SR):int(e0*SR)].copy();f=int(.012*SR);x[:f]*=np.linspace(0,1,f);x[-2*f:]*=np.linspace(1,0,2*f)
        x.astype(np.float32).tofile(f'snd/v_{i}.f32');h=SR//48;env=[float(np.sqrt((x[j*h:(j+1)*h+h]**2).mean())) for j in range(len(x)//h)];m=np.percentile(env,96)
        L[i]=dict(d=round(len(x)/SR,3),w=[[w['text'],round(w['start']-s0,3),round(w['end']-s0,3)] for w in c],e=[round(min(1.1,v/m),3) for v in env])
json.dump(L,open('lines.json','w'));print({k:v['d'] for k,v in L.items()})
