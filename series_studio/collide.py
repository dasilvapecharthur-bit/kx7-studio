# nobody goes through anybody . solve() moves bodies and hands apart over the whole film, check() looks at the real meshes
import numpy as np,time,math,bpy
from act import pose
BN=['hip','chest','head','ua0','fa0','ha0','ua1','fa1','ha1','th0','sh0','ft0','th1','sh1','ft1'];ARM={4:0,5:0,7:1,8:1};CORE=[i for i in range(15) if i not in ARM]
def dominant(o):
    n=len(o.data.vertices);W=np.zeros((n,len(o.vertex_groups)),np.float32)
    for v in o.data.vertices:
        for g in v.groups:W[v.index,g.group]=g.weight
    return W.argmax(1),[g.name for g in o.vertex_groups]
def boxes(b):
    if hasattr(b,'_bx'):return b._bx
    o=b.o;V=np.empty(len(o.data.vertices)*3,np.float32);o.data.vertices.foreach_get('co',V);V=V.reshape(-1,3);d,nm=dominant(o);C=np.zeros((15,3));H=np.full((15,3),.02)
    for i,q in enumerate(BN):
        k=[j for j,x in enumerate(nm) if x==q or (q=='chest' and x=='prop')]
        P=V[np.isin(d,k)]
        if len(P)<8:continue
        P=P-b.RJ[q];lo,hi=np.percentile(P,.2,0),np.percentile(P,99.8,0);C[i]=(lo+hi)/2;H[i]=(hi-lo)/2
    b._bx=(C*b.tall,H*b.tall);return b._bx
def sat(Ra,ca,ha,Rb,cb,hb):
    """K boxes against K boxes -> depth, normal (b to a) and the best sideways push"""
    K=len(ca);D=ca-cb;A=[Ra[:,:,i] for i in range(3)]+[Rb[:,:,i] for i in range(3)]+[np.cross(Ra[:,:,i],Rb[:,:,j]) for i in range(3) for j in range(3)]
    best=np.full(K,1e9);N=np.zeros((K,3));bh=np.full(K,1e9);Nh=np.zeros((K,3));sep=np.zeros(K,bool)
    for a in A:
        l=np.linalg.norm(a,axis=1);ok=l>.05;a=a/np.maximum(l,1e-6)[:,None];d=(D*a).sum(1);s=np.where(d<0,-1.,1.)
        p=(np.abs(np.einsum('kij,ki->kj',Ra,a))*ha).sum(1)+(np.abs(np.einsum('kij,ki->kj',Rb,a))*hb).sum(1)-np.abs(d);p=np.where(ok,p,1e8);sep|=p<=0;a=a*s[:,None]
        m=p<best;best[m]=p[m];N[m]=a[m];h=np.hypot(a[:,0],a[:,1]);ph=np.where(h>.35,p/np.maximum(h,.01),1e8);m=ph<bh;bh[m]=ph[m];Nh[m]=np.c_[a[m,0]/h[m],a[m,1]/h[m],0*h[m]]
    best[sep]=0;bh[sep]=0;return best,N,bh,Nh
def smooth(x,s,seg):
    r=int(3*s);g=np.exp(-.5*(np.arange(-r,r+1)/s)**2);g/=g.sum();o=np.zeros_like(x)
    for a,b in seg:
        q=np.pad(x[a:b],((r,r),)+((0,0),)*(x.ndim-1),'edge')
        for c in np.ndindex(x.shape[1:]):o[(slice(a,b),)+c]=np.convolve(q[(slice(None),)+c],g,'valid')
    return o
def solve(C,fns,N,fps,seg,vis,fixed=('boy',),it=84,gap=.07,log=True,self_tol=.42,cache=None,touch=None):
    """returns fns that keep everybody in his own space . seg = [(frame,frame)] shots, vis(name,frame)"""
    names=list(C);n=len(names);F={k:[fns[k](i/fps) for i in range(N)] for k in names};off=np.zeros((n,N,2));ho=np.zeros((n,N,2,3));Vis=np.array([[vis(k,i) for i in range(N)] for k in names]);T0=time.time();bx=[boxes(C[k]) for k in names]
    R=np.zeros((n,N,15,3,3));X=np.zeros((n,N,15,3));dirty=np.ones((n,N),bool)
    def call(a,i):
        f,k=F[names[a]][i];f=dict(f);f['p']=f['p']+np.array((off[a,i,0],off[a,i,1],0));k=dict(k);t=C[names[a]].tall
        if 'R' in k and k['R'] and 'w' in k['R']:pass
        k['ho']=ho[a,i]/t;return f,k
    mass=np.array([0. if k in fixed else 1. for k in names])
    import os
    if cache and os.path.exists(cache):d_=np.load(cache);off[:]=d_['off'];ho[:]=d_['ho'];it=0
    for z in range(it):
        for a in range(n):
            b=C[names[a]]
            for i in range(N):
                if Vis[a,i] and dirty[a,i]:
                    f,k=call(a,i);M=pose(b,f,**k)
                    for j,q in enumerate(BN):R[a,i,j]=M[q][0];X[a,i,j]=M[q][1]*b.tall+M[q][0]@bx[a][0][j]
        P=np.zeros((n,N,2));PW=np.zeros((n,N));Hp=np.zeros((n,N,2,3));Hw=np.zeros((n,N,2));bad=0;worst=0
        for a in range(n):
            for b in range(a,n):
                both=Vis[a]&Vis[b]
                if not both.any():continue
                ha,hb=bx[a][1]+gap/2,bx[b][1]+gap/2;fr=np.nonzero(both)[0];d=np.linalg.norm(X[a][fr][:,:,None]-X[b][fr][:,None],axis=-1);rr=np.linalg.norm(ha,axis=1)[:,None]+np.linalg.norm(hb,axis=1)[None]
                hit=d<rr[None]
                if a==b:
                    m=np.zeros((15,15),bool)
                    for p in(4,5,7,8):
                        for q in(0,1,2,9,12,3,6,4,5,7,8):
                            if q in ARM and ARM[q]==ARM[p] or (q in(3,6) and (q==3)==(ARM[p]==0)):continue
                            if q in ARM and q<p:continue
                            m[p,q]=1
                    hit&=m[None]
                g,p,q=np.nonzero(hit)
                if not len(g):continue
                f=fr[g];de,nn,dh,nh=sat(R[a,f,p],X[a,f,p],ha[p],R[b,f,q],X[b,f,q],hb[q])
                if a==b:
                    de=np.maximum(0,de-self_tol)
                    for j in np.nonzero(de>0)[0]:# a hand that was placed on purpose stays
                        if ('R','L')[ARM[p[j]]] in F[names[a]][f[j]][1]:de[j]=0
                if touch and a!=b:# wanted contact, placed by hand
                    for j in np.nonzero(de>0)[0]:
                        if touch(names[a],p[j],names[b],q[j],f[j]):de[j]=dh[j]=0
                w=de>.004
                if a!=b:bad+=len(np.unique(f[w]));worst=max(worst,de.max())
                pw={}
                for j in np.nonzero(w)[0]:
                    pa,pb,i=p[j],q[j],f[j];aa,ab=pa in ARM,pb in ARM;late=z>it*.25 and a!=b
                    if aa or ab:
                        s=.55 if aa and ab else 1.
                        if aa:
                            u=ARM[pa];g_=1.5 if pa in(4,7) else 1.
                            if de[j]>Hw[a,i,u]:Hw[a,i,u]=de[j];Hp[a,i,u]=nn[j]*de[j]*s*g_
                        if ab:
                            u=ARM[pb];g_=1.5 if pb in(4,7) else 1.
                            if de[j]>Hw[b,i,u]:Hw[b,i,u]=de[j];Hp[b,i,u]=-nn[j]*de[j]*s*g_
                    if a!=b and (not(aa or ab) or late):
                        k=dh[j]*(1. if not(aa or ab) else .5);ma,mb=mass[a],mass[b];S=max(ma+mb,1e-6);ma,mb=ma/S,mb/S
                        if k>pw.get(i,(0,))[0]:pw[i]=(k,nh[j,:2]*k*ma,-nh[j,:2]*k*mb)
                for i,(k,u,v) in pw.items():P[a,i]+=u;P[b,i]+=v;PW[a,i]=PW[b,i]=1
        if log and (z%6==0 or bad==0):print('  pass',z,'frames x pairs that touch',bad,'worst %.2f'%worst,round(time.time()-T0),'s',flush=True)
        if not PW.any() and not Hw.any():break
        s=6. if z<it*.35 else 4. if z<it*.7 else 2.8;o0,h0=off.copy(),ho.copy()
        for a in range(n):
            if PW[a].any():off[a]+=(.9 if z<it*.7 else 1.2)*smooth(P[a],s,seg)
            if Hw[a].any():ho[a]+=1.1*smooth(Hp[a],4.,seg);l=np.linalg.norm(ho[a],axis=-1,keepdims=True);ho[a]*=np.minimum(1,1.15/np.maximum(l,1e-6))
        dirty=(np.abs(off-o0).max(-1)>1e-4)|(np.abs(ho-h0).reshape(n,N,-1).max(-1)>1e-4)
    if cache and it:np.savez(cache,off=off,ho=ho)
    T={}
    for a,k in enumerate(names):
        def fn(t,a=a):
            i=min(N-1,max(0,int(round(t*fps))));return call(a,i)
        T[k]=fn
    return T,dict(off=off,ho=ho,names=names)
def check(C,sc,frames,vis,at=None,log=True):
    """triangles against triangles on the final meshes"""
    from mathutils.bvhtree import BVHTree
    D={k:dominant(C[k].o) for k in C};bad=[]
    for i in frames:
        sc.frame_set(i);dg=bpy.context.evaluated_depsgraph_get();B={}
        for k in C:
            if not vis(k,i):continue
            e=C[k].o.evaluated_get(dg);me=e.data;m=e.matrix_world;v=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',v);v=v.reshape(-1,3)@np.array(m.to_3x3()).T+np.array(m.translation);B[k]=(v,v.min(0),v.max(0),me)
        K=list(B);tr={}
        for x in range(len(K)):
            for y in range(x+1,len(K)):
                a,b=K[x],K[y];lo=np.maximum(B[a][1],B[b][1]);hi=np.minimum(B[a][2],B[b][2])
                if (lo>=hi).any():continue
                Q=[]
                for k in(a,b):
                    if k not in tr:
                        me=B[k][3];n=len(me.polygons);s=np.empty(n,np.int32);l=np.empty(n,np.int32);me.polygons.foreach_get('loop_start',s);me.polygons.foreach_get('loop_total',l);vi=np.empty(len(me.loops),np.int32);me.loops.foreach_get('vertex_index',vi);q=np.nonzero(l>=3)[0];t=np.c_[vi[s[q]],vi[s[q]+1],vi[s[q]+2]];q4=np.nonzero(l==4)[0];tr[k]=np.r_[t,np.c_[vi[s[q4]],vi[s[q4]+2],vi[s[q4]+3]]]
                    v=B[k][0];t=tr[k];c=v[t];m=((c.max(1)>=lo)&(c.min(1)<=hi)).all(1);t=t[m]
                    if len(t)==0:Q=None;break
                    u,inv=np.unique(t,return_inverse=True);Q.append((BVHTree.FromPolygons(v[u].tolist(),inv.reshape(-1,3).tolist()),t))
                if not Q or len(Q)<2:continue
                O=Q[0][0].overlap(Q[1][0])
                if O:
                    p=np.array(O);na=[D[a][1][j] for j in D[a][0][Q[0][1][p[:,0],0]]];nb=[D[b][1][j] for j in D[b][0][Q[1][1][p[:,1],0]]];from collections import Counter
                    w=Counter(zip(na,nb)).most_common(1)[0];bad.append((i,a,b,w[0][0],w[0][1],len(O)))
    if log:
        from collections import defaultdict;G=defaultdict(list)
        for i,a,b,p,q,n in bad:G[(a,p,b,q)].append((i,n))
        print('MESH CHECK :',len(frames),'frames,',len({b[0] for b in bad}),'with contact through')
        for k,v in sorted(G.items(),key=lambda x:-len(x[1])):print('  ',*k,'frames',v[0][0],'-',v[-1][0],'n',len(v),'max tris',max(x[1] for x in v))
    return bad
