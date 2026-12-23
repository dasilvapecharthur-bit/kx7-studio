import sys;_n=int(sys.argv[1]) if len(sys.argv)>1 else 32;sys.argv=['x']
_z=open("/home/claude/bl/city6.py").read();_h=_z[:_z.index("import numpy as np\ndef chunk")].replace("dict(b=9,t=9,l=9,p=22).get(c[0],3.6)",".62").replace("if ps:night()","if ps:night();c.samples=1");exec(_h);import numpy as np
chunk=lambda P:'ra' if P[:,0].mean()<700 else 'rb'
WD=lambda c='#7a4e2c':mat(c,'wood',var=0);ST=lambda c='#a89a86':mat(c,'stone',var=0);PT=lambda c:mat(c,'paint',var=0);FB=lambda c:mat(c,'fabric',var=0);PL=lambda c:mat(c,'plaster',var=0);EM=lambda c,s:mat(c,'emit',s=s)
def shell(g,wall,wains,floorc,tile=False):
    r=random.Random(4)
    if tile:
        for i in range(15):
            for j in range(12):box((-9+.6+i*1.28,-8.4+j*1.28,-.1),(1.22,1.22,.2),ST(floorc[(i+j)%2]),.04,par=g)
    else:
        for i in range(15):
            for j in range(3):box((-9+.6+i*1.28,-6.4+j*5.2+(i%3)*.9,-.1),(1.24,5.16,.2),WD(floorc[r.randrange(len(floorc))]),.03,par=g)
    box((0,6.6,5.5),(19,.4,11.4),PL(wall),.02,par=g)
    for e in(-1,1):box((e*9.3,-1.2,5.5),(.4,16,11.4),PL(wall),.02,par=g)
    for i in range(16):box((-8.8+i*1.17,6.33,1.5),(1.08,.16,3.0),WD(wains),.03,par=g)
    box((0,6.26,3.08),(18.6,.3,.22),WD('#5a3420'),.04,par=g)
    for e in(-1,1):[box((e*9.03,5.4-i*1.17,1.5),(.16,1.08,3.0),WD(wains),.03,par=g) for i in range(12)];box((e*8.98,-1.2,3.08),(.3,15,.22),WD('#5a3420'),.04,par=g)
    for x in(-9.0,-4.5,4.5,9.0):box((x,6.28,5.5),(.55,.35,11),WD('#4a2c1a'),.05,par=g)
    box((0,-1.2,11.2),(19,16,.3),PL('#d8c4a0'),.02,par=g)
    for i in range(5):box((-7.6+i*3.8,-1.2,10.75),(.7,15.6,.75),WD('#4a2c1a'),.07,par=g)
    box((0,5.6,10.2),(18.6,.6,.6),WD('#4a2c1a'),.07,par=g)
def loaf(p,s,g,k=0):
    c=['#c87a34','#b86a2a','#d89448'][k%3]
    if k%3==0:sph(p,(.62*s,.34*s,.30*s),mat(c,'leather',var=0),par=g);[box((p[0]-.25*s+i*.25*s,p[1]-.02,p[2]+.27*s),(.05*s,.34*s,.05),PT('#f0d8a8'),.01,(0,0,.5),g) for i in range(3)]
    elif k%3==1:sph(p,(.40*s,.40*s,.32*s),mat(c,'leather',var=0),par=g)
    else:tor(p,.28*s,.13*s,mat(c,'leather',var=0),par=g)
def windowr(g,x,z,w=3.4,h=3.8,cur='#c84a3a'):
    box((x,6.36,z),(w,.1,h),EM('#cfe6ff',1.5),.01,par=g);[box((x+q*w/2,6.2,z),(.28,.4,h+.3),WD('#6a4024'),.05,par=g) for q in(-1,0,1)];[box((x,6.2,z+q*h/2),(w+.4,.4,.28),WD('#6a4024'),.05,par=g) for q in(-1,0,1)];box((x,5.9,z-h/2-.12),(w+.9,.9,.18),WD('#7a4e2c'),.05,par=g)
    for q in(-1,1):
        for k in range(5):tube([(x+q*(w/2+.35-k*.17),5.95+.08*(k%2),z+h/2+.35),(x+q*(w/2+.30-k*.13),5.92+.08*(k%2),z+.2),(x+q*(w/2+.45-k*.05),5.95,z-h/2-.1)],[.12,.11,.13],FB(cur),g)
    cyl((x,5.95,z+h/2+.42),.06,.06,w+1.6,WD('#4a2c1a'),(0,pi/2,0),g,10)
def pot(g,p,s,c,leaf='#4a8a3a'):
    cyl((p[0],p[1],p[2]+.22*s),.30*s,.24*s,.44*s,PT(c),(pi,0,0),g,18);r=random.Random(int(p[0]*31))
    for i in range(10):a=i*.63;tube([(p[0],p[1],p[2]+.4*s),(p[0]+cos(a)*.25*s,p[1]+sin(a)*.25*s,p[2]+(.9+.3*r.random())*s),(p[0]+cos(a)*.6*s,p[1]+sin(a)*.5*s,p[2]+(.7+.5*r.random())*s)],[.05*s,.09*s,.02*s],FB(leaf),g)
def arch(g,x,y,w,h,z0=0,d=1.0,c=('#b8644a','#a85640','#c87458'),glow=3.):
    n=11
    for k in range(n):a=pi*k/(n-1);box((x+cos(a)*(w/2+.3),y-.1,z0+h+sin(a)*(w/2+.3)),(.62,d,.55),ST(c[k%3]),.06,(0,-a+pi/2+pi/2,0),g)
    for q in(-1,1):[box((x+q*(w/2+.3),y-.1,z0+.3+k*.6),(.60,d,.56),ST(c[(k+q)%3]),.06,par=g) for k in range(int(h/.6))]
    box((x,y+.35,z0+h*.5+.2),(w,.1,h+w*.8),ST('#2a1812'),.01,par=g)
def fire(g,x,y,z,s=1.,k=12):
    for q in(-1,0,1):cyl((x+q*.35*s,y-.1,z+.18*s),.16*s,.16*s,1.5*s,WD('#4a2a18'),(0,pi/2,q*.5),g,10)
    for i in range(7):q=(i-3)/3;hh=(1.5-.9*abs(q)+.25*(i%2))*s;lathe([(.22*s,0),(.26*s,.28*hh),(.13*s,.7*hh),(0,hh)],EM(['#ff7a1a','#ffb030','#ff5a10'][i%3],k),(x+q*.72*s,y-.2+.12*(i%2),z+.22*s),par=g,n=12)
def candle(g,p,s=1):cyl((p[0],p[1],p[2]+.3*s),.11*s,.12*s,.6*s,PT('#f4ead4'),par=g,n=12);sph((p[0],p[1],p[2]+.76*s),(.07*s,.07*s,.15*s),EM('#ffc050',22),par=g,sub=1)
def bakery():
    g=E((500,0,0));shell(g,'#e8c08a','#4a7a72',('#b87a52','#e0c8a0'),True);r=random.Random(7)
    # the oven
    for j in range(9):
        for i in range(8):box((-3.0+i*.86+(j%2)*.3-.2,5.75,.35+j*.7),(.82,1.4,.64),ST(['#b8644a','#a85640','#c87458','#9a4c38'][r.randrange(4)]),.05,par=g) if not(-1.7<-3.0+i*.86+(j%2)*.3-.2<1.75 and .9<.35+j*.7<4.4) else None
    for k in range(6):box((0,5.75,6.6+k*.7),(4.6-.42*k,1.4-.05*k,.66),ST(['#b8644a','#a85640','#c87458'][k%3]),.05,par=g)
    arch(g,0,5.2,2.9,2.4,.9,1.0,('#8a7a6a','#a09080','#94846f'));fire(g,0,5.5,1.2,1.15,14);box((0,4.8,.85),(4.6,1.5,.28),ST('#a09080'),.06,par=g);[loaf((-1.4+i*1.4,4.5,1.2),.9,g,i) for i in range(3)]
    # shelves of bread
    for e in(-1,1):
        for z in(3.7,5.4,7.1):
            box((e*6.6,5.7,z),(4.0,1.1,.16),WD('#7a4e2c'),.04,par=g);[box((e*6.6+q*1.7,5.9,z-.35),(.16,.7,.6),WD('#5a3420'),.03,par=g) for q in(-1,1)]
            for i in range(4):loaf((e*6.6-1.5+i*1.0,5.6,z+.36),.92,g,i+int(z)) if (i+int(z))%4!=3 else cyl((e*6.6-1.5+i,5.6,z+.45),.34,.28,.7,PT(['#4a8a9a','#c84a3a','#e8dcc0'][i%3]),par=g,n=16)
    # counter with dough, side tables
    for e in(-1,1):
        box((e*6.9,1.6,2.3),(3.6,5.4,.3),WD('#a8743e'),.08,par=g);[box((e*6.9+a*1.5,1.6+b*2.3,1.1),(.36,.36,2.2),WD('#6a4024'),.05,par=g) for a in(-1,1) for b in(-1,1)]
        for i in range(4):sph((e*6.9-.8+(i%2)*1.5,-.2+i*1.1,2.66),(.42,.42,.26),FB('#f4e4c4'),par=g)
        cyl((e*6.6,3.6,2.95),.6,.45,.8,PT('#e8dcc0'),(pi,0,0),g,20);cyl((e*6.9+.4*e,-.6,2.6),.13,.13,1.6,WD('#c89a5e'),(pi/2,0,.7),g,12)
    for x,y,s in((-8.0,-2.8,1.),(-6.9,-3.4,.85),(8.1,-2.6,1.05)):sph((x,y,.95*s),(.85*s,.75*s,1.0*s),FB('#e8dcc0'),par=g);tor((x,y,1.75*s),.28*s,.09*s,FB('#a8743e'),par=g);sph((x,y,2.0*s),(.42*s,.38*s,.26*s),FB('#f4ecd8'),par=g)
    # hanging
    for i in range(9):
        x=-7.4+i*1.85;tube([(x,3.8,10.4),(x,3.8,8.6)],[.03,.03],WD('#4a2c1a'),g,2)
        if i%3==0:cyl((x,3.8,8.2),.62,.55,.26,mat('#b86a3a','gold',var=0),(pi/2,0,0),g,20);tube([(x,3.8,8.7),(x,3.75,9.3)],[.06,.06],mat('#4a4038','metal',var=0),g,2)
        elif i%3==1:[sph((x+.18*cos(k*2.4),3.8+.16*sin(k*2.4),8.7-k*.16),(.17,.17,.17),PT('#f0e4d0'),par=g,sub=2) for k in range(9)]
        else:[tube([(x,3.8,8.7),(x+.35*cos(k),3.8+.3*sin(k),8.1),(x+.5*cos(k),3.8+.4*sin(k),7.6)],[.06,.10,.02],FB('#6a8a4a'),g) for k in range(6)]
    for x in(-3.3,3.3):cyl((x,3.6,7.6),.03,.03,3.,mat('#4a4038','metal',var=0),par=g,n=6);sph((x,3.6,6.0),(.32,.32,.40),EM('#ffc25a',26),par=g,sub=2);tor((x,3.6,6.4),.34,.06,mat('#4a4038','metal',var=0),par=g)
    text('BREAD',(0,5.02,6.1),.95,mat('#f2c84a','gold',var=0),(pi/2,0,0),g,.05)
def cottage():
    g=E((900,0,0));shell(g,'#c8b48c','#8a4a34',('#9a6a3c','#8a5a30','#a87848'));r=random.Random(9)
    # stone fireplace
    for j in range(8):
        for i in range(7):
            x=-2.7+i*.9+(j%2)*.2;z=.4+j*.72
            if not(-1.6<x<1.65 and z<3.4):box((x,5.75,z),(.84,1.3,.66),ST(['#a89a86','#8a7f6e','#b8aa94','#7a7064'][r.randrange(4)]),.12,par=g)
    for k in range(7):box((0,5.85,6.5+k*.72),(4.4-.12*k,1.1,.68),ST(['#a89a86','#8a7f6e','#b8aa94'][k%3]),.10,par=g)
    box((0,5.0,6.0),(6.6,1.4,.34),WD('#5a3420'),.07,par=g);arch(g,0,5.15,2.7,1.7,.1,.8,('#8a7f6e','#a89a86','#968a78'));fire(g,0,5.45,.1,1.15,16)
    for x in(-2.6,-1.9,2.5):candle(g,(x,4.8,6.17),1.1)
    sph((0,4.9,6.75),(.9,.62,.55),mat('#7a8a4a','paint',var=0),par=g);sph((.0,4.7,6.55),(1.0,.7,.25),mat('#c8a45a','paint',var=0),par=g);sph((.95,4.6,6.75),(.26,.24,.24),mat('#8aa05a','paint',var=0),par=g)
    cyl((-.95+2.3,4.9,6.6),.32,.26,.8,PT('#3a6a9a'),(pi,0,0),g,16);[tube([(1.35,4.9,6.9),(1.35+.3*cos(k),4.8+.2*sin(k),7.6),(1.35+.6*cos(k),4.7,7.9)],[.03,.03,.02],FB('#4a8a3a'),g) for k in range(6)];[sph((1.35+.6*cos(k),4.68,7.95),(.17,.12,.17),FB(['#e85a4a','#f2c84a','#f4a0b8'][k%3]),par=g,sub=2) for k in range(6)]
    windowr(g,-6.3,6.2,3.2,3.6,'#3a7a6a');pot(g,(-7.0,5.8,4.35),1.,'#c8603a');pot(g,(-5.6,5.8,4.35),.8,'#e8c04a','#6a9a3a')
    # book case
    box((6.6,5.7,4.3),(3.9,1.2,8.2),WD('#5a3420'),.06,par=g)
    for z in(1.0,2.7,4.4,6.1,7.6):
        box((6.6,5.05,z-.5),(3.6,.3,.16),WD('#8a5a30'),.03,par=g);x=5.0
        while x<8.1:w=r.uniform(.16,.34);h=r.uniform(.8,1.25);box((x+w/2,5.02,z-.42+h/2),(w*.92,.42,h),FB(r.choice(['#a8302c','#2f5a7a','#4a7a4a','#c8903a','#6a3a6a','#e0d0b0'])),.03,(0,r.uniform(-.05,.05),0),g);x+=w
    # rugs, armchair, table
    for k,c in enumerate(('#a83a34','#e8d8b0','#2f6a6a','#d8a03c')):cyl((0,-1.4,.02+k*.012),5.4-1.1*k,5.4-1.1*k,.04,FB(c),par=g,n=48)
    a=E((-6.6,1.4,0),(0,0,.7),g);C=FB('#3f7a5a');box((0,0,1.1),(2.7,2.4,1.1),C,.35,par=a);box((0,1.1,2.7),(2.7,.7,3.4),C,.32,(-.12,0,0),a);[box((q*1.35,-.1,1.8),(.6,2.3,1.5),C,.28,par=a) for q in(-1,1)];box((0,-.2,1.85),(1.9,1.8,.45),FB('#d8a83c'),.2,par=a);[cyl((q*1.1,w*.9,.25),.14,.10,.5,WD('#4a2c1a'),(pi,0,0),a,10) for q in(-1,1) for w in(-1,1)]
    cyl((7.0,.6,2.3),1.35,1.35,.2,WD('#a8743e'),par=g,n=30);cyl((7.0,.6,1.1),.2,.32,2.2,WD('#6a4024'),(pi,0,0),g,14);cyl((6.7,.4,2.75),.36,.30,.7,PT('#c84a3a'),(pi,0,0),g,18);cyl((7.6,.9,2.6),.24,.20,.42,PT('#e8dcc0'),(pi,0,0),g,16);candle(g,(7.2,-.2,2.4),1.2);loaf((7.5,.2,2.62),.6,g,1)
    # portraits with tortoises, clock
    for x,z,s in((-3.7,8.5,1.),(3.55,8.0,.9),(-8.2,8.9,.7)):
        box((x,6.2,z),(1.6*s,.18,1.9*s),mat('#d8a03c','gold',var=0),.06,par=g);box((x,6.09,z),(1.25*s,.06,1.55*s),FB('#2f4a5a'),.01,par=g);sph((x,6.04,z-.25*s),(.42*s,.05,.30*s),PT('#8a6a3a'),par=g,sub=2);sph((x+.1*s,6.02,z+.22*s),(.20*s,.05,.20*s),PT('#8a9a5a'),par=g,sub=2)
    # wooden post where Pip is measured
    box((3.1,-1.2,3.0),(.5,.5,6.0),WD('#8a5a30'),.05,par=g) if 0 else None
    [tube([(-8.7+i*3.5,3.5,10.3),(-7+i*3.5,3.5,9.6),(-5.2+i*3.5,3.5,10.3)],[.04]*3,WD('#4a2c1a'),g) for i in range(5)]
    for i in range(14):x=-8+i*1.2;sph((x,3.5,9.75+.35*abs(sin(i*.9))),(.13,.13,.16),EM(['#ffc25a','#ffa040'][i%2],16),par=g,sub=1)
def build():
    reset();R.seed(4);bakery();cottage()
    s=bpy.context.scene;w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.9,.75,.6,1);w.node_tree.nodes['Background'].inputs[1].default_value=.28
    for x,c in((500,'#ffd6a0'),(900,'#ffca90')):area((x-5,-13,12),(x,0,2.5),4,2600,c);area((x+7,-9,9),(x,2,4),5,700,'#a8c0ff')
    area((900-6.3,5.6,6.6),(900-3,-2,.5),2.6,420,'#cfe4ff')
def night():pass
if __name__=='__main__':
    import os;os.makedirs('/home/claude/fast/s7i',exist_ok=True);go(build,'/home/claude/fast/s7i',night,_n)
