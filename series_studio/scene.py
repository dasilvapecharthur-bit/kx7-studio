# test scene : the boy comes home (One Step) . python3 scene.py MODE args
import sys,time,os
_a=sys.argv[1:];sys.argv=sys.argv[:1]
from town import *
from cast import crew
from act import *
FPS=30;CUT=dict(A=(0,3.72),B=(3.72,5.36),C=(5.36,7.02),D=(7.02,11.30),E=(11.30,13.60));TOT=13.6
HR=-.75
BOY=[dict(text='Almost',start=8.15,end=8.81),dict(text="We're",start=9.13,end=9.36),dict(text='almost',start=9.36,end=9.80),dict(text='there',start=9.80,end=10.16)];KB=lips(BOY);KM=lips([dict(text=w,start=5.45+a,end=5.45+b) for w,a,b in(('They',0,.14),('asked',.14,.40),('me',.40,.50),('if',.50,.60),('we',.60,.72),('were',.72,.84),('finished',.84,1.38))])
E=lambda a,b,t:s3((t-a)/(b-a));mixv=lambda p,q,k:tuple(a+(b-a)*k for a,b in zip(p,q));bump=lambda t,a,d:math.sin(math.pi*min(1,max(0,(t-a)/d)))
shot=lambda t:[k for k,(a,b) in CUT.items() if t>=a-1e-6][-1]
EYE=(0,1.4,5.2)
def acting(C):
    """returns name -> (fn,face)"""
    A={}
    # the boy : tired walk down the square, stops ; then the lie
    w=Clip([('137_08',2.0,20,1.25)],go=0,path=lambda t:(.35*math.sin(t*.9)*(1-E(3.5,4.4,t)),max(1.4,13.2-2.65*t),0,0));st_=Clip([('79_54',.2,20,.5)],at=(0,1.4),yaw=0,go=0);ch=Clip([('79_73',.3,20,.75)],at=(0,1.4),yaw=0,go=0)
    tn=Clip([('79_73',.3,20,.75)],go=0,path=lambda u:(0,1.4,2.75*E(11.75,12.75,u+10),0,1))
    def boy(t):
        s=shot(t);strap=lambda e:dict(c=(e*.60,-.98,.25),k=.95,pole=(e*.9,.3,-1.))
        if s in'AB':return w(t),dict(look=(0,-8,4.6-1.6*bump(t,.9,1.4)),lw=.75,L=strap(1),R=strap(-1),nod=.10)
        if s=='C':return st_(t-5.3),dict(look=mixv((-3,-6,4.8),(1.8,-3,5.2),E(5.7,6.5,t)),lw=.95,L=strap(1),R=strap(-1),dz=-.05*bump(t,5.4,.7))
        if s=='D':# looks at them, up to the sky, swallows, lies, smile dies
            u=t-7.02;up=E(.15,.55,u)-E(.88,1.10,u);lk=mixv((.5,-9,4.9),(1.5,-4,13.5),up);lk=mixv(lk,(-1.6,-8,4.0),E(3.45,3.95,u))
            return ch(t-7),dict(look=lk,lw=.98,nod=-.02+.10*bump(t,8.18,.42)+.11*bump(t,9.38,.40)+.10*E(3.4,4.1,u),tilt=.10*E(1.15,1.6,u)-.16*E(2.1,2.6,u)+.08*E(3.4,4.,u),shrug=.9*bump(t,7.55,.75)+.35*E(1.2,1.6,u)-.35*E(3.2,3.8,u),lean=(.05*bump(t,9.2,1.0)-.04*up,.03*math.sin(t*1.7)),L=dict(c=(.55,-.98,.25+.05*math.sin(t*2)),k=.95,pole=(.9,.3,-1.)),R=dict(c=mixv((-.60,-.98,.25),(-1.25,-1.25,.45),bump(t,9.05,1.5)),k=.95,pole=(-.9,.4,-1.)))
        k=E(11.75,12.75,t);return tn(t-10),dict(look=mixv(mixv((0,-9,4.4),(5.5,2.2,5.6),E(11.7,12.2,t)),(2.2,12,9.5),E(12.1,12.7,t)),lw=.97,L=strap(1),R=strap(-1),dz=.07*bump(t,11.8,.9),nod=.06*bump(t,12.75,.8),lean=(.03,.03*math.sin(t*2)))
    SM=dict(sm=.0)
    KF=[(0,dict(op=.72,lo=.25,ti=.35,sm=-.2,br=.1)),(5.3,dict(op=.78,lo=.2,ti=.4,sm=-.2)),(5.9,dict(op=1.0,br=.35,ti=.5)),(7.0,dict(op=.98,br=.25,ti=.6,sm=-.15,lo=.1)),(7.25,dict(op=1.0,br=.30,ti=.6,sm=-.12)),(7.55,dict(op=1.12,br=.65,ti=.85,sm=-.30,py=-.35,pu=.72,tear=.35)),(7.95,dict(op=1.02,br=.45,ti=.9,sm=-.35,pu=.8,tear=.55,lo=.1)),(8.16,dict(op=.95,br=.4,ti=.75,sm=.10,tear=.6)),(8.55,dict(op=.92,br=.5,ti=.7,sm=.55,tear=.65,lo=.25,bl=.5)),(9.1,dict(op=.90,br=.5,ti=.75,sm=.62,tear=.7,lo=.3,bl=.5)),(9.9,dict(op=.84,br=.55,ti=.7,sm=.90,tear=.8,lo=.45,bl=.6)),(10.35,dict(op=.86,br=.55,ti=.8,sm=.85,tear=.85,lo=.42,bl=.6)),(10.8,dict(op=.88,br=.35,ti=.95,sm=-.10,tear=.95,px=-.35,py=.35,lo=.2)),(11.25,dict(op=.70,br=.25,ti=1.,sm=-.45,tear=1.,px=-.4,py=.45,lo=.15)),(12.2,dict(op=.9,br=.4,ti=.9,sm=-.25,tear=.8,px=.2,py=-.1)),(12.9,dict(op=1.1,br=.6,ti=1.,sm=-.45,tear=.9,py=-.35,pu=.75)),(13.6,dict(op=1.0,br=.5,ti=1.,sm=-.55,tear=1.,py=-.3,pu=.78,sw=0))]
    def fboy(t):
        f=keys(KF,t);m=mouth(KB,t,.95);j=m['jaw'];f['jaw']=j;f['wd']=m['wd']*(1+.10*max(0,f['sm']));f['ro']=m['ro'];f['op']*=blink(t,4) if not 7.3<t<8.0 else 1;f['op']*=1-bump(t,8.02,.16)
        if 7.72<t<7.98:f['wd']*=.86
        return f
    A['boy']=(boy,fboy)
    def SH(t):f_,k_=boy(t);b_=C['boy'];return pose(b_,f_,**k_)['ua1'][1]*b_.tall
    P=dict(mason=(1.15,-6.3),old=(-3.7,-7.0),baker=(4.5,-8.0),curl=(-1.35,-4.7),teen=(-6.3,-6.4),veil=(6.9,-6.2),fez=(-6.2,-9.4),bob=(-8.2,-4.4),twin=(3.7,-4.9),red=(7.2,-9.4),nan=(9.0,-3.8))
    IDL=dict(mason=('79_73',.6),old=('79_63',.6),baker=('79_47',1.),curl=('143_34',.2),teen=('79_54',1.),veil=('79_56',.6),fez=('142_16',9),bob=('79_95',.4),twin=('143_34',2.2),red=('79_68',.8),nan=('79_73',2.4));CH=dict(mason=('79_69',.6),old=('13_10',4.4),baker=('13_10',8.),curl=('143_34',2.4),teen=('13_10',11.),veil=('13_10',2.),fez=('13_26',10.),bob=('13_10',14.),twin=('143_34',.3),red=('13_10',6.),nan=('79_69',3.4))
    for i,(n,(x,y)) in enumerate(P.items()):
        yw=lambda a,b:math.atan2(b[0]-a[0],-(b[1]-a[1]));Y=yw((x,y),(0,3));id_=Clip([(*IDL[n],20,1.15)],at=(0,0),yaw=Y,go=.35);wk=Clip([('82_10',.6+.3*(i%4),9,1.)],at=(0,0),yaw=Y,go=0);chs=Clip([(*CH[n],9,1.5)],at=(0,0),yaw=Y,go=.3);r=random.Random(i);dl=r.uniform(0,.25)
        def fn(t,n=n,x=x,y=y,Y=Y,id_=id_,wk=wk,chs=chs,i=i,dl=dl):
            s=shot(t);lk=EYE if s!='A' else (0,13.2-2.55*t,4.6);d=np.array((0-x,1.4-y));d=d/np.linalg.norm(d);k=E(3.9+dl,4.75+dl,t);px,py=x,y+.8*k;kw=dict(look=lk,lw=.9)
            f=id_(t)
            if s=='B':
                a=wk(t-3.7);q=(.38 if n in('mason','veil','nan') else .7)*bump(t,3.8+dl,1.1);f={z:(sl(f[z],a[z],q) if np.ndim(f[z])==2 else f[z]+(a[z]-f[z])*q) for z in f};kw['lean']=(.22*E(4.4+dl,5.2,t),0)
                if n=='mason':kw['R']=dict(h=(-.80,-1.02,.70),k=min(1,1.6*bump(t,3.95,1.35)),pole=(-1,.3,-.6))
                if n in('curl','twin'):kw['dz']=.75*abs(math.sin((t-3.7)*5.2+i))*(t>3.8)
                if n=='old':kw['L']=dict(c=(.35,-1.05,.35),k=E(4.2,4.7,t));kw['R']=dict(c=(-.30,-1.05,.25),k=E(4.2,4.7,t))
                if n=='veil':kw['L']=dict(h=(.35,-.95,.25),k=E(4.1,4.6,t));kw['R']=dict(h=(-.35,-.95,.2),k=E(4.1,4.6,t))
            if s in'CD' :
                kw['lean']=(.18+.05*math.sin(t*2+i),0)
                if n=='mason':
                    k2=E(5.3,6.1,t);c=Clip([('22_03',1.2,9,.6)],at=(1.7,-1.35),yaw=yw((1.7,-1.35),(0,1.4)),go=0)(t-5.2);px=py=None;c['p']=np.array((1.7,-1.35,c['p'][2]));f=c;kw=dict(look=(0,1.4,5.0),lw=.98,L=dict(c=(.95,-.85,-1.0),k=.9),R=dict(w=mixv(tuple(SH(t)+np.array((.75,-.95,-.25))),tuple(SH(t)+np.array((.52,-.45,.625))),E(5.45,6.05,t)),k=1.,pole=(.5,-.3,1.),hd=(-.62,.62,-.42),hk=E(5.55,6.05,t)),nod=.08*math.sin(t*5),skirt=9)
            if s=='E':
                f=chs(t-11.3);px,py=x,y+.5;up=n not in('mason','nan','fez');kw=dict(look=(px*.6,py+4,9) if up else EYE,lw=.8,dz=(.9 if i%3 else .55)*abs(math.sin((t-11.3)*4.6+i*1.3)))
                if up:
                    for q,z in(('L',1),('R',-1)):kw[q]=dict(c=(z*(1.5+.25*math.sin(t*9+i*2)),-.30,2.45+.22*math.sin(t*11+i+z)),k=.95,pole=(z,.4,0))
            if px is not None:f=dict(f);f['p']=np.array((px+f['p'][0],py+f['p'][1],f['p'][2]))
            return f,kw
        def fc(t,n=n,i=i):
            s=shot(t);b_=blink(t,i+20)
            if s=='A':f=dict(op=1.05,br=.35)
            elif s=='B':k=E(4.2,4.9,t);f=dict(op=1.0+.18*k,br=.3+.6*k,ti=.35*k,jaw=(.22 if i%3==0 else .0)*k,ro=.5*(i%2),wd=.9,pu=1-.2*k)
            elif s in'CD':f=dict(op=1.12,br=.8,ti=.45,jaw=(.10 if i%3==0 else 0),sm=.1,pu=.85)
            else:f=dict(op=.9 if i%2 else 0.,br=.8,jaw=.75+.2*math.sin(t*13+i),wd=1.15,sm=.95,bl=.7)
            if n=='mason' and s=='C':m=mouth(KM,t,.8);f=dict(op=1.02-.12*E(6.3,6.9,t),br=.55,ti=.6,sm=.25+.3*E(6.4,6.9,t),jaw=m['jaw'],wd=m['wd'],ro=m['ro'],lo=.15)
            f['op']*=b_ if s!='E' else 1;return f
        A[n]=(fn,fc)
    return A
def cams(t):
    s=shot(t);a,b=CUT[s];u=(t-a)/(b-a);e=lambda x:x*x*(3-2*x)
    if s=='A':k=e(min(1,u*1.02));k2=1-(1-u)**1.6;p=mixv((-9.5,-21,21.5),(-.9,-13.2,6.3),k);q=mixv((9,46,33),(0,6.2,3.9),e(min(1,u*1.12)));return p,q,21+7*k,np.linalg.norm(np.array(p)-np.array((0,7,4))),5.6
    if s=='B':k=1-(1-u)**2;return mixv((1.2,1.9,3.9),(.25,.75,3.7),k),mixv((-1.0,-7,4.5),(-.75,-7,4.7),k),24,6.4,2.6
    if s=='C':k=e(u);return mixv((2.0,6.0,6.3),(1.05,5.0,5.5),k),mixv((.95,.2,4.1),(1.0,.2,4.25),k),36,mixv((6.3,),(5.6,),k)[0],2.4
    if s=='D':k=e(min(1,u*1.05));return mixv((.95,-4.6,4.75),(.35,-2.55,4.72),k),(.0,1.4,mixv((4.35,),(4.55,),k)[0]),mixv((38,),(41,),k)[0],math.hypot(1.4+mixv((4.6,),(2.55,),k)[0],.6)-.75,1.5
    k=e(u);r=E(11.95,12.5,t);return mixv((2.6,7.4,6.2),(1.15,5.5,4.75),k),mixv((-.2,-5.5,4.9),(-.25,-2.6,5.1),k),28,mixv((12.4,),(4.2,),r)[0],2.0
HID=()
def visible(n,f):
    s=shot(f/FPS);return n=='boy' if s=='D' else n!='boy' if s=='B' else n not in HID if s=='C' else True
def make(names=None,fast=False):
    reset();sc=setup();build();sky(sc);C=crew();AC=acting(C);N=int(TOT*FPS)+2;ACT={}
    import collide
    ed=[int(math.ceil(a*FPS-1e-6)) for a,_ in CUT.values()]+[N];SEG=list(zip(ed[:-1],ed[1:]))
    import hashlib;hk='sol_'+hashlib.md5((open('scene.py').read().split('def cams')[0]+open('collide.py').read()+open('act.py').read()+open('cast.py').read()).encode()).hexdigest()[:10]+'.npz'
    FN,INFO=collide.solve(C,{n:AC[n][0] for n in C},N,FPS,SEG,visible,cache=hk,touch=lambda a,p,b,q,f:shot(f/FPS)=='C' and {a,b}=={'boy','mason'} and ((p in(4,5) and a=='mason' and q in(1,2,6,7)) or (q in(4,5) and b=='mason' and p in(1,2,6,7))))
    for a_,n in enumerate(INFO['names']):# how smooth the corrections are
        o=INFO['off'][a_];v=np.abs(np.diff(o,axis=0)).max(-1);v[[x-1 for x,_ in SEG[1:]]]=0;h=np.abs(np.diff(INFO['ho'][a_],axis=0)).max((-1,-2));h[[x-1 for x,_ in SEG[1:]]]=0;print('  move',n,'max',round(float(np.abs(o).max()),2),'speed/frame',round(float(v.max()),3),'hand',round(float(h.max()),3))
    for n in C:ACT[n]=Actor(C[n],FN[n],AC[n][1],N,FPS)
    # caps thrown in the air
    H=[];HP=[]
    for i in range(16):
        b=MB();k=i%3;c=['#dcbc7c','#c8402e','#2a7f8a','#8a3a5a','#e8a030'][i%5]
        if k==0:b.add(loft([(0,0,0,.95,.95),(.06,0,0,.60,.60),(.40,0,0,.50,.50),(.45,0,0,.3,.3)],32,2.6),mat(c,'weave',None,1.6))
        elif k==1:b.add(loft([(0,0,0,.52,.52),(.55,0,0,.42,.42)],28,2.4),mat(c,'weave',None,.8))
        else:b.add(loft([(0,0,0,.72,.66),(.25,0,0,.74,.68),(.45,0,0,.3,.3)],28,4.),mat(c,'weave',None,.8))
        o=b.obj('hat',True,.9)
        for tr_ in range(400):# a flight that hits nobody and no other hat
            r=random.Random(i+100*tr_);x0,y0=r.uniform(-6,6),r.uniform(-8.5,-3.2);vx,vy,vz=r.uniform(-1.4,1.4),r.uniform(-.5,1.2),r.uniform(15,19.5);t0=11.0+r.uniform(0,.28);w=[r.uniform(-7,7) for _ in range(3)];ok=True;pth=[]
            for f in range(int(11.3*30),N,2):
                T=f/30-t0
                if T<0:pth.append(None);continue
                p=np.array((x0+vx*T,y0+vy*T,7.6+vz*T-7*T*T));pth.append(p)
                if any(np.linalg.norm(p-(np.array(ACT[n].head[f])+(0,0,.8)))<1.9 for n in C):ok=False;break
                if any(q[len(pth)-1] is not None and np.linalg.norm(q[len(pth)-1]-p)<1.5 for q in HP if len(q)>=len(pth)):ok=False;break
            if ok:break
        HP.append(pth);print('hat',i,'try',tr_,ok)
        for f in range(int(11.2*30),N,2):T=max(0,f/30-t0);o.location=(x0+vx*T,y0+vy*T,7.6+vz*T-7*T*T if f/30>=t0 else -20);o.rotation_euler=[q*T for q in w];o.keyframe_insert('location',frame=f);o.keyframe_insert('rotation_euler',frame=f)
        H.append(o)
    nosample();L={}
    L['D']=fill('fD',210,(-4.2,-5.5,7.2),(0,1.4,5),(1,.86,.70),3.2);L['D2']=fill('fD2',260,(4.5,5.5,8),(0,1.4,5),(1,.72,.42),1.6);L['E']=fill('fE',160,(4.,6.5,7.5),(0,1.4,5),(1,.86,.70),3.);L['B']=fill('fB',420,(2,4,9),(0,-6,4),(1,.86,.68),5.);cam=camera((0,0,0),(0,1,0),25,5,2.8)
    def at(f):
        t=f/FPS;s=shot(t);sc.frame_set(f);p,q,l,fo,ap=cams(t);cam.data.lens=l;cam.data.dof.focus_distance=float(fo);cam.data.dof.aperture_fstop=ap/6
        import mathutils
        for d,g in((0,f),):cam.location=p;cam.rotation_euler=(V(q)-V(p)).to_track_quat('-Z','Y').to_euler()
        L['D'].hide_render=L['D2'].hide_render=s!='D';L['B'].hide_render=s!='B';L['E'].hide_render=s!='E'
        for n in C:
            vis=visible(n,f);C[n].o.hide_render=not vis
            if vis and not(n!='boy' and s=='A' and f%3):C[n].setface(**AC[n][1](t))
        for o in H:o.hide_render=s!='E'
    if True:# camera keys, so that the picture can blur
        for f in range(N):
            t=f/FPS;p,q,l,fo,ap=cams(t);cam.location=p;e=(V(q)-V(p)).to_track_quat('-Z','Y').to_euler();cam.rotation_euler=e;cam.keyframe_insert('location',frame=f);cam.keyframe_insert('rotation_euler',frame=f)
    cuts=[b-1 for a,b in SEG[:-1]];n_=0# nothing smears over a cut
    for ac in bpy.data.actions:
        for ly in ac.layers:
            for sp in ly.strips:
                for cb in sp.channelbags:
                    for fc in cb.fcurves:
                        for kp in fc.keyframe_points:
                            if int(kp.co[0]) in cuts:kp.interpolation='CONSTANT';n_+=1
    print('cut keys',n_);sc.render.motion_blur_position='START';globals()['cast_']=C;return sc,at,cam
if __name__=='__main__':
    m=_a[0];t0=time.time()
    sc,at,cam=make();print('make',round(time.time()-t0,1),flush=True)
    if m=='peek':# peek w spp t,t,t out
        w=int(_a[1]);sc.render.resolution_x=w;sc.render.resolution_y=w*16//9;sc.cycles.samples=int(_a[2]);sc.render.image_settings.file_format='JPEG';F=[]
        for x in _a[3].split(','):
            t1=time.time();at(int(round(float(x)*30)));t2=time.time();p=f'/home/claude/lab/st/pk_{float(x):05.2f}.jpg';sc.render.filepath=p;bpy.ops.render.render(write_still=True);F.append(p);print(x,round(t2-t1,2),round(time.time()-t2,1),flush=True)
        import cv2;I=[cv2.imread(f) for f in F];W=int(_a[5]) if len(_a)>5 else len(I);I+=[I[0]*0]*(-len(I)%W);cv2.imwrite(_a[4],np.vstack([np.hstack(I[i:i+W]) for i in range(0,len(I),W)]),[1,90])

    if m=='anim':# anim dir w h spp step mb : resumable, one file per frame
        d,w,h,spp,step,mb=_a[1],int(_a[2]),int(_a[3]),int(_a[4]),int(_a[5]),int(_a[6]);os.makedirs(d,exist_ok=True);R=sc.render;R.resolution_x,R.resolution_y=w,h;sc.cycles.samples=spp;R.use_motion_blur=bool(mb);R.motion_blur_shutter=.4;R.image_settings.file_format='PNG';R.image_settings.compression=15
        rg=[int(x) for x in _a[7].split('-')] if len(_a)>7 else (0,408)
        for f in range(rg[0],rg[1],step):
            p=f'{d}/{f:04d}.png'
            if os.path.exists(p):continue
            t1=time.time();sc.cycles.seed=f;at(f);R.filepath=d+f'/tmp{rg[0]}.png';bpy.ops.render.render(write_still=True);os.rename(d+f'/tmp{rg[0]}.png',p);print('F',f,round(time.time()-t1,1),flush=True)

    if m=='check':
        import collide;collide.check(cast_,sc,range(*([0,408] if len(_a)<3 else map(int,_a[2].split('-'))),int(_a[1])),visible)
