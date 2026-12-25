# the inside of the house : a mouth that looks like a home. room centre (500,0), door at the front (-y), 24 wide, 20 deep, 12.6 high
ROOML=[((499,1.2,8.2),1900,'#ffd9a8',.6),((508.4,5.6,2.6),1300,'#ff9a50',.6),((492,-5,6.5),700,'#ffd0a0',.8),((507,-6,6.5),600,'#ffd0a0',.8),((489.8,2,7.5),500,'#8ac0ff',1.2)]
def room():
    X0=500;A=Acc((0,0));A.at((X0,0,0));r=random.Random(4);S=SNW();W,D,HH=24.,20.,12.6;x1,y1=W/2,D/2
    wal=PT('#3f7d78');wal2=PT('#5a9488');dark=WD('#5a3626');mid=WD('#8a5836');light=WD('#a8784a')
    # floor : wide boards, warm between them
    n=20
    for i in range(n):
        x=-x1+(i+.5)*W/n;y=-y1
        while y<y1-.01:l=min(r.uniform(4,8),y1-y);A.box(WD(['#a87648','#94643a','#b4824e','#9e6c40'][r.randrange(4)]),(x,y+l/2,-.10),(W/n-.07,l-.07,.2),'ZxXyY');y+=l
    A.box(EM('#ff4a1a',.9),(0,0,-.24),(W,D,.05),'Z')
    # walls, striped paper, wainscot ; the front wall has the door and two windows, the camera may stand outside of it
    def wall(p,rz,L,gaps=()):
        B=Acc((0,0));B.at(p,rz);m=int(L/.8)
        for i in range(m):
            x=-L/2+(i+.5)*L/m;segs=[(3.4,HH)]
            for g0,g1,a,b in gaps:
                if g0<x<g1:segs=[(u,v) for u,v in((3.4,a),(b,HH)) if v-u>.05];
            for u,v in segs:B.box([wal,wal2][i%2],(x,.1,(u+v)/2),(L/m+.01,.2,v-u),'y')
            if not any(g0<x<g1 and a<3.4 for g0,g1,a,b in gaps):B.box(mid if i%2 else WD('#7e4e2e'),(x,.02,1.65),(L/m-.05,.3,3.3),'yxXZ')
        zz=[(-L/2,L/2)]
        for g0,g1,a,b in gaps:
            if a<3.4:zz=[(-L/2,g0-.2),(g1+.2,L/2)]
        [B.box(dark,((u+v)/2,-.12,3.45),(v-u,.5,.28),'yZz') for u,v in zz];[B.box(dark,((u+v)/2,-.10,.22),(v-u,.42,.44),'yZ') for u,v in zz]
        B.flush()
    wall((X0,y1,0),0,W);wall((X0-x1,0,0),pi/2,D,((-2.0,2.0,4.6,9.2),));wall((X0+x1,0,0),-pi/2,D);wall((X0,-y1,0),pi,W,((-2.1,2.1,0,7.1),(-8.6,-5.0,4.6,9.0),(5.0,8.6,4.6,9.0)))
    # ribs : curved beams, they look like the inside of a chest
    for i in range(6):
        y=-y1+1.4+i*(D-2.8)/5;P=[(X0-x1+.35,y,0),(X0-x1+.45,y,5),(X0-x1+1.2,y,9.2),(X0-x1+4.2,y,11.7),(X0-4,y,12.35),(X0,y,12.45),(X0+4,y,12.35),(X0+x1-4.2,y,11.7),(X0+x1-1.2,y,9.2),(X0+x1-.45,y,5),(X0+x1-.35,y,0)];tube(P,[.42,.46,.50,.50,.46,.50,.46,.50,.50,.46,.42],dark,None,5,6)
    tube([(X0,-y1,12.3),(X0,0,12.4),(X0,y1,12.3)],[.6,.6,.6],dark,None,8,6)
    for i in range(24):A.box(WD(['#a87a54','#9a6e4a'][i%2]),(-x1+(i+.5)*W/24,0,HH+.02),(W/24+.01,D,.2),'z')
    # door frame, stone sill
    for q in(-1,1):A.box(dark,(q*2.2,-y1+.15,3.6),(.5,.7,7.2),'xXyYZ')
    A.box(dark,(0,-y1+.15,7.25),(5.0,.8,.55))
    # frames of the windows
    def win(p,rz,w=3.6,h=4.4):
        B=Acc((0,0));B.at(p,rz);[B.box(light,(q*w/2,-.05,0),(.4,.7,h+.4),'xXyY') for q in(-1,1)];[B.box(light,(0,-.05,q*h/2),(w+.6,.7,.4),'yYzZ') for q in(-1,1)];B.box(light,(0,-.02,0),(.2,.3,h),'xXyY');B.box(light,(0,-.02,.1),(w,.3,.2),'yYzZ');B.box(light,(0,-.35,-h/2-.1),(w+1.2,1.2,.24));B.flush()
    win((X0-x1,0,6.9),pi/2);win((X0-6.8,-y1,6.8),pi);win((X0+6.8,-y1,6.8),pi)
    # hearth in the right corner of the back
    st=[SN(c) for c in('#7a6a64','#6a5a56','#8a7a72')];hx=8.4
    for q in(-1,1):[A.box(st[(k+q)%3],(hx+q*2.1,8.9,.45+k*.75),(1.1,2.0,.70)) for k in range(6)]
    [A.box(st[k%3],(hx-2.1+k*.84,8.9,4.85),(.8,2.0,.8)) for k in range(6)];A.box(dark,(hx,8.6,5.5),(6.0,2.6,.4));[A.box(st[(k+j)%3],(hx-1.4+j*.95+.3*(k%2),9.3,6.1+k*.75),(.9,1.4,.7)) for k in range(8) for j in range(4)];A.box(mat('#120a08','stone',var=0),(hx,9.7,2.2),(4,.1,4.4),'y')
    for i in range(5):A.box(WD('#3a2218'),(hx-1.0+i*.5,8.9,.35),(.36,1.6,.36))
    # table
    tx,ty=-1.0,1.2;[A.box(WD(['#9a6a40','#8a5c36','#a4744a'][i%3]),(tx,ty-1.6+i*.8,3.5),(7.6,.77,.3)) for i in range(5)];[A.box(dark,(tx+a*3.3,ty+b*1.5,1.7),(.46,.46,3.4),'xXyY') for a in(-1,1) for b in(-1,1)];[A.box(dark,(tx,ty+b*1.5,2.9),(6.4,.2,.6),'yYz') for b in(-1,1)]
    A.box(FB('#c8a050'),(tx,ty,3.67),(2.2,4.3,.05),'xXyYZ')
    # rug, shelf, pictures, clock, chest
    n=40
    for R0,c,z in((4.6,'#a83a34',.03),(3.9,'#e8c890',.05),(3.5,'#2f6a72',.07),(2.0,'#e8c890',.09),(1.6,'#a83a34',.11)):A.cyl(FB(c),(tx,ty-.2,z-.02),R0,.03,n)
    for z in(5.4,7.4):A.box(mid,(-6.5,9.4,z),(8,1.1,.2));[A.cyl(PN(['#c8503a','#e8dcc4','#3a7a8a','#e0a83a','#7a9a5a'][(i*2+int(z))%5]),(-9.8+i*.95,9.4,z+.1),.30,.5+.35*(i%3),12,.24) for i in range(8)]
    for x,z,s,c in((-2.0,8.2,1.1,'#5a7a9a'),(.6,8.8,.8,'#8a5a3a'),(2.8,7.8,1.0,'#4a6a4a')):
        A.box(GD(),(x,9.75,z),(2.2*s,.2,2.7*s),'yxXzZ');A.box(FB(c),(x,9.62,z),(1.8*s,.1,2.3*s),'y');A.box(PT('#e8b890'),(x,9.56,z+.25*s),(.85*s,.1,.85*s),'y');A.box(FB('#2f3a52'),(x,9.56,z-.65*s),(1.3*s,.1,.9*s),'y')
    A.box(mid,(-10.4,-6.6,1.1),(2.4,4.0,2.2));A.box(dark,(-10.4,-6.6,2.35),(2.6,4.2,.35));[A.box(MT('#4a4a54'),(-10.4,-6.6+q*1.2,1.4),(2.5,.24,2.3),'xXyYZ') for q in(-1,1)]
    A.box(mid,(10.6,-2.2,2.4),(2.4,5.2,4.8));[A.box(dark,(9.35,-2.2+q*1.25,z),(.1,2.1,1.9),'x') for q in(-1,1) for z in(1.3,3.5)];A.box(dark,(10.6,-2.2,4.95),(2.8,5.6,.3));[A.cyl(PN(['#e8dcc4','#c8503a','#3a7a8a'][i%3]),(10.6,-4.2+i*.8,5.1),.32,.7+.4*(i%2),12,.22) for i in range(6)]
    for i in range(5):tube([(X0+3.5+i*.55,-1+i*.3,12.2),(X0+3.5+i*.55,-1+i*.3,10.6),(X0+3.6+i*.55,-1.1+i*.3,9.6)],[.04,.12,.03],FB(['#7a8a4a','#c8903a','#a8483a'][i%3]),None,3,5)
    A.flush()
