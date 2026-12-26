# the square people, new generation : one mesh, bones, real clothes and materials
from core import *
from face import Face
HW,HD,HH=.78,.68,.74;NZ=4.44;HC=NZ+.10+HH   # head half sizes, neck height, head centre
SHX,SHZ,ELZ,WRZ=1.17,4.10,3.20,2.32;LX,LZ,KZ,AZ=.44,2.50,1.42,.34
RJ=dict(hip=(0,0,2.5),chest=(0,0,3.3),head=(0,0,NZ),ua0=(-SHX,0,SHZ),fa0=(-SHX,0,ELZ),ha0=(-SHX,0,WRZ),ua1=(SHX,0,SHZ),fa1=(SHX,0,ELZ),ha1=(SHX,0,WRZ),th0=(-LX,0,LZ),sh0=(-LX,0,KZ),ft0=(-LX,0,AZ),th1=(LX,0,LZ),sh1=(LX,0,KZ),ft1=(LX,0,AZ),tail=(.36,-.56,4.25),tail2=(.36,-.62,3.3),prop=(0,.6,3.4))
st=lambda x:np.clip(x,0,1)**2*(3-2*np.clip(x,0,1))
def wz(a,b,z0,h):return lambda v:(lambda k:{a:k,b:1-k})(st((v[:,2]-z0+h)/(2*h)))
WT=lambda v:(lambda k:{'chest':k,'hip':1-k})(st((v[:,2]-2.55)/1.0))
class Blox:
    def __init__(s,name,skin,face,top='#c8902c',topx='weave',leg='#4a3c30',legx='weave',shoe='#5a3a22',trim=None,cuff=None,glove=None,wt=1.,belly=0.,coat=None,belt='#4a2c1a',collar=True,btn='#d8a640',btx=0.,nose=False,sleeve=None,tall=1.,hscale=1.,sc=5.,ear=True):
        s.name=name;s.hatted=False;s.coat=coat or 0;s.F=Face(skin,**face);s.skin=skin;s.wt=wt;s.tall=tall;s.b=b=MB();s.belly=belly;M=lambda c,x='weave',k=.55,n=.9,**o:mat(c,x,None,k,n,**o)
        s.M=M;sk=mat(skin,None,.52,sss=.0,name='skin');s.T=T=M(top,topx,sheen=.25);L=M(leg,legx,sheen=.15);Sh=mat(shoe,'leather',None,.6,1.,coat=.15);TR=M(trim,'weave',sheen=.2) if trim else T;W=.93*wt;D=.50+.16*belly;s.W,s.D=W,D
        # trousers
        for q in(0,1):
            x=(-1,1)[q]*LX*wt**.5;j=lambda z,k,ky=1.:(z,x,0,.40*k,.42*k*ky);b.add(loft([j(2.62,.94),j(2.2,1.02),j(1.6,.98),j(1.42,.99),j(1.2,.98),j(.72,1.02),j(.70,.8)],36,7.),L,wz(f'th{q}',f'sh{q}',KZ,.28))
            b.add(loft([j(1.02,1.02),j(1.0,1.12),j(.84,1.13),j(.82,1.06),j(.5,1.05),j(.30,1.08)],36,7.),Sh,f'sh{q}');b.add(rbox(.86,1.20,.46,.16,4),Sh,f'ft{q}',(x,-.15,.30));b.add(rbox(.92,1.28,.15,.05,2),mat('#2a1c14','leather',None,.6),f'ft{q}',(x,-.15,.075))
            for i in range(3):b.add(rbox(.34,.045,.05,.02,2),mat('#e8dcc0','weave'),f'ft{q}' if i<2 else f'sh{q}',(x,-.43+.13*i-.0*i,.545+.05*i if i<2 else .80),(-.25,0,0))
        # torso
        cy=-.10*belly;b.add(loft([(2.36,0,cy,W*.86,D*.86),(2.42,0,cy,W*.97,D*.98),(3.0,0,cy,W*1.0,D*1.02),(3.7,0,cy*.6,W*1.01,D*1.0),(4.20,0,0,W*.99,.50),(4.36,0,0,W*.93,.46),(4.43,0,0,W*.62,.36)],56,8.),T,WT);s.cy=cy
        if coat:
            z0=2.62-coat;b.add(loft([(2.74,0,cy,W*1.005,D*1.03),(2.60,0,cy,W*1.03,D*1.08),(z0+.12,0,cy,W*(1.05+.13*coat),D*(1.10+.20*coat)),(z0,0,cy,W*(1.06+.14*coat),D*(1.11+.22*coat)),(z0,0,cy,W*(1.02+.14*coat),D*(1.04+.2*coat)),(2.5,0,cy,W*.98,D*.98)],64,7.,(0,0)),T,lambda v:(lambda k,x:{'hip':1-k,'th0':k*(1-x),'th1':k*x})(st((2.45-v[:,2])/1.3)*.62,st((v[:,0]+.45)/.9)))
            if trim:b.add(loft([(z0+.20,0,cy,W*(1.06+.12*coat),D*(1.12+.19*coat)),(z0+.02,0,cy,W*(1.075+.14*coat),D*(1.13+.22*coat))],64,7.,(0,0)),TR,lambda v:(lambda k,x:{'hip':1-k,'th0':k*(1-x),'th1':k*x})(st((2.45-v[:,2])/1.3)*.62,st((v[:,0]+.45)/.9)))
        s.fy=lambda z:cy-(D*1.02 if z<3.8 else .50)
        if btn:
            b.add(rbox(.30,.05,1.72,.02,2),TR if trim else T,WT,(btx,cy*.8-D*1.0-.012,3.42));G=mat(btn,'metal',None,1.,.6,1.)
            for i in range(4):b.add(ball(.075,12,8,(1,.55,1)),G,WT,(btx,cy*.8-D*1.02-.05,4.02-.42*i))
        if belt:b.add(loft([(2.52,0,cy,W*1.02,D*1.04),(2.53,0,cy,W*1.055,D*1.09),(2.78,0,cy,W*1.055,D*1.09),(2.79,0,cy,W*1.02,D*1.04)],56,8.,(0,0)),mat(belt,'leather',None,.7,1.),WT);b.add(rbox(.44,.09,.38,.05,3),mat('#c89a3a','metal',None,1.,.5,1.),WT,(btx,cy-D*1.09-.03,2.655));b.add(rbox(.26,.10,.20,.03,2),mat(belt,'leather',None,.7,1.),WT,(btx,cy-D*1.09-.035,2.655))
        if collar:
            for e in(-1,1):b.add(rbox(.52,.10,.30,.045,3),TR,'chest',(e*.31,-.47,4.33),(.45,e*.30,e*.10));
            b.add(loft([(4.26,0,.02,.74,.50),(4.30,0,.02,.80,.55),(4.50,0,.03,.76,.52),(4.50,0,.03,.68,.45),(4.30,0,.02,.66,.42)],48,5.,(0,0)),TR,'chest')
        for e in(-1,1):# pockets with a flap
            b.add(rbox(.50,.06,.46,.03,2),T,WT,(e*.52*wt,cy-D*1.03,3.02));b.add(rbox(.54,.08,.16,.03,2),TR,WT,(e*.52*wt,cy-D*1.05,3.22))
        # arms
        SL=M(sleeve,topx,sheen=.25) if sleeve else T;C=M(cuff,'weave') if cuff else TR;HM=mat(glove,'leather',None,.7) if glove else sk
        for q in(0,1):
            e=(-1,1)[q];x=e*SHX*max(1,wt**.8);s.ax=abs(x);j=lambda z,k:(z,x,0,.33*k,.35*k);b.add(loft([j(4.40,.60),j(4.37,.88),j(4.26,1.03),j(3.9,1.05),j(3.4,.98),j(3.2,1.0),j(3.0,.97),j(2.6,1.0),j(2.46,1.02),j(2.44,.85)],36,6.5),SL,wz(f'ua{q}',f'fa{q}',ELZ,.26))
            b.add(loft([j(2.44,1.0),j(2.42,1.13),j(2.66,1.15),j(2.68,1.04)][::-1],36,6.5,(0,0)),C,f'fa{q}');b.add(rbox(.12,.62,.06,.02,2),mat(btn or '#d8a640','metal',None,1.,.5,1.),f'fa{q}',(x+e*.33,0,2.55),(0,0,0),.6)
            h=f'ha{q}';b.add(rbox(.44,.50,.42,.12,4),HM,h,(x,-.01,2.23));
            for i in range(4):b.add(rbox(.21,.122,.30,.055,3),HM,h,(x-e*.035,-.185+.122*i,1.955+(.02 if i in(0,3) else 0)),(0,e*.28,0))
            b.add(rbox(.15,.16,.32,.065,3),HM,h,(x-e*.10,-.285,2.16),(.50,0,0))
        # head
        s.fm=fm=bpy.data.materials.new('face_'+name);fm.use_nodes=True;nt=fm.node_tree;p=nt.nodes['Principled BSDF'];p.inputs['Roughness'].default_value=.50;p.inputs['Specular IOR Level'].default_value=.35;s.im=bpy.data.images.new('F_'+name,768,768);ti=nt.nodes.new('ShaderNodeTexImage');ti.image=s.im;ti.extension='EXTEND';ti.interpolation='Linear';nt.links.new(ti.outputs[0],p.inputs['Base Color'])
        p.inputs['Subsurface Weight'].default_value=.0
        v,F,U=rbox(2*HW,2*HD,2*HH,.17,5,cut=2);U=[[(.5,.985)]*len(f) if min(v[i][1] for i in f)>HD*.2 else [((v[i][0]/(2*HW)+.5)*.98+.01,(v[i][2]/(2*HH)+.5)*.98+.01) for i in f] for f in F];b.add((v+np.array((0,0,HC)),F,U),fm,'head')
        b.add(loft([(4.36,0,.02,.34,.30),(4.60,0,.02,.36,.32)],24,4.),sk,'head')
        if ear:
            for e in(-1,1):b.add(rbox(.13,.26,.34,.06,3),sk,'head',(e*(HW+.03),.03,HC-.02))
    # ------------- accessories
    def scarf(s,c,L=1.7,stripe=None):
        K=s.M(c,'knit',.75,1.,sheen=.4);s.b.add(loft([(4.20,0,-.02,.72,.56),(4.24,0,-.03,.86,.68),(4.40,0,-.03,.90,.72),(4.56,0,-.02,.84,.67),(4.60,0,-.02,.70,.54)],56,3.6),K,'chest');s.b.add(loft([(4.05,0,-.05,.70,.60),(4.10,0,-.06,.82,.70),(4.26,0,-.06,.86,.73),(4.34,0,-.04,.74,.62)],56,3.8),K,'chest',(0,.30,-.04),(.08,0,0))
        w=lambda v:(lambda k:{'tail':1-k,'tail2':k})(st((3.75-v[:,2])/.9));P=tr(rbox(.40,.13,L,.05,2,cut=8),(.36,-.62,4.25-L/2));s.b.add(P,K,w)
        if stripe:
            for i in range(2):s.b.add(rbox(.415,.145,.12,.05,2),s.M(stripe,'knit',.75),w,(.36,-.62,4.25-L+.28+.24*i))
        for i in range(7):s.b.add(tube([(.20+.053*i,-.62,4.27-L),(.20+.053*i,-.63,4.17-L),(.195+.055*i,-.62,4.06-L)],[.022,.024,.014],5),K,w)
    def patch(s,q,c):
        e=(-1,1)[q];s.b.add(rbox(.06,.40,.42,.025,2),s.M(c,'weave',.9),wz(f'ua{q}',f'fa{q}',ELZ,.26),(e*(s.ax+.335),.05,3.22))
    def apron(s,c,x='weave',z0=1.5):
        A=s.M(c,x,.6);s.b.add(rbox(1.25*s.wt,.07,1.25,.03,2,cut=4),A,WT,(0,s.cy-s.D*1.05-.03,3.45));v,F,U=rbox(1.75*s.wt,.07,2.75-z0,.03,2,cut=8);s.b.add(tr((v,F,U),(0,s.cy-s.D*1.22-.05,(2.75+z0)/2),(-.05,0,0)),A,lambda v:(lambda k,x:{'hip':1-k,'th0':k*(1-x),'th1':k*x})(st((2.45-v[:,2])/1.3)*.62,st((v[:,0]+.45)/.9)));[s.b.add(rbox(.14,1.05*s.D*2,.06,.02,2),A,'chest',(e*.45*s.wt,0,4.40)) for e in(-1,1)];[s.b.add(rbox(.52,.07,.50,.03,2),A,'hip',(e*.40*s.wt,s.cy-s.D*1.22-.10,2.02)) for e in(-1,1)]
    def glasses(s,c='#c89a3a',r=.20,x=.33,z=.06,sq=0):
        G=mat(c,'metal',None,1.,.4,1.)
        for e in(-1,1):s.b.add(tube([(e*x*HW*1.42+r*cos(a)*1.02,-HD-.05,HC+z+r*sin(a)) for a in np.linspace(0,2*pi,17)],[.020]*17,6,res=2),G,'head');s.b.add(tube([(e*(x*HW*1.42+r),-HD-.05,HC+z),(e*(HW+.02),-HD-.02,HC+z+.02),(e*(HW+.05),.05,HC+z+.03)],[.016]*3,6),G,'head')
        s.b.add(tube([(-x*HW*1.42+r,-HD-.05,HC+z),(0,-HD-.08,HC+z+.04),(x*HW*1.42-r,-HD-.05,HC+z)],[.018]*3,6),G,'head')
    def stache(s,c,k=1.):
        H=mat(c,'hair',None,1.2,.8,sheen=.3)
        for e in(-1,1):
            for l in range(3):s.b.add(tube([(e*.02,-HD-.05,HC-.22-.02*l),(e*.20*k,-HD-.13,HC-.27-.03*l),(e*.42*k,-HD-.12,HC-.25-.03*l),(e*(.56-.06*l)*k,-HD-.06,HC-.12-.05*l)],[.06,.10,.075,.012],10,.7,(0,.8,HC)),H,'head')
    def beard(s,c,L=.5):
        H=mat(c,'hair',None,1.2,.8,sheen=.3);r=random.Random(5)
        for l in range(2):
            for i in range(13):
                a=-1+2*(i+.5*l)/12.5;x=a*HW*1.02;y=-HD-.03 if abs(a)<.86 else -.25;z=HC-.40+.12*abs(a)**3;ln=L*(1-.55*abs(a))*r.uniform(.85,1.1);s.b.add(tube([(x*.98,y+.05,z+.06),(x*1.02,y-.06-.03*l,z-.12),(x*.92,y-.07,z-.12-ln*.6),(x*.72,y-.01,z-.16-ln)],[.09,.115,.09,.012],10,.6,(0,.4,HC)),H,'head')
    # ------------- hair : layered locks
    def hair(s,c,st_='messy',seed=1,L=.42,back=.55,n=1.,c2=None):
        H=mat(c,'hair',None,1.1,1.,sheen=.35);r=random.Random(seed);b=s.b
        cap=rbox(2*HW+.12,2*HD+.10,2*HH*.32,.17,5,cut=3);b.add(cap,H,'head',(0,.045,HC+HH*.84+(.05 if not s.hatted else -.10)));
        if back:b.add(rbox(2*HW+.10,HD*1.05,2*HH*back+.30,.18,5,cut=3),H,'head',(0,HD*.55,HC+HH*.72-HH*back))
        C=(0,.05,HC);top=HC+HH+(.07 if not s.hatted else -.10)
        def lock(P,w,f=.55):b.add(tube(P,[w*.55,w,w*.86,.014],10,f,C,4,1.,.05),H,'head')
        if st_ in('messy','swept','bob','long'):
            nf=int(11*n);
            for l in range(3):# fringe, sweeps to one side
                for i in range(nf):
                    u=-1+2*(i+.33*l)/(nf-.6);x=u*HW;d=(.15+.09*(l==0)+r.uniform(-.05,.06)+.16*abs(u)**2)*L/.42;sw=(.16+r.uniform(-.06,.10))*(1 if st_!='swept' else 1.7);lock([(x*.72-.05,-HD*.25,top+.05+.03*l),(x*.90,-HD*.86,top+.04+.03*l),(x+sw*.5,-HD-.075-.035*l,top-.16-d*.35),(max(-HW-.06,min(HW+.06,x+sw)),-HD-.055-.03*l,top-.16-d)],.135+r.uniform(-.02,.03))
            for l in range(3 if not s.hatted else 0):# crown
                for i in range(int(12*n)):
                    a=2*pi*(i+.33*l)/int(12*n)+r.uniform(-.1,.1);k=.30+.27*l;o=(cos(a),sin(a));up=r.uniform(.03,.12)*(1.6 if st_=='messy' else .5);p=lambda q,z:(o[0]*HW*q,.03+o[1]*HD*q,z);lock([p(k*.5,top+.06),p(k*.9,top+.13+up*.4),p(k*1.25+.12,top+.10+up),p(min(1.16,k*1.5+.26),top-.02+up*1.1-.10*l)],.14+r.uniform(-.02,.03))
            nb=int(15*n)
            for l in range(3):# sides and back
                for i in range(nb):
                    a=-.12+(pi+.24)*(i+.33*l)/(nb-.5);o=(cos(a),sin(a));k=1.06+.035*l;ln={'messy':.62,'swept':.58,'bob':1.05,'long':1.9}[st_]*(1-.20*l)*r.uniform(.88,1.1);side=abs(o[0])>.9;ln*=(.62 if side and st_ in('messy','swept') else 1);X,Y=sg(o[0],.45)*HW,sg(o[1],.45)*HD;fl=r.uniform(.0,.10)*(1 if st_=='messy' else -.3);lock([(X*.72,Y*.72+.03,top+.02),(X*k+0,Y*k+.05,top-.20),(X*(k+.02),Y*(k+.02)+.05,top-.20-ln*.55),(X*(k+fl),Y*(k+fl)+.06,top-.20-ln)],.145+r.uniform(-.02,.03))
        if st_=='curly':
            for l in range(2):
                for i in range(int(95*n)):
                    z=1-1.35*(i+.5)/(95*n);a=i*2.399+l*.8;q=sqrt(max(0,1-z*z));x,y=cos(a)*q,sin(a)*q
                    if y<-.35 and z<.42:continue
                    m=max(abs(x),abs(y),abs(z));P=(x/m*(HW+.05),.05+y/m*(HD+.06),HC+max(-.42,z/m)*(HH+.07));b.add(ball(.135+r.uniform(-.02,.045),10,7),H,'head',(P[0]+r.uniform(-.04,.04),P[1]+r.uniform(-.03,.03),P[2]+r.uniform(-.03,.03)))
        if st_=='bun':
            for i in range(30):
                a=2*pi*i/30;o=(sg(cos(a),.5),sg(sin(a),.5));z=.30 if o[1]<-.4 else -.30;lock([(o[0]*(HW+.05),.04+o[1]*(HD+.06),HC+z*HH),(o[0]*(HW+.085),.04+o[1]*(HD+.095),HC+.62*HH),(o[0]*HW*.80,.05+o[1]*HD*.80,top+.06),(o[0]*.12,.10+o[1]*.10,top+.12)],.115)
            b.add(ball(.34,20,14,(1,1,.86)),H,'head',(0,.10,top+.34))
            for i in range(9):a=i*.7;lock([(.30*cos(a),.10+.30*sin(a),top+.14),(.36*cos(a+.7),.10+.36*sin(a+.7),top+.32),(.28*cos(a+1.4),.10+.28*sin(a+1.4),top+.52),(.05,.10,top+.64)],.075)
        return H
    def hat(s,c,kind='cap',c2=None):
        s.hatted=True
        A=s.M(c,'weave',.8,sheen=.3);B=s.M(c2 or c,'weave',.8);t=HC+HH;b=s.b
        if kind=='turban':
            for i in range(7):b.add(tube([((HW+.10-.045*max(0,i-3))*sg(cos(a),.55),.03+(HD+.12-.045*max(0,i-3))*sg(sin(a),.55),t-.20+.115*i+.07*sin(a*1+i*1.3)) for a in np.linspace(0,2*pi,25)],[.115]*25,10,.85,res=2),A if i%3 else B,'head')
            b.add(ball(.62,20,12,(1,.92,.5)),A,'head',(0,.03,t+.42));b.add(ball(.10,12,8,(1,.5,1)),mat('#d8a640','metal',None,1.,.4,1.),'head',(0,-HD-.25,t+.06))
        if kind=='straw':
            S=mat(c,'weave',None,1.6,1.4);b.add(loft([(t-.06,0,.02,1.30,1.22),(t-.02,0,.02,1.32,1.24),(t+.05,0,.02,.86,.78),(t+.12,0,.02,.76,.68),(t+.46,0,.02,.66,.60),(t+.52,0,.02,.44,.4)],48,2.6),S,'head');b.add(loft([(t+.10,0,.02,.79,.71),(t+.26,0,.02,.755,.675)],48,2.6,(0,0)),B,'head')
        if kind=='cap':b.add(loft([(t-.16,0,.02,HW+.10,HD+.10),(t+.10,0,.02,HW+.12,HD+.13),(t+.34,0,.02,HW-.02,HD-.02),(t+.40,0,.02,.3,.3)],48,4.5),A,'head');b.add(loft([(t-.20,0,.02,HW+.13,HD+.13),(t+.02,0,.02,HW+.13,HD+.13)],48,4.5,(0,0)),B,'head')
        if kind=='fez':b.add(loft([(t-.02,0,.05,.52,.50),(t+.62,0,.05,.42,.40)],40,2.4),A,'head');b.add(tube([(0,.05,t+.63),(.3,.05,t+.66),(.50,.05,t+.45),(.52,.05,t+.15)],[.03,.025,.03,.055],7),B,'head')
        if kind=='veil':
            for i in range(26):
                a=-.35+(pi+.7)*i/25;X,Y=sg(cos(a),.5)*(HW+.13),.04+sg(sin(a),.5)*(HD+.14);b.add(tube([(X*.6,Y*.6,t+.15),(X,Y,t-.12),(X*1.06,Y*1.06,HC-.35),(X*1.18,Y*1.15,NZ-.35)],[.10,.15,.15,.12],8,.45,(0,.05,HC)),A,'head')
            b.add(rbox(2*HW+.26,2*HD+.24,.34,.15,4),A,'head',(0,.04,t+.02));b.add(tube([(-HW-.08,-HD-.03,t-.10),(0,-HD-.14,t+.02),(HW+.08,-HD-.03,t-.10)],[.06]*3,8),B,'head')
    def done(s):
        o=s.b.obj(s.name,True,1.05);s.o=o;ar=bpy.data.armatures.new('A_'+s.name);a=bpy.data.objects.new('A_'+s.name,ar);bpy.context.scene.collection.objects.link(a);bpy.context.view_layer.objects.active=a;bpy.ops.object.mode_set(mode='EDIT')
        s.RJ={k:np.array((v[0]*(s.ax/SHX if k[:2] in('ua','fa','ha') else 1)*(s.wt**.5 if k[:2] in('th','sh','ft') else 1),v[1],v[2])) for k,v in RJ.items()}
        for k,p in s.RJ.items():e=ar.edit_bones.new(k);e.head=p;e.tail=p+np.array((0,.3,0))
        bpy.ops.object.mode_set(mode='OBJECT');m=o.modifiers.new('A','ARMATURE');m.object=a;s.a=a;o.parent=a;a.scale=(s.tall,)*3
        for p in a.pose.bones:p.rotation_mode='QUATERNION'
        s.setface();return s
    def setface(s,**k):
        x=s.F.draw(**k)[::-1].astype(np.float32)/255;y=np.ones((768,768,4),np.float32);y[...,:3]=x;s.im.pixels.foreach_set(y.ravel());s.im.update();s.im.update_tag();[m.update_tag() for m in s.o.data.materials if m and m.node_tree and any(getattr(q,'image',None) is s.im for q in m.node_tree.nodes)];bpy.context.view_layer.update()
