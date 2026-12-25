# BVH (CMU) -> compact clip for the block characters. x right(+x = anatomical left), y back, z up ; unit = leg length (hip joint to ankle)
import sys,numpy as np,json,glob,os
M=np.array([[1,0,0],[0,0,-1],[0,1,0]],float)
def load(f):
    L=open(f).read().split('MOTION');J=[];st=[];cur=None
    for l in L[0].splitlines():
        w=l.split()
        if not w:continue
        if w[0] in('ROOT','JOINT'):J.append(dict(n=w[1],p=st[-1] if st else -1,c=[]));cur=len(J)-1
        elif w[0]=='End':J.append(dict(n=J[cur]['n']+'_e',p=cur,c=[]));cur=len(J)-1
        elif w[0]=='{':st.append(cur)
        elif w[0]=='}':st.pop();cur=st[-1] if st else None
        elif w[0]=='OFFSET':J[cur]['o']=np.array([float(x) for x in w[1:4]])
        elif w[0]=='CHANNELS':J[cur]['c']=w[2:]
    R=L[1].split('\n');i=[k for k,x in enumerate(R) if x.startswith('Frame Time')][0];D=np.array([[float(x) for x in r.split()] for r in R[i+1:] if r.strip()]);return J,D,float(R[i].split(':')[1])
def rot(ax,a):
    c,s=np.cos(a),np.sin(a);o=np.ones_like(a);z=np.zeros_like(a)
    m={'X':[[o,z,z],[z,c,-s],[z,s,c]],'Y':[[c,z,s],[z,o,z],[-s,z,c]],'Z':[[c,-s,z],[s,c,z],[z,z,o]]}[ax];return np.moveaxis(np.array(m),-1,0)
def fk(J,D):
    n=len(D);W=[];P=[];k=0
    for j in J:
        r=np.tile(np.eye(3),(n,1,1));t=np.tile(j['o'],(n,1))
        for c in j['c']:
            v=D[:,k];k+=1
            if c.endswith('position'):t[:,'XYZ'.index(c[0])]=v if c[0]!='q' else v
            else:r=r@rot(c[0],np.radians(v))
        if j['p']<0:W.append(r);P.append(t)
        else:W.append(W[j['p']]@r);P.append(P[j['p']]+np.einsum('nij,nj->ni',W[j['p']],t))
    return W,P
def quat(R):
    n=len(R);q=np.zeros((n,4))
    for i,m in enumerate(R):
        t=np.trace(m)
        if t>0:s=np.sqrt(t+1)*2;q[i]=[(m[2,1]-m[1,2])/s,(m[0,2]-m[2,0])/s,(m[1,0]-m[0,1])/s,s/4]
        else:
            a=int(np.argmax(np.diag(m)));b,c=(a+1)%3,(a+2)%3;s=np.sqrt(1+m[a,a]-m[b,b]-m[c,c])*2;v=np.zeros(4);v[a]=s/4;v[b]=(m[b,a]+m[a,b])/s;v[c]=(m[c,a]+m[a,c])/s;v[3]=(m[c,b]-m[b,c])/s;q[i]=v
        if i and q[i]@q[i-1]<0:q[i]*=-1
    return q
def smooth(a,k=3):
    if k<2:return a
    p=np.pad(a,[(k,k)]+[(0,0)]*(a.ndim-1),'edge');w=np.hanning(2*k+1);w/=w.sum();return sum(w[i]*p[i:i+len(a)] for i in range(2*k+1))
def conv(f,fps=40):
    J,D,dt=load(f);st=max(1,round(1/fps/dt));T0=D[0:1];D=D[1:]
    ix=np.arange(0,len(D),st);W,P=fk(J,D[ix]);N={j['n']:i for i,j in enumerate(J)}
    g=lambda n:P[N[n]]@M.T
    r=lambda n:M@W[N[n]]@M.T
    leg=np.linalg.norm(J[N['LeftLeg']]['o'])+np.linalg.norm(J[N['LeftFoot']]['o']);arm=np.linalg.norm(J[N['LeftForeArm']]['o'])+np.linalg.norm(J[N['LeftHand']]['o'])
    hip=.5*(g('LeftUpLeg')+g('RightUpLeg'))/leg
    an=np.stack([g('RightFoot'),g('LeftFoot')],1)/leg
    z0=np.percentile(an[:,:,2].min(1),4)  # standing ankle height
    hip[:,2]-=z0
    o=dict(p=hip,qh=quat(r('Hips')),qc=quat(r('Spine1')),qd=quat(r('Head')))
    for k,s in(('0','Right'),('1','Left')):
        a,e,h=g(s+'Arm'),g(s+'ForeArm'),g(s+'Hand');o['a'+k]=(h-a)/arm;o['e'+k]=(e-a)/arm
        a,e,h,t=g(s+'UpLeg'),g(s+'Leg'),g(s+'Foot'),g(s+'ToeBase');o['l'+k]=(h-a)/leg;o['k'+k]=(e-a)/leg;v=(t-h);o['t'+k]=v/np.linalg.norm(v,axis=1,keepdims=True)
    KS=['p','qh','qc','qd','a0','a1','e0','e1','l0','l1','k0','k1','t0','t1'];A=np.concatenate([smooth(o[k],2) for k in KS],1).astype(np.float32);return A,1/(st*dt)
if __name__=='__main__':
    O='/home/claude/mocap/clips';os.makedirs(O,exist_ok=True);idx={}
    for f in sorted(glob.glob('/home/claude/mocap/r/data/*/*.bvh')):
        n=os.path.basename(f)[:-4]
        try:A,h=conv(f)
        except Exception as e:print(n,'KO',e);continue
        idx[n]=[len(A),round(h,3),A.shape[1]];A.tofile(f'{O}/{n}.f32')
    json.dump(idx,open(O+'/idx.json','w'));print(len(idx),{k:round(v[0]/v[1],1) for k,v in idx.items()})
