# "The Chick" : a whole medieval city on its hill. square, cathedral, castle, 560 houses, walls, river, fields, mountains
import sys
_z=open("/home/claude/bl/city6.py").read();_i=_z.index("ORG={");_j=_z.index("EMW=");_h=_z[:_i];exec(_h[:_h.index("import numpy as np\ndef chunk")].replace("dict(b=9,t=9,l=9,p=22).get(c[0],3.6)","dict(n=3.4,m=6.5,f=11,w=16,z=70,k=5).get(c[0],3.6)").replace("o.name=='chpit'","o.name=='chzz'"));import numpy as np
exec(_z[_z.index("class Acc:"):_j])
S1=lambda x:(lambda k:k*k*(3-2*k))(max(0,min(1,x)))
def H(x,y):
    r=math.hypot(x,y);d=math.hypot(x,y-165);h=58*S1(1-(d-42)/95)*S1((r-37)/14)-15*S1((-y-62)/170)
    if r>215:
        k=S1((r-215)/60);h+=k*(9*noise.noise(V((x*.008,y*.008,1)))+4*noise.noise(V((x*.021,y*.021,4))));k2=S1((r-620)/520);h+=k2*(150+235*abs(noise.noise(V((x*.0022,y*.0022,7))))+95*noise.noise(V((x*.006,y*.006,3)))+30*noise.noise(V((x*.02,y*.02,3))))
        yr=RIV(x);w=abs(y-yr);h=lerp_(h,-21,1-S1((w-20)/34)) if r<760 else h
    return h
lerp_=lambda a,b,k:a+(b-a)*k
RIV=lambda x:-322+34*sin(x*.011)+18*sin(x*.027+1)
def chunk(P):
    x,y=P[:,0].mean(),P[:,1].mean();r=math.hypot(x,y);a=int((math.atan2(y,x)+pi)/(2*pi)*8)%8
    if P[:,0].max()-P[:,0].min()>900:return 'z0'
    if math.hypot(x,y-165)<50:return 'k0'
    return ('n%d'%(a//2) if r<66 else 'm%d'%a if r<150 else 'f%d'%a if r<262 else 'w%d'%a)
A={}
def acc(x,y):
    r=math.hypot(x,y);a=int((math.atan2(y,x)+pi)/(2*pi)*8)%8;k=('k',) if math.hypot(x,y-165)<50 else (0 if r<66 else 1 if r<150 else 2 if r<262 else 3,a)
    if k not in A:A[k]=Acc((0,0))
    return A[k]
def Q(A,m,out,*P): # quad that looks toward out (local)
    a,b,c=V(P[0]),V(P[1]),V(P[2]);n=(b-a).cross(c-a)
    A.q(m,*(P if n.dot(V(out))>=0 else P[::-1]))
PT=lambda c:mat(c,'plaster',var=0);WD=lambda c='#5a3a24':mat(c,'wood',var=0);SN=lambda c='#a89a86':mat(c,'stone',var=0);RF=lambda c:mat(c,'roof',var=0);PN=lambda c:mat(c,'paint',var=0);FB=lambda c:mat(c,'fabric',var=0)
WALL=['#f0e2c4','#e8c890','#e6b08a','#d98f6a','#c9d2c0','#a9c0c4','#f4ead8','#dfa0a0','#e8d070','#b8c890','#c8a8c0'];ROOF=['#b8482a','#c85a30','#a03c28','#8a4a34','#d06a3a','#5a6a7a','#6a5a6a','#4a7a72'];BEAM_=['#4a2e1e','#5c3a22','#3a2620','#6a4a2c'];SHUT=['#2f7f74','#c8402a','#2f5490','#d8a030','#6a8a3a','#8a3a5a'];LIT=['#ffbe6a','#ffaa50','#ffd08a']
def window(A,x,y,z,w,h,r,lod,wd,box_=True):
    lit=r.random()<.55;g=mat(r.choice(LIT),'emit',s=r.choice([.9,1.4,2.0])) if lit else mat('#2a4a5c','paint',r=.08,var=0);Q(A,g,(0,-1,0),(x-w/2,y-.05,z-h/2),(x+w/2,y-.05,z-h/2),(x+w/2,y-.05,z+h/2),(x-w/2,y-.05,z+h/2))
    if lod>1:return
    for e in(-1,1):A.box(wd,(x+e*w/2,y-.12,z),(.26,.30,h+.3),'xXy');A.box(wd,(x,y-.12,z+e*h/2),(w+.3,.34,.26),'yZz')
    if lod:return
    A.box(wd,(x,y-.10,z),(.12,.14,h),'xXy');A.box(wd,(x,y-.10,z+.1*h),(w,.14,.12),'yZz')
    if r.random()<.6:
        c=PN(r.choice(SHUT))
        for e in(-1,1):A.box(c,(x+e*(w*.78+.1),y-.18,z),(w*.5,.18,h+.1));[A.box(wd,(x+e*(w*.78+.1),y-.30,z+q*h*.3),(w*.5,.08,.16),'yZz') for q in(-1,1)]
    if box_ and r.random()<.7:
        A.box(WD('#7a4e2c'),(x,y-.55,z-h/2-.35),(w+.5,.8,.5))
        for q in range(5):px=x-w/2+q*w/4;A.cyl(FB(r.choice(['#3f8a3a','#5aa042'])),(px,y-.55,z-h/2-.1),.34,.55,6,.12);A.cyl(FB(r.choice(['#e8483a','#f2b020','#f08ab0','#f4f0e6','#8a5ad0'])),(px+.1,y-.7,z-h/2+.32),.22,.24,5,.05)
def house(x,y,z,rz,w,d,fl,r,lod,shop=None,wl=None,rf=None):
    A=acc(x,y);A.at((x,y,z),rz);wall=PT(wl or r.choice(WALL));wd=WD(r.choice(BEAM_));rc=rf or r.choice(ROOF);roof=RF(rc);st=SN(r.choice(['#a89a86','#9a9088','#b8a88c']));h0=7.6;y0=-d/2
    A.box(st,(0,0,h0/2-3),(w,d,h0+6),'xXyY')
    if not lod:
        for i in range(int(w/1.9)):
            for k in range(4):
                if r.random()<.55:A.box(SN(r.choice(['#b8aa94','#8c8274','#a08c78'])),(-w/2+1+i*1.9+(k%2)*.7,y0-.06,.9+k*1.75),(1.5,.22,.9),'xXyZz')
    A.box(WD('#3a2418'),(-w*.22,y0-.1,3.1),(3.5,.3,6.4),'xXyZ')
    if lod<2:
        dc=PN(r.choice(SHUT)) if r.random()<.5 else WD('#7a4e2c');A.box(dc,(-w*.22,y0-.28,3.0),(2.9,.22,5.9),'xXyZ')
        if not lod:[A.box(mat('#4a4038','metal',var=0),(-w*.22,y0-.42,q),(2.6,.08,.28),'yZz') for q in(1.4,4.6)];A.box(st,(-w*.22,y0-1.,.15),(4.2,2.,.5),'xXyZ');A.box(mat('#ffb04a','emit',s=7),(-w*.22+2.6,y0-.8,5.6),(.42,.42,.62));A.box(wd,(-w*.22+2.6,y0-.8,6.1),(.7,.7,.16));A.box(wd,(-w*.22+2.6,y0-.45,6.4),(.12,.9,.12))
    if shop and lod<2:
        X=w*.24;A.box(WD('#6a4228'),(X,y0-1.,2.6),(w*.42,2.0,.3));Q(A,mat('#ffb860','emit',s=1.2),(0,-1,0),(X-w*.19,y0-.05,3.0),(X+w*.19,y0-.05,3.0),(X+w*.19,y0-.05,6.2),(X-w*.19,y0-.05,6.2));c=r.choice(['#c8402a','#2f7f74','#d8a030','#2f5490'])
        n=8
        for j in range(n):
            a=X-w*.23+j*w*.46/n;b=a+w*.46/n;m=FB(c if j%2 else '#f4ead4');Q(A,m,(0,-.5,1),(a,y0-3.2,6.0),(b,y0-3.2,6.0),(b,y0,7.4),(a,y0,7.4));Q(A,m,(0,-1,0),(a,y0-3.2,5.4),(b,y0-3.2,5.4),(b,y0-3.2,6.0),(a,y0-3.2,6.0))
        for q in range(7):A.cyl(PN(r.choice(['#d8482a','#f2b020','#6aa042','#c88a4a'])),(X-w*.17+q*w*.057,y0-1.2+.3*(q%2),2.75),.34,.5,6,.2)
        A.box(wd,(X+w*.26,y0-1.3,8.2),(.16,2.6,.16));A.cyl(PN(r.choice(['#d8a030','#c8402a','#2f7f74'])),(X+w*.26,y0-1.9,6.6),.95,.16,12) if 0 else A.box(PN(r.choice(['#d8a030','#c8402a','#2f7f74'])),(X+w*.26,y0-1.7,7.2),(.2,1.7,1.5))
    elif lod<2 and w>10:window(A,w*.24,y0,4.2,2.6,2.8,r,lod,wd)
    zz=h0;W=w;D=d;j=.75
    for f in range(fl):
        W+=j*.8;D+=j*2;h=6.4;Y=-D/2;A.box(wall,(0,0,zz+h/2),(W,D,h),'Yz')
        nf=max(3,int(W/3.4)) if lod<2 else 2;g_=.30 if lod<2 else .02
        for i in range(nf):xa=-W/2+.2+i*(W-.4)/nf+g_;xb=xa+(W-.4)/nf-2*g_;Q(A,wall,(0,-1,0),(xa,Y,zz+.5),(xb,Y,zz+.5),(xb,Y,zz+h-.48),(xa,Y,zz+h-.48))
        for e in(-1,1):
            for i in range(3 if lod<2 else 1):ns=3 if lod<2 else 1;ya=-D/2+.2+i*(D-.4)/ns+g_;yb=ya+(D-.4)/ns-2*g_;Q(A,wall,(e,0,0),(e*W/2,ya,zz+.5),(e*W/2,yb,zz+.5),(e*W/2,yb,zz+h-.48),(e*W/2,ya,zz+h-.48))
        if lod<2:
            t=.46
            for q in(zz+.2,zz+h-.2):A.box(wd,(0,Y-.05,q),(W+.2,.4,t),'yZz');[A.box(wd,(e*(W/2+.02),0,q),(.36,D,t),'xXZz') for e in(-1,1)]
            n=max(3,int(W/3.4));[A.box(wd,(-W/2+.2+i*(W-.4)/n,Y-.05,zz+h/2),(t,.36,h),'xXy') for i in range(n+1)]
            if not lod or r.random()<.5:
                for e in(-1,1):[A.box(wd,(e*(W/2+.02),-D/2+.2+i*(D-.4)/3,zz+h/2),(.34,t,h),'xyYX') for i in range(4)]
            for i in range(n):
                X=-W/2+.2+(i+.5)*(W-.4)/n;s=(W-.4)/n
                if (i%2==(f%2)) or n==3 and i==1:window(A,X,Y-.02,zz+h*.53,min(2.2,s*.62),2.9,r,lod,wd)
                else:
                    s2=1 if r.random()<.5 else -1
                    for a,b in ([(-1,1)] if r.random()<.5 else [(-1,1),(1,1)]):
                        p0=(X+a*s2*s*.33,Y-.16,zz+.5);p1=(X-a*s2*s*.33,Y-.16,zz+h-.5);dx=.24;Q(A,wd,(0,-1,0),(p0[0]-dx,p0[1],p0[2]),(p0[0]+dx,p0[1],p0[2]),(p1[0]+dx,p1[1],p1[2]),(p1[0]-dx,p1[1],p1[2]))
            if not lod:[A.box(wd,(-W/2+.4+i*(W-.8)/7,Y+.35,zz-.25),(.34,1.0,.5),'xXyz') for i in range(8)]
        else:
            for i in range(2):window(A,(i-.5)*W*.5,Y,zz+h*.5,2.0,2.6,r,2,wd)
            [A.box(wd,(0,Y-.05,q),(W,.3,.5),'yZz') for q in(zz+.2,zz+h-.2)]
        zz+=h
    gable=r.random()<.62;L,B=(D,W) if gable else (W,D);rh=B*r.uniform(.62,.88);ov=.9
    P=(lambda u,v,z:(v,u,z)) if gable else (lambda u,v,z:(u,v,z)) # u along ridge, v across
    for e in(-1,1):Q(A,wall,P(e,0,0),P(e*L/2,-B/2,zz),P(e*L/2,B/2,zz),P(e*L/2,0,zz+rh),P(e*L/2,0,zz+rh))if 0 else A.q(wall,*((lambda t:t if (V(t[1])-V(t[0])).cross(V(t[2])-V(t[0])).dot(V(P(e,0,0)))>0 else t[::-1])([P(e*L/2,-B/2,zz),P(e*L/2,B/2,zz),P(e*L/2,0,zz+rh)])))
    if gable and lod<2:
        Y=-L/2;window(A,0,Y,zz+rh*.30,1.9,2.4,r,lod,wd,False);A.box(wd,(0,Y-.05,zz+.2),(W,.4,.46),'yZz')
        for e in(-1,1):p0=(e*(B/2-.1),Y-.12,zz+.1);p1=(0,Y-.12,zz+rh-.2);Q(A,wd,(0,-1,0),(p0[0]-.3,p0[1],p0[2]),(p0[0]+.3,p0[1],p0[2]),(p1[0]+.3,p1[1],p1[2]),(p1[0]-.3,p1[1],p1[2]))
    nr=(9 if not lod else 5 if lod==1 else 1);sl=math.hypot(B/2,rh)
    dk='#%02x%02x%02x'%tuple(int(int(rc[i:i+2],16)*.82) for i in(1,3,5));lt='#%02x%02x%02x'%tuple(min(255,int(int(rc[i:i+2],16)*1.14+6)) for i in(1,3,5))
    for e in(-1,1):
        for k in range(nr):
            a=k/nr;b=(k+1)/nr+ (.02 if nr>1 else 0);f=lambda t,l:(e*(B/2+ov)*(1-t),zz-ov*rh/(B/2)*(1-t)+rh*t+l);v0,z0=f(a,.42 if nr>1 else .2);v1,z1=f(min(1,b),.14 if nr>1 else .2);nn=(6 if not lod else 3 if lod==1 else 1)
            for i in range(nn):
                u0=-L/2-ov+i*(L+2*ov)/nn;u1=u0+(L+2*ov)/nn;m=RF([rc,dk,lt,rc][r.randrange(4)]) if lod<2 else roof;Q(A,m,P(0,e,.6),P(u0,v0,z0),P(u1,v0,z0),P(u1,v1,z1),P(u0,v1,z1))
                if nr>1:Q(A,m,P(0,e,-.2),P(u0,v0,z0),P(u1,v0,z0),P(u1,v0,z0-.34),P(u0,v0,z0-.34))
        v0,z0=e*(B/2+ov),zz-ov*rh/(B/2)-.1
        if lod<2:
            for q in(-1,1):Q(A,wd,P(q,0,0),P(q*(L/2+ov),v0,z0),P(q*(L/2+ov),v0,z0+.6),P(q*(L/2+ov),0,zz+rh+.45),P(q*(L/2+ov),0,zz+rh-.2))
        Q(A,wd,(0,0,-1),P(-L/2-ov,v0,z0),P(L/2+ov,v0,z0),P(L/2+ov,e*B/2,zz-.1),P(-L/2-ov,e*B/2,zz-.1))
    if lod<2:p=P(0,0,zz+rh+.4);A.box(RF(dk),p,(.7,L+2*ov,.4) if gable else (L+2*ov,.7,.4),'xXyYZ')
    u=L*r.uniform(-.3,.3);v=B*.22*r.choice([-1,1]);A.box(SN('#a8563c' if r.random()<.6 else '#9a9088'),P(u,v,zz+rh*.8),(1.7,1.7,rh*.9+2.6),'xXyYZ')
    if lod<2:A.box(SN('#7a6a60'),P(u,v,zz+rh*1.25+1.3),(2.1,2.1,.4));A.cyl(PN('#c8643a'),P(u,v,zz+rh*1.25+1.5),.5,1.0,8,.36)
    if not gable and lod<2 and r.random()<.7: # dormer
        for X in((0,) if W<13 else (-W*.24,W*.24)):
            z1=zz+rh*.22;yb=-D/2+.6;A.box(wall,(X,yb+1.6,z1+1.7),(3.0,3.6,3.6),'xXy');window(A,X,yb-.2,z1+1.9,1.7,2.0,r,lod,wd,False)
            for e in(-1,1):Q(A,RF(dk),(e,0,1),(X+e*2.1,yb-.7,z1+3.0),(X+e*2.1,yb+4.4,z1+3.0),(X,yb+4.4,z1+5.4),(X,yb-.7,z1+5.4))
            A.q(wall,(X-1.5,yb-.2,z1+3.4),(X+1.5,yb-.2,z1+3.4),(X,yb-.2,z1+5.1))
    A.at((0,0,0))
def tower(A,x,y,z,r0,h,rc,n=22,cren=True,cone=True,st='#b0a48e',win=3,flag=None,rnd=random.Random(3)):
    A.at((x,y,z));S=SN(st);A.cyl(S,(0,0,-6),r0*1.08,8,n,r0*1.03,0);k=max(2,int(h/7))
    for i in range(k):A.cyl(SN(st if i%2 else '#a4977f'),(0,0,2+i*(h-2)/k),r0*(1.03-.03*i/k),(h-2)/k,n,r0*(1.03-.03*(i+1)/k),0)
    for i in range(k):A.cyl(SN('#c4b89e'),(0,0,2+(i+1)*(h-2)/k-.3),r0*1.06,.6,n,r0*1.06,1) if i%2 else None
    for i in range(win*2):
        a=i*2.4+.7;zz=h*(.2+.65*(i/(win*2)));A.at((x+cos(a)*(r0+.02),y+sin(a)*(r0+.02),z+zz),a);A.box(SN('#8a7f6c'),(0,0,0),(.4,1.7,3.6),'xXyYZz');A.box(mat('#ffb45a','emit',s=2.2) if i%3 else PN('#22303c'),(.16,0,0),(.2,1.0,2.8),'X')
    A.at((x,y,z));A.cyl(S,(0,0,h-1.2),r0*1.0,1.6,n,r0*1.22,0);A.cyl(S,(0,0,h+.4),r0*1.22,1.2,n,r0*1.22,1)
    if cren:
        m=int(r0*3)
        for i in range(m):a=i*2*pi/m;A.at((x+cos(a)*r0*1.12,y+sin(a)*r0*1.12,z+h+2.3),a);A.box(S,(0,0,0),(.9,2*pi*r0*1.12/m*.58,1.6))
        A.at((x,y,z))
    if cone:
        hc=r0*2.7;b=r0*(1.0 if cren else 1.4);zz=h+1.6
        for i in range(6):A.cyl(RF([rc,'#%02x%02x%02x'%tuple(int(int(rc[q:q+2],16)*.86) for q in(1,3,5))][i%2]),(0,0,zz+i*hc/6),b*(1-i/6)*1.05,hc/6+.2,n,b*(1-(i+1)/6)+.02,0)
        A.cyl(mat('#d8a03c','gold',var=0),(0,0,zz+hc-.3),.35,1.2,8,.1);A.box(mat('#4a4038','metal',var=0),(0,0,zz+hc+3),(.18,.18,6),'xXyY')
        if flag:A.q(FB(flag),(0,0,zz+hc+5.8),(5,.6,zz+hc+5.2),(4.2,.2,zz+hc+4.2),(0,0,zz+hc+3.2));A.q(FB(flag),(0,0,zz+hc+3.2),(4.2,.2,zz+hc+4.2),(5,.6,zz+hc+5.2),(0,0,zz+hc+5.8))
    A.at((0,0,0))
def wallseg(A,x0,y0,x1,y1,zb,h,t=3.4,z1=None):
    L=math.hypot(x1-x0,y1-y0);a=math.atan2(y1-y0,x1-x0);A.at(((x0+x1)/2,(y0+y1)/2,zb),a);S=SN('#b0a48e')
    A.box(S,(0,0,h/2-4),(L,t,h+8),'yYZ');[A.box(SN(random.choice(['#a4977f','#bcb098','#9c907c'])),(random.uniform(-L/2+1,L/2-1),e*(t/2+.05),random.uniform(1,h-1)),(random.uniform(1.6,3),.2,1.1),'xXyYZz') for e in(-1,1) for _ in range(int(L*.8))]
    n=int(L/2.2);[A.box(S,(-L/2+(i+.5)*L/n,e*(t/2-.35),h+.8),(L/n*.55,.7,1.6)) for i in range(n) for e in(-1,1)];A.box(S,(0,0,h-.4),(L,t+1.,.8),'yYZz');A.at((0,0,0))
def tree(x,y,z,s,r,kind=0):
    A=acc(x,y);A.at((x,y,z),r.uniform(0,6));A.cyl(WD('#6a4a30'),(0,0,-1),.55*s,4.6*s,7,.32*s,0)
    if kind:[A.cyl(FB(['#2f6a44','#3a7a4a','#28583c'][i%3]),(0,0,2.2*s+i*2.2*s),(2.9-.75*i)*s,3.2*s,9,.12*s) for i in range(4)]
    else:
        G=r.choice([['#6a9a3a','#7cae44','#578a34'],['#d89a30','#e8b03c','#c8802a'],['#5a8f3c','#6ea848','#4a7a34'],['#c8602a','#d8743a','#b85424']])
        for i,(a,b,c,q) in enumerate(((0,0,5.6,2.5),(1.5,.5,4.8,1.8),(-1.4,.6,5.0,1.8),(.2,-1.4,4.7,1.9),(.1,.6,7.3,1.7))):
            m=FB(G[i%3]);R0=q*s
            for lat in range(4):
                for lo in range(8):
                    t0,t1=-pi/2+lat*pi/4,-pi/2+(lat+1)*pi/4;p0,p1=lo*pi/4,(lo+1)*pi/4;f=lambda t,p:(a*s+R0*cos(t)*cos(p),b*s+R0*cos(t)*sin(p),c*s+R0*sin(t)*.9);ps=[f(t0,p0),f(t0,p1),f(t1,p1),f(t1,p0)]
                    if lat==0:ps=ps[1:]
                    if lat==3:ps=ps[:3]
                    A.q(m,*ps)
    A.at((0,0,0))
def free(x,y,w=0): # avenues
    if math.hypot(x,y-165)<60+w:return False
    r=math.hypot(x,y);a=math.atan2(y,x)
    for k,wd in((-pi/2,11.5),(pi/2,11.5),(0,9),(pi,9),(pi/4,8),(3*pi/4,8),(-pi/4,8),(-3*pi/4,8)):
        d=a-k;s,c=sin(d)*r,cos(d)*r
        if c>0 and abs(s)<wd+w:return False
    return True
def build():
    reset();R.seed(4);random.seed(9);r=random.Random(21)
    # ground
    def ground(r0,r1,nr,na,m,dz=0,name='g',pw=1.):
        v=[];f=[]
        for i in range(nr+1):
            q=r0+(r1-r0)*(i/nr)**pw
            for j in range(na):a=2*pi*j/na;x,y=q*cos(a),q*sin(a);v.append((x,y,H(x,y)+dz))
        f=[(i*na+j,(i+1)*na+j,(i+1)*na+(j+1)%na,i*na+(j+1)%na) for i in range(nr) for j in range(na)];return v,f
    v,f=ground(36,250,60,240,0,-.12)
    for a in range(8):
        g=[q for k,q in enumerate(f) if int((math.atan2(v[q[0]][1]+v[q[2]][1],v[q[0]][0]+v[q[2]][0])+pi)/(2*pi)*8)%8==a]
        for lo,hi in((0,12),(12,34),(34,60)):
            q=[p for p in g if lo<=p[0]//240<hi];ix=sorted({i for p in q for i in p});mp={i:k for k,i in enumerate(ix)};ob(mesh('gr',[v[i] for i in ix],[tuple(mp[i] for i in p) for p in q]),SN('#a08c78'))
    v,f=ground(248,1650,64,220,0,-.12,pw=1.7);F_={}
    for q in f:
        c=[sum(v[i][k] for i in q)/4 for k in range(3)];d=math.hypot(c[0],c[1]);n=noise.noise(V((c[0]*.012,c[1]*.012,2)));w=abs(c[1]-RIV(c[0]))
        k='#f2f4fa' if c[2]>205+40*n else '#8a8a98' if c[2]>120+30*n else '#6f8a5a' if c[2]>50 else ['#7fa04a','#a8b850','#d8b850','#6a9440','#b8a048'][int((n*.5+.5+.13*sin(math.atan2(c[1],c[0])*23)+.1*sin(d*.05))*5)%5]
        if w<26 and d<760:k='#c8b088'
        F_.setdefault(k,[]).append(q)
    for k,g in F_.items():ix=sorted({i for p in g for i in p});mp={i:j for j,i in enumerate(ix)};vv=[v[i] for i in ix]+[(-900,0,-60),(900,0,-60)];ob(mesh('ld',vv,[tuple(mp[i] for i in p) for p in g]),mat(k,'fabric' if k not in('#8a8a98','#f2f4fa') else 'stone',var=0))
    v=[];n=90
    for i in range(n+1):x=-760+1520*i/n;y=RIV(x);v+=[(x,y-27,-18.2),(x,y+27,-18.2)]
    ob(mesh('rv',v,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)]),mat('#3a86a0','paint',r=.05,var=0))
    # the square : fans of cobbles
    C=['#b8a48c','#a89480','#c4b096','#9a8878','#b09c8c'];q=0;k=0;Az={}
    while q<37:
        w=1.25;n=max(6,int(2*pi*(q+w/2)/1.45))
        for i in range(n):
            a0=2*pi*(i+.04)/n+k*.4;a1=2*pi*(i+.96)/n+k*.4;dz=r.uniform(-.05,.05);am=(a0+a1)/2;s=int((am%(2*pi))/(pi/2));Ac=Az.setdefault(s,Acc((0,0)));m=SN(C[(i*7+k*3+r.randrange(3))%5] if not(16<q<17.5 or 29<q<30.4) else '#d8c49c');p=[(rr*cos(a),rr*sin(a),dz) for rr,a in((q+.06,a0),(q+w-.06,a0),(q+w-.06,a1),(q+.06,a1))];Ac.q(m,*p)
        q+=w;k+=1
    [a.flush() for a in Az.values()];v=[(37.4*cos(i*2*pi/80),37.4*sin(i*2*pi/80),-.14) for i in range(80)]+[(0,0,-.14)];ob(mesh('sb',v,[(80,i,(i+1)%80) for i in range(80)]),SN('#6a5a50'))
    # paving on the avenues
    for a,wd in((-pi/2,9),(pi/2,9),(0,6.5),(pi,6.5),(pi/4,5.5),(3*pi/4,5.5),(-pi/4,5.5),(-3*pi/4,5.5)):
        L=37.5
        while L<232:
            if math.hypot(L*cos(a),L*sin(a)-165)<50:break
            st=2.2 if L<120 else 3.6;n=int(wd*2/st)
            for i in range(n):
                s0=-wd+i*2*wd/n+.06;s1=s0+2*wd/n-.12;dz=r.uniform(.0,.07);f=lambda l,s:(l*cos(a)-s*sin(a),l*sin(a)+s*cos(a),H(l*cos(a)-s*sin(a),l*sin(a)+s*cos(a))+dz);acc(L*cos(a),L*sin(a)).at((0,0,0)).q(SN(C[(i*3+int(L))%5]),f(L,s0),f(L+st-.12,s0),f(L+st-.12,s1),f(L,s1))
            L+=st
    # houses in rings
    row=0;cnt=0
    for band in range(5):
        for out in(0,1):
            Rr=47+band*39+out*13;w0=14.2 if band else 15.5;n=int(2*pi*Rr/w0)
            for i in range(n):
                a=2*pi*(i+.5*(row%2))/n;x,y=Rr*cos(a),Rr*sin(a);w=w0-r.uniform(.3,2.4)
                if not free(x,y,w*.44):continue
                if band==0 and (abs(math.atan2(sin(a-pi+.42),cos(a-pi+.42)))<.42):continue # cathedral
                lod=0 if band==0 and not out else 1 if Rr<100 else 2
                house(x,y,H(x,y),a-pi/2 if not out else a+pi/2,w,12.2,r.choice([1,2,2,3] if band<2 else [1,1,2,2]),r,lod,shop=(not out and band==0) or r.random()<.25);cnt+=1
            row+=1
    print('maisons',cnt)
    # along the four avenues, second front : houses that look at the street
    # cathedral on the west side of the square
    A0=acc(-58,18);cx,cy,rz=-60*cos(.42)+4,60*sin(.42)-2,pi/2+pi-.42+pi;rz=math.atan2(-cy,-cx)+pi/2;S=SN('#d8ccb4');S2=SN('#c4b69c');A0.at((cx,cy,0),rz)
    A0.box(S,(0,14,12),(20,40,28),'xXyYZ')
    for e in(-1,1):
        Q(A0,RF('#5a7a86'),(e,0,.8),(e*11.4,-7,25.4),(e*11.4,35,25.4),(0,35,40),(0,-7,40))
        for j in range(5):A0.box(S2,(e*11.4,-2+j*8,9),(3,1.7,22));A0.box(S2,(e*11.0,-2+j*8,21),(1.8,1.4,4));A0.box(mat(['#ff5a6a','#5ac8ff','#ffc84a'][j%3],'emit',s=1.8),(e*10.1,2+j*8,15),(.3,2.6,9),'xX')
    A0.q(S,(-10,-6.2,26),(10,-6.2,26),(0,-6.2,40))
    for e in(-1,1):
        A0.at((cx,cy,0),rz);p=A0.M@V((e*11,-5,0));tower(A0,p.x,p.y,0,5.2,46,'#5a7a86',18,False,True,'#d8ccb4',5);A0.at((cx,cy,0),rz)
    for q in range(4):A0.box(S2,(0,-6.4-.35*q,5.2-.0*q),(8.6-1.5*q,.7,12.5-1.5*q)) if q==0 else None
    A0.box(WD('#5a3420'),(0,-6.95,4.6),(6,.4,9.4),'xXyZ');A0.box(mat('#d8a03c','gold',var=0),(0,-7.2,4.6),(.3,.2,9),'xXy')
    for j in range(12):
        a=j*pi/6;A0.q(mat(['#ff6a5a','#ffc84a','#5ac8ff','#a87aff'][j%4],'emit',s=3),(0,-6.5,19),(4.2*cos(a),-6.5,19+4.2*sin(a)),(4.2*cos(a+pi/6),-6.5,19+4.2*sin(a+pi/6)))
        A0.box(S2,(4.5*cos(a),-6.7,19+4.5*sin(a)),(1.3,.8,1.3))
    for q in range(5):A0.box(S2,(0,-8.2-q*1.0,1.0-.22*q-.4),(15+q,1.05,.9),'xXyZ')
    # castle on the hill
    K=acc(0,165);cz=58
    for i in range(8):a=i*pi/4+pi/8;x,y=33*cos(a),165+33*sin(a);b=a+pi/4;x1,y1=33*cos(b),165+33*sin(b);tower(K,x,y,cz,4.6,20,['#b8482a','#5a6a7a'][i%2],18,True,i%2==0,flag='#d8302a' if i%2==0 else None);(wallseg(K,x,y,x1,y1,cz,13) if i!=5 else None)
    a=5*pi/4+pi/8 # gate toward the city
    K.at((0,165-31,cz));K.box(SN('#b0a48e'),(0,0,9),(17,7,24));K.box(WD('#4a2c1a'),(0,-3.7,5),(7,.5,10),'xXyZ');[K.box(mat('#4a4038','metal',var=0),(q*1.6,-4.05,5),(.25,.2,10),'xXy') for q in(-2,-1,0,1,2)];[K.box(SN('#b0a48e'),(-7.6+i*2.5,-3.,21.8),(1.5,1,1.8)) for i in range(7)]
    for e in(-1,1):K.q(FB('#c8302a'),(e*5.6-1.4,-3.8,19),(e*5.6-1.4,-3.8,9),(e*5.6,-3.8,7.6),(e*5.6+1.4,-3.8,9),(e*5.6+1.4,-3.8,19));K.q(FB('#f2b83a'),(e*5.6-.7,-3.9,16),(e*5.6,-3.9,14.6),(e*5.6+.7,-3.9,16),(e*5.6,-3.9,17.4))
    K.at((0,0,0));K.box(SN('#b8ac94'),(0,172,cz+15),(34,26,32),'xXyYZ');K.box(SN('#c4b89e'),(0,172,cz+31),(36,28,1.6))
    for e in(-1,1):Q(K,RF('#5a6a7a'),(0,e,.8),(-18,172+e*14.5,cz+31),(18,172+e*14.5,cz+31),(18,172,cz+46),(-18,172,cz+46))
    for e in(-1,1):K.q(SN('#b8ac94'),*[(e*17,172+q*13,cz+31) for q in((-1,1) if e>0 else (1,-1))],(e*17,172,cz+45))
    for i in range(6):
        X=-13+i*5.2;K.box(SN('#8a7f6c'),(X,158.8,cz+17),(2.6,.5,9.4),'xXyZz');K.box(mat('#ffb45a','emit',s=2.4),(X,158.5,cz+17),(1.7,.3,8.2),'y')
    for x,y,rr,h,c in((-17,160,6,44,'#b8482a'),(17,160,6,44,'#b8482a'),(0,180,8.5,64,'#5a6a7a'),(-15,184,5,38,'#5a6a7a'),(16,184,5,52,'#b8482a')):tower(K,x,y,cz,rr,h,c,22,True,True,win=6,flag='#f2b83a')
    # grand stairs up the hill
    for i in range(58):
        y=48+i*1.42;Sx=acc(0,y).at((0,0,0));Sx.box(SN('#c4b49a' if i%2 else '#b4a48a'),(0,y,H(0,y)-.8),(17,1.5,2.4),'xXyZ')
        if i%7==0:
            for e in(-1,1):Sx.box(SN('#a4977f'),(e*9.2,y,H(0,y)+1.4),(1.4,1.4,3.6));Sx.cyl(mat('#ff9a3a','emit',s=12),(e*9.2,y,H(0,y)+3.3),.55,1.3,8,.05)
    # city walls
    n=20
    for i in range(n):
        a=-pi/2+(i+.5)*2*pi/n;b=a+2*pi/n;x,y=236*cos(a),236*sin(a);x1,y1=236*cos(b),236*sin(b);z=H(x,y);Aw=acc(x,y);tower(Aw,x,y,z,6.2,27,ROOF[i%5],16,True,i%2==0,flag=['#d8302a','#f2b83a','#2f5490'][i%3] if i%2==0 else None)
        for q in range(6):
            u0,u1=q/6,(q+1)/6;X0,Y0,X1,Y1=x+(x1-x)*u0,y+(y1-y)*u0,x+(x1-x)*u1,y+(y1-y)*u1
            if i==n-1 and q in(2,3):continue
            wallseg(acc((X0+X1)/2,(Y0+Y1)/2),X0,Y0,X1,Y1,min(H(X0,Y0),H(X1,Y1)),16+abs(H(X0,Y0)-H(X1,Y1)))
    zg=H(0,-233);Ag=acc(0,-233);[tower(Ag,e*14,-233,zg,7,34,'#b8482a',20,True,True,flag='#d8302a') for e in(-1,1)];Ag.box(SN('#b0a48e'),(0,-233,zg+21),(18,7,12))
    # bridge over the river
    for i in range(24):y=-262-i*5;Aw=acc(0,y);zb=-9+4*sin(pi*(i+.5)/24) if i else -14;Aw.at((0,0,0)).box(SN('#b0a48e'),(0,y,zb),(16,5.1,2.2));[Aw.box(SN('#a4977f'),(e*8,y,zb+2),(1.2,5.1,2.6)) for e in(-1,1)];(Aw.box(SN('#9c907c'),(0,y,zb-9),(13,3.4,18)) if i%5==2 else None)
    # furniture of the square
    N0=acc(20,17).at((20,17,0));N0.cyl(SN('#c4b69c'),(0,0,0),6.2,1.7,28,6.2);N0.cyl(mat('#3a9ab8','paint',r=.05,var=0),(0,0,1.75),5.4,.05,28);N0.cyl(SN('#d8ccb4'),(0,0,1.7),1.3,5,14,.9);N0.cyl(SN('#d8ccb4'),(0,0,6.4),1.2,.9,20,3.2);N0.cyl(mat('#3a9ab8','paint',r=.05,var=0),(0,0,7.3),2.9,.05,20);N0.cyl(SN('#d8ccb4'),(0,0,7.3),.6,2.6,10,.5);N0.cyl(mat('#d8a03c','gold',var=0),(0,0,9.9),.9,1.8,10,.1)
    for i,(a,c) in enumerate(((-.35,'#c8402a'),(.12,'#2f7f74'),(-2.6,'#d8a030'),(-2.15,'#2f5490'),(2.15,'#8a3a5a'),(-1.0,'#6a8a3a'))):
        x,y=33.2*cos(a),33.2*sin(a);B=acc(x,y).at((x,y,0),a-pi/2);B.box(WD('#7a4e2c'),(0,0,1.5),(7,2.8,3))
        for e in(-1,1):[B.box(WD(),(e*3.3,q,3.7),(.26,.26,7.4),'xXyY') for q in(-1.3,1.3)]
        for j in range(10):
            u0=-4+j*.8;m=FB(c if j%2 else '#f4ead4');Q(B,m,(0,-.6,1),(u0,-2.8,6.5),(u0+.8,-2.8,6.5),(u0+.8,.0,8.3),(u0,.0,8.3));Q(B,m,(0,.6,1),(u0,2.0,6.7),(u0+.8,2.0,6.7),(u0+.8,.0,8.3),(u0,.0,8.3));Q(B,m,(0,-1,0),(u0,-2.8,5.8),(u0+.8,-2.8,5.8),(u0+.8,-2.8,6.5),(u0,-2.8,6.5))
        for j in range(22):B.cyl(PN(R.choice(['#d8482a','#f2b020','#6aa042','#e87a30','#b8486a','#e8d8a0'])),(-3+(j%11)*.6,-.8+(j//11)*.9,3.05),.30,.42,7,.16)
    def barrel(x,y,s=1):B=acc(x,y).at((x,y,0),R.uniform(0,3));w=WD('#8a5a34');B.cyl(w,(0,0,0),.95*s,1.3*s,12,1.2*s,0);B.cyl(w,(0,0,1.3*s),1.2*s,1.3*s,12,.95*s);[B.cyl(mat('#5a5048','metal',var=0),(0,0,q*s),1.12*s,.18*s,12,1.14*s,0) for q in(.5,1.9)]
    def crate(x,y,s=2.):B=acc(x,y).at((x,y,0),R.uniform(0,3));B.box(WD('#a87848'),(0,0,s/2),(s,s,s));[B.box(WD('#7a4e2c'),(e*s*.42,q*s*.5,s/2),(.3,.12,s),'xXyY') for e in(-1,1) for q in(-1,1)]
    for i in range(30):
        a=R.uniform(0,6.28);q=36+R.uniform(-1.2,1.2)
        if min(abs(math.atan2(sin(a-k*pi/4),cos(a-k*pi/4))) for k in range(8))<.24:continue
        (barrel if R.random()<.6 else crate)(q*cos(a),q*sin(a),R.uniform(.8,1.1) if 1 else 1)
    for i in range(8): # lamp posts with banners
        a=i*pi/4+pi/8;x,y=30.5*cos(a),30.5*sin(a);B=acc(x,y).at((x,y,0),a-pi/2);B.cyl(SN('#a4977f'),(0,0,0),.9,1.0,10,.7);B.box(WD('#4a2e1e'),(0,0,6),(.42,.42,11),'xXyY');B.box(WD('#4a2e1e'),(0,-1.1,10.6),(.25,2.6,.25));B.box(mat('#ffb04a','emit',s=9),(0,-2.2,9.7),(.7,.7,1.0));B.box(WD('#3a2418'),(0,-2.2,10.35),(1.0,1.0,.22))
        c=['#c8302a','#2f5490','#d8a030','#2f7f74'][i%4];[B.q(FB(c),*(p if s else p[::-1])) for s in(0,1) for p in[[(.3,-.1,10.2),(2.5,-.1,10.2),(2.5,-.1,5.2),(1.4,-.1,4.2),(.3,-.1,5.2)]]]
    for j in range(6): # strings of flags over the square
        a=j*2*pi/6+.2;b=a+2.4;p0=V((40*cos(a),40*sin(a),21));p1=V((40*cos(b),40*sin(b),21));nn=26
        for u in range(nn):
            f=lambda t:p0.lerp(p1,t)-V((0,0,6*4*t*(1-t)*.6));p,q=f(u/nn),f((u+1)/nn);B=acc(p.x*.8,p.y*.8).at((0,0,0));m=FB(['#e8483a','#f2b020','#2f8f84','#f4ead4','#4a6ac0'][(u+j)%5]);t=p.lerp(q,.5)-V((0,0,1.7));B.q(m,tuple(p),tuple(q),tuple(t));B.q(m,tuple(q),tuple(p),tuple(t))
    # trees, windmills, farms, hay
    for i in range(520):
        a=R.uniform(0,6.283);q=250+R.random()**1.6*560;x,y=q*cos(a),q*sin(a)
        if abs(y-RIV(x))<34 or abs(x)<14 and y<0:continue
        tree(x,y,H(x,y),R.uniform(1.4,2.6),R,R.random()<.45)
    for i in range(60):
        a=R.uniform(0,6.283);q=R.choice([73,112,151,190])+R.uniform(-1.5,1.5);x,y=q*cos(a),q*sin(a)
        if free(x,y,3) and math.hypot(x,y-165)>62:tree(x,y,H(x,y),R.uniform(.8,1.2),R)
    for x,y in((300,40),(-290,-90),(-330,120),(260,-200),(120,-420),(-180,-430)):
        z=H(x,y);B=acc(x,y);tower(B,x,y,z,7,20,'#8a4a34',14,False,True,'#f0e6d0',2);a=math.atan2(-y,-x);hub=V((x+cos(a)*9,y+sin(a)*9,z+19))
        for k in range(4):
            q=k*pi/2+.5;u=V((-sin(a)*cos(q),cos(a)*cos(q),sin(q)));w=V((-sin(a)*-sin(q),cos(a)*-sin(q),cos(q)));B.at((0,0,0))
            for s in(0,1):
                P_=[tuple(hub+u*1.5),tuple(hub+u*17),tuple(hub+u*17+w*4),tuple(hub+u*4+w*4)];B.q(FB('#f0e6d0'),*(P_ if s else P_[::-1]))
    for i in range(46):
        a=R.uniform(0,6.283);q=R.uniform(262,430);x,y=q*cos(a),q*sin(a)
        if abs(y-RIV(x))<44 or abs(x)<22:continue
        house(x,y,H(x,y),R.uniform(0,6),R.uniform(12,16),12,1,R,2)
    [a.flush() for a in A.values()]
    world(elev=36,rot=-118,strength=1.55,sune=4.6,ang=1.4,sunc='#ffd9a4',top='#4a86d8',mid='#a8cdf0',low='#ffe2b0')
def night():
    s=bpy.context.scene
    for o in list(s.objects):
        if o.type=='LIGHT':bpy.data.objects.remove(o)
    world(elev=40,rot=-60,strength=.26,sune=.55,ang=3,sunc='#a8c0ff',top='#101c50',mid='#2a3f86',low='#4a5a9a')
if __name__=='__main__':
    import os;os.makedirs(sys.argv[2],exist_ok=True);go(build,sys.argv[2],night,int(sys.argv[1]))
