import sys;ONLY=sys.argv[1:];sys.argv=[sys.argv[0]];src=open('/home/claude/bl/exph.py').read();cut=src.index("KW=dict(hair");code=src[:cut]
code=code.replace("G={'g':h.g","G=h if isinstance(h,dict) else {'g':h.g",1).replace("pr={'g':None","pr=h.pop('_pr') if isinstance(h,dict) and '_pr' in h else {'g':None",1)
i=code.index("G=h if");j=code.index("pr=h.pop");k=code.index("inv={o:k")
# parents must be popped before the inverse map is made
code=code.replace("    s=bpy.context.scene;bpy.context.view_layer.update();","    PR=h.pop('_pr') if isinstance(h,dict) else None;s=bpy.context.scene;bpy.context.view_layer.update();",1).replace("pr=h.pop('_pr') if isinstance(h,dict) and '_pr' in h else","pr=PR if PR else",1).replace("face=list(o.matrix_world.translation-h.h.matrix_world.translation)","face=[0,0,0]")
exec(code)
from PIL import Image,ImageDraw
def stash(h,c,z=.655,w=.40,th=.085):H=h.m(c,'hair');[tube([(q*.03,-.70,z+.03),(q*w*.5,-.735,z+.035),(q*w,-.70,z-.055),(q*(w+.07),-.66,z-.02)],[th,th*1.05,th*.75,.015],H,h.h,8,6) for q in(-1,1)]
def dad(hel):
    s=Base((0,0,0),0,face2('/home/claude/bl/t0.png',hair='#4a2414'),'#e2a680','#e4e0d6','#e4e0d6','#d8602a',glove='#d8602a',sole='#2a2f3a',wt=1.14);m=s.m;O=m('#d8602a','paint');K=m('#2a2f3a','leather')
    box((0,.78,1.1),(1.5,.66,1.8),m('#cfcabe','paint'),.18,par=s.b,seg=5);[cyl((q*.40,1.08,1.2),.24,.24,1.4,O,par=s.b,n=28,b=.08) for q in(-1,1)];box((0,-.52,1.10),(1.02,.16,.62),m('#cfcabe','paint'),.08,par=s.b);[cyl((-.30+i*.20,-.62,1.20),.07,.07,.05,mat(c,'emit',s=4),(pi/2,0,0),s.b,16,.01) for i,c in enumerate(('#ff4030','#ffb02e','#54ff9a'))];box((.06,-.61,.96),(.56,.04,.14),mat('#2fe6e0','emit',s=2.5),.02,par=s.b)
    box((.52,-.55,1.62),(.52,.05,.17),m('#d8a03c','gold'),.03,par=s.b);text('REED',(.52,-.585,1.62),.14,m('#2a1a14'),(pi/2,0,0),s.b,.004);box((0,0,.16),(1.96,1.04,.20),K,.05,par=s.b);box((0,-.54,.16),(.34,.07,.26),m('#d8a03c','gold'),.04,par=s.b)
    for q in(-1,1):box((q*.70,0,1.86),(.40,1.02,.14),O,.05,par=s.b)
    for a,f in s.arm:tor((0,0,-.62),.33,.05,O,par=a);tor((0,0,-.62),.30,.06,K,par=f)
    for l in s.leg:tor((0,0,-1.1),.42,.05,O,par=l)
    tor((0,0,1.98),.84,.13,O,par=s.b);H=m('#4a2414','hair');r=random.Random(3);sph((0,.05,1.24),(.72,.68,.38),H,par=s.h,sub=4)
    for i in range(11):
        x=-.62+i*.124;k=1-abs(x)/.9;tube([(x,-.50,1.30+.06*k),(x*1.04-.02,-.68,1.50+.10*k),(x*1.05-.05,-.40,1.72+.12*k),(x*1.0-.04,.15,1.66+.10*k),(x*.95,.62,1.25)],[.09,.135,.14,.13,.02],H,s.h,10,6)
    for q in(-1,1):
        for i in range(5):y=-.36+i*.2;tube([(q*.56,y,1.48),(q*.70,y+.05,1.32),(q*.70,y+.12,1.14)],[.11,.11,.02],H,s.h,6,5)
    for q in(-1,1):box((q*.665,-.10,.92),(.06,.34,.62),H,.025,par=s.h)
    stash(s,'#4a2414')
    if hel:[cyl((q*1.08,.02,.9),.26,.22,.22,O,(0,q*pi/2,0),s.h,32,.06) for q in(-1,1)];cyl((-.95,.3,2.0),.025,.02,1.0,K,(0,-.25,0),s.h,8,0);sph((-1.07,.3,2.5),.08,mat('#ff4030','emit',s=8),par=s.h,sub=2)
    return s
def mayor():
    s=Base((0,0,0),0,face2('/home/claude/bl/t0.png',hair='#d8d4cc'),'#8a5636','#27355c','#1d2440','#15151c',sole='#d8a03c',wt=1.26);m=s.m;Gd=m('#d8a03c','gold');box((0,-.48,.95),(1.5,.24,1.3),m('#27355c'),.12,par=s.b,seg=5)
    [cyl((q*.30,-.62,.55+i*.36),.07,.07,.06,Gd,(pi/2,0,0),s.b,16,.02) for q in(-1,1) for i in range(4)];tube([(-.95,-.50,1.86),(-.2,-.72,1.1),(.95,-.60,.28)],[.13,.14,.13],m('#d8482f','fabric'),s.b);sph((.62,-.68,.52),(.20,.08,.20),Gd,par=s.b)
    for q in(-1,1):box((q*.98,0,1.90),(.62,.9,.12),Gd,.05,par=s.b);[tube([(q*(1.0+.08*k),-.35+k*.17,1.88),(q*(1.16+.06*k),-.36+k*.17,1.66)],[.05,.03],Gd,s.b,4,4) for k in range(5)]
    for a,f in s.arm:[tor((0,0,-.55-k*.10),.32,.035,Gd,par=f) for k in range(2)]
    B=m('#e8e4da','hair');sph((0,-.34,.26),(.62,.42,.44),B,par=s.h,sub=4);[tube([(x,-.50,.40),(x*1.05,-.70,.10),(x*.7,-.62,-.28+.3*abs(x))],[.17,.19,.02],B,s.h,8,5) for x in(-.5,-.25,0,.25,.5)];[box((q*.67,-.05,.62),(.10,.5,.8),B,.05,par=s.h) for q in(-1,1)];stash(s,'#e8e4da',.67,.44,.11)
    C=m('#27355c');cyl((0,.02,1.42),.76,.76,.26,C,par=s.h,n=40,b=.05);sph((0,.02,1.64),(1.0,.96,.24),m('#f0ece2'),par=s.h,sub=4);tor((0,.02,1.46),.77,.04,Gd,par=s.h);box((0,-.80,1.36),(1.05,.5,.07),m('#15151c','leather'),.03,(.30,0,0),s.h);sph((0,-.76,1.56),(.16,.07,.18),Gd,par=s.h);return s
def cook():
    s=Base((0,0,0),0,face2('/home/claude/bl/t0.png',hair='#e8e0dc',lash=1),'#e0a888','#a04a78','#3b3f58','#d8482f',wt=1.04);m=s.m;Y=m('#f2c84a');box((0,-.52,.72),(1.25,.12,1.7),Y,.06,par=s.b);box((0,-.60,.40),(.8,.08,.5),m('#e0b030'),.05,par=s.b);box((0,-.10,-.35),(1.9,1.1,.95),m('#a04a78'),.18,par=s.b,seg=5);box((0,-.66,-.30),(1.3,.08,.9),Y,.05,par=s.b);[tube([(q*.5,-.52,1.5),(q*.55,-.40,1.95),(q*.4,.3,2.0)],[.07]*3,Y,s.b) for q in(-1,1)]
    H=m('#e4dcd8','hair');sph((0,.08,1.16),(.78,.72,.48),H,par=s.h,sub=4);sph((0,.30,1.80),(.42,.40,.36),H,par=s.h,sub=4);[tube([(q*.05,-.48,1.60),(q*.45,-.60,1.42),(q*.72,-.35,1.10),(q*.75,.1,.7)],[.13,.16,.15,.06],H,s.h) for q in(-1,1)];tube([(-.4,.3,1.95),(.45,.3,1.72)],[.03,.03],m('#d8482f','paint'),s.h)
    [tor((q*.235,-.66,.86),.20,.03,m('#2fa0a8','paint'),(pi/2,0,0),s.h) for q in(-1,1)];return s
def mech():
    s=Base((0,0,0),0,face2('/home/claude/bl/t0.png',hair='#1c1412'),'#c98a5e','#c8402a','#3f5a80','#4a3222',wt=1.18);m=s.m;D=m('#3f5a80');box((0,-.50,.60),(1.35,.12,1.2),D,.06,par=s.b);box((0,-.02,.10),(2.04,1.08,.4),D,.10,par=s.b);[tube([(q*.55,-.55,1.15),(q*.62,-.42,1.95),(q*.5,.45,1.9)],[.10]*3,D,s.b) for q in(-1,1)];[cyl((q*.55,-.60,1.12),.08,.08,.05,m('#d8a03c','gold'),(pi/2,0,0),s.b,14,.01) for q in(-1,1)];box((0,-.58,.75),(.6,.06,.42),m('#35496a'),.04,par=s.b);cyl((.12,-.64,1.02),.04,.04,.5,St(),par=s.b)
    B=m('#1c1412','hair');sph((0,-.28,.30),(.70,.46,.46),B,par=s.h,sub=4);[box((q*.67,.0,.62),(.10,.6,.8),B,.05,par=s.h) for q in(-1,1)];stash(s,'#1c1412',.67,.40,.10);sph((0,.06,1.22),(.80,.76,.62),m('#f2b21c'),par=s.h,sub=4);tor((0,.05,1.20),.74,.14,m('#d89a12'),par=s.h);sph((0,.06,1.88),(.2,.2,.2),m('#f4efe4'),par=s.h);return s
def ship():
    g=E((0,0,0));d=E((0,-4.45,.9),(0,0,0),g);W=mat('#e9e4d8','paint',var=0);O=mat('#d8602a','paint',var=0);D=mat('#23262e','paint',var=0);S_=mat('#8a8f98','paint',var=0)
    pr=[(4.6,0),(5.0,.5),(5.0,1.4),(4.75,3.2),(4.3,5.4),(3.7,7.4),(2.9,9.2),(1.9,10.6),(1.2,11.2)];n=64;v=[];f=[];
    P=[]
    for i in range(len(pr)-1):
        for k in range(3):u=k/3;P.append((pr[i][0]*(1-u)+pr[i+1][0]*u,pr[i][1]*(1-u)+pr[i+1][1]*u))
    P.append(pr[-1])
    for a,z in P:v+=[(a*sin(q*2*pi/n),-a*cos(q*2*pi/n),z) for q in range(n)]
    hole=lambda q,z:(q<5 or q>=n-5) and .8<z<7.1
    f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(P)-1) for i in range(n) if not hole(i,(P[j][1]+P[j+1][1])/2)];ob(mesh('sh',v,f),W,par=g)
    lathe([(5.04,.5),(5.10,.6),(5.10,1.3),(5.04,1.4)],O,par=g) if 0 else None
    lathe([(3.05,8.9),(3.12,9.0),(2.55,9.95),(2.42,9.95)],O,par=g);lathe([(1.25,11.1),(1.3,11.5),(.9,12.2),(.2,12.6),(0,12.6)],O,par=g);cyl((0,0,13.6),.05,.03,2.2,D,par=g,n=8,b=0);sph((0,0,14.8),.2,mat('#ff4030','emit',s=8),par=g)
    lathe([(4.6,0),(4.0,-.5),(2.4,-.6),(0,-.6)],D,par=g);[cyl((2.2*cos(a),2.2*sin(a),-1.0),.7,1.05,1.0,S_,(pi,0,0),g,24) for a in(.78,2.35,3.93,5.5)];[cyl((2.2*cos(a),2.2*sin(a),-1.45),.85,.85,.08,mat('#7ae0ff','emit',s=6),par=g,n=20) for a in(.78,2.35,3.93,5.5)]
    for a in(.6,2.54,3.74,5.68):tube([(4.4*cos(a),4.4*sin(a),1.2),(6.2*cos(a),6.2*sin(a),-.4),(6.8*cos(a),6.8*sin(a),-2.4)],[.22,.18,.18],S_,g);cyl((6.8*cos(a),6.8*sin(a),-2.5),.8,.9,.3,D,par=g,n=20)
    for a in(1.2,1.94,-1.2,-1.94,pi):
        x,y=4.42*sin(a),-4.42*cos(a);tor((x,y,5.0),.85,.16,O,(pi/2-.18,0,a),g);cyl((x*.985,y*.985,5.0),.82,.82,.1,mat('#ffcf8a','emit',s=2.5),(pi/2-.18,0,a),g,24)
    # frame of the hatch, inside
    for e in(-1,1):tube([(e*2.28,-4.42,.8),(e*2.22,-4.1,4),(e*2.0,-3.5,6.9)],[.18]*3,O,g)
    tube([(-2.0,-3.5,7.0),(0,-3.85,7.2),(2.0,-3.5,7.0)],[.18]*3,O,g);box((0,-1.2,.7),(5.2,5.6,.2),S_,.05,par=g);box((0,1.6,4),(6,.2,6.6),mat('#9fe8ff','emit',s=1.8),.1,par=g);[box((e*2.5,-1.2,4),(.2,5.2,6.4),S_,.05,par=g) for e in(-1,1)]
    # door, hinge at the bottom
    dv=[];N=10
    for j in range(N+1):
        z=.05+6.2*j/N;zz=z+.9
        a=next(p0[0]+(p1[0]-p0[0])*(zz-p0[1])/(p1[1]-p0[1]) for p0,p1 in zip(pr,pr[1:]) if p0[1]<=zz<=p1[1])
        for i in range(11):q=(-5+i)*2*pi/n;dv.append((a*sin(q),-a*cos(q)+4.45,z))
    df=[(j*11+i,j*11+i+1,(j+1)*11+i+1,(j+1)*11+i) for j in range(N) for i in range(10)];o=ob(mesh('do',dv,df),W,par=d);so=o.modifiers.new('s','SOLIDIFY');so.thickness=.22;so.offset=-1
    text('REED 01',(0,-.62,2.2),.70,D,(pi/2-.1,0,0),d,.03);tor((0,-.28,4.2),.62,.12,O,(pi/2-.18,0,0),d);cyl((0,-.20,4.2),.6,.6,.12,mat('#ffcf8a','emit',s=2.5),(pi/2-.18,0,0),d,24)
    return dict(g=g,d=d,_pr={'g':None,'d':'g'})
def faces(pre,which,**KW):
    O='/home/claude/fast/face_'+pre+'_'
    Q=dict(calm={},blink=dict(eye='closed'),happy=dict(eye='closed',mouth='smile'),smile=dict(mouth='smile'),stare=dict(eye='wide',mouth='smile',brow=0),flat=dict(eye='wide',mouth='flat'),wide=dict(eye='wide',mouth='flat',brow=-.5),angry=dict(eye='half',mouth='flat',brow=.8),nomouth=dict(eye='wide',mouth='none'))
    for n in which:
        if n in Q:q=dict(mouth='flat',**KW);q.update(Q[n]);face2(O+n+'.png',**q);continue
        w,h=dict(open=(8,9),shout=(12,17),laugh=(13,13),grin=(17,7),eat=(9,8))[n];tee=n=='grin'
        face2(O+n+'.png',eye='closed' if n=='laugh' else 'wide',mouth='none',brow={'open':-.2,'shout':-.7,'laugh':-.2,'grin':-.1,'eat':0}[n],**KW);im=Image.open(O+n+'.png').resize((2048,2048),Image.LANCZOS);d=ImageDraw.Draw(im);u=20.48;Y=70;P=[((50+w*cos(a))*u,(Y+(h*sin(a) if sin(a)>0 else h*(.05 if n in('laugh','grin') else .22)*sin(a)))*u) for a in[2*pi*i/80 for i in range(80)]];mk=Image.new('L',im.size,0);ImageDraw.Draw(mk).polygon(P,fill=255);ly=Image.new('RGBA',im.size,(46,12,16,255));q=ImageDraw.Draw(ly)
        if tee:q.rectangle((0,(Y-2)*u,2048,(Y+h)*u),fill=(250,247,240,255));[q.line(((50+x)*u,60*u,(50+x)*u,80*u),fill=(46,12,16,255),width=10) for x in range(-16,17,4)]
        else:q.ellipse(((50-w*.7)*u,(Y+h*.45)*u,(50+w*.7)*u,(Y+h*1.6)*u),fill=(210,80,86,255));q.rectangle(((50-w)*u,(Y-h*.3)*u,(50+w)*u,(Y+h*.20)*u),fill=(250,247,240,255))
        im.paste(ly,(0,0),mk);d=ImageDraw.Draw(im);d.line(P+[P[0]],fill=(26,16,18,255),width=30,joint='curve');im.resize((1024,1024),Image.LANCZOS).save(O+n+'.png')
C=['calm','happy','smile','wide','shout','laugh','open','angry']
if __name__=='__main__':
    faces('dad',['stare','flat','nomouth','grin','eat','open','smile'],hair='#4a2414')
    for n,f,kw in[q for q in(('dad',lambda:dad(0),0),('dadh',lambda:dad(1),0),('mayor',mayor,dict(hair='#d8d4cc')),('cook',cook,dict(hair='#cfc6c0',lash=1)),('mech',mech,dict(hair='#1c1412')),('hoodie',lambda:hoodie((0,0,0),0),dict(hair='#15100f')),('pilot',lambda:pilot((0,0,0),0),dict(hair='#b98a3c',frk=1)),('braids',lambda:braids((0,0,0),0),dict(hair='#16100f',lash=1)),('ship',ship,0)) if not ONLY or q[0] in ONLY]:
        reset();exp_hero(f(),n);kw and faces(n,C,**kw);print(n,'ok',flush=True)
