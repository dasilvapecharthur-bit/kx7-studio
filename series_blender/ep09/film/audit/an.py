import json,numpy as np,sys
R=json.load(open('a0.json'))+json.load(open('a1.json'));S=json.load(open('cues.json'))['s']
KEY=['Lx','Ly','Lz','Rx','Ry','Rz','h2','h0','st','sx','hz','sq','gx','gy']
def look(n,a,d):
    L=[r for r in R if a-1e-6<=r['t']<a+d-1e-6]
    out=[]
    for h in('boy','mom','mayor','baker','teacher','twa','twb','candle','man','guest','girl','fa','fm','fk'):
        X=[r['o'][h] for r in L if h in r['o']]
        if len(X)<6:continue
        hd=np.array([x['hd'] for x in X]);sc=np.array([x['hs'] for x in X]);h0=np.array([x['h0'] for x in X]);h1=np.array([x['h1'] for x in X]);s0=np.array([x['s0'] for x in X]);s1=np.array([x['s1'] for x in X]);q=np.array([x['q'] for x in X]);vis=np.array([x['vis'] for x in X]);F=np.array([x['F'] for x in X]);blk=np.array([x['blk'] for x in X])
        on=((sc[:,0]>-60)&(sc[:,0]<1140)&(sc[:,1]>0)&(sc[:,1]<1920)&(sc[:,2]>0)).mean()
        px=1080*1.0/np.maximum(.5,sc[:,2]) # rough px per unit
        def sp(P):v=np.linalg.norm(np.diff(P,axis=0),axis=1);return v
        vh,v0,v1=sp(hd),sp(h0),sp(h1);v=np.maximum(np.maximum(vh,v0),v1)
        # still : longest run with everything below 0.004 unit/frame
        lo=v<.0045;run=b=0
        for z in lo:run=run+1 if z else 0;b=max(b,run)
        # pops : acceleration in units/frame^2
        pop=[]
        for nm,P in(('tete',hd),('mainG',h0),('mainD',h1)):
            A=np.linalg.norm(np.diff(P,2,axis=0),axis=1);k=int(A.argmax());pop.append((nm,round(float(A[k]),2),round(L[k+1]['t']-a,2)))
        pop=[p for p in pop if p[1]>.22]
        # twinning
        L_=q[:,:3]*[-1,1,1];tw=float((np.linalg.norm(L_-q[:,3:6],axis=1)<.12).mean())
        # feet
        fs=0;ff=[]
        for f in('fL','fR'):
            for i in range(1,len(X)):
                p,c=X[i-1][f],X[i][f]
                if p and c and p.get('w') and c.get('w') and abs(p.get('p') or 0)<.02 and abs(c.get('p') or 0)<.02:ff.append(np.hypot(p['w'][0]-c['w'][0],p['w'][1]-c['w'][1]))
        fs=max(ff) if ff else 0
        nb=int(((blk[1:]>.5)&(blk[:-1]<=.5)).sum());bt=[round(L[i+1]['t']-a,2) for i in range(len(blk)-1) if blk[i+1]>.5>=blk[i]]
        fr=float((vis>.15).mean());ran=np.ptp(q,axis=0)
        out.append(f"  {h:5} cadre {on:.0%} visage {fr:.0%} | amplitude tete {np.ptp(hd,axis=0).max():.2f} mains {np.ptp(h0,axis=0).max():.2f}/{np.ptp(h1,axis=0).max():.2f} | immobile max {b/24:.1f}s | jumelles {tw:.0%} | pops {pop} | pied {fs:.3f} | clign {bt} | sq {q[:,11].min():.2f}-{q[:,11].max():.2f}")
    return out
for n,a,d in S:
    if len(sys.argv)>1 and n not in sys.argv[1:]:continue
    o=look(n,a,d)
    if o:print(f'{n} {a:.1f} ({d}s)');print('\n'.join(o))
