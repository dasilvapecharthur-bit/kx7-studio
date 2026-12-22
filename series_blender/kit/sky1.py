import sys;sys.path.insert(0,'/home/claude/bl');from sky import *
import sky
reset();sky._c.clear();city()
# landmark : an airliner standing on its tail, turned into a tower, with the great siren on top
jet((3,112,46),(0,0,.35),1.0);[horn((3+sin(a)*5,112-7+abs(a)*1.5,96),a*.6,2.3) for a in(-1.,0.,1.)]
jet((-52,175,34),(0,0,-.2),.8,'#dfe3e6','#1f7a86');crane((-16,74,20),.9,.95);crane((24,96,6),-.7,1.05)
for i in range(16):
    x=R.choice([-1,1])*R.uniform(20,70);y=R.uniform(75,190);
    for lv in range(R.randint(2,6)):container((x+R.uniform(-2,2),y,lv*8.12-22+R.uniform(0,2)),R.choice([0,pi/2,.2]),18.4,CC[(i+lv*2)%9],i*7+lv,face=True)
for i in range(74):
    y=62+(i/74)**1.7*900;x=R.uniform(-1,1)*(60+y*.75);s=R.uniform(.8,1.5)*(1+y/420);cloud((x,y,-44-R.uniform(0,10)+y*.012),s,i,R.uniform(0,6))
for i in range(90):
    a=R.uniform(0,6.28);q=30+R.random()**.7*330;x=q*cos(a);y=25+q*sin(a);cloud((x,y,-50-R.uniform(0,14)),R.uniform(1.0,1.9),i,R.uniform(0,6),.6)
for x,y,z,s in((-120,430,70,1.5),(150,520,120,1.9),(20,700,190,2.1)):cloud((x,y,z),s,int(s*7),.4,.45)
face('/home/claude/bl/k1.png',eye='wide',mouth='open',look=(.5,.45),brow=-.35,iris='#3a6a4a');k=Kid((-1.7,-3.6,0),.14,1.,'/home/claude/bl/k1.png').pose(al=(-.25,.22,-.35),ar=(-.25,-1.9,-.3),ll=.12,lr=-.12,h=(-.10,0,.12),b=(0,.03,.06))
# siren post, foreground
g=E((2.9,-3.2,0),(0,0,-.25));box((0,0,.3),(1.5,1.5,.6),Dk(),.1,par=g);cyl((0,0,3.2),.24,.20,5.8,paint('#e9e2d2'),par=g,n=24);box((0,-.35,3.1),(1.15,.7,1.5),paint('#d8482f'),.14,par=g,seg=4);cyl((0,-.75,3.3),.32,.32,.2,Yl(),(pi/2,0,0),g);cyl((0,-.9,3.3),.24,.24,.16,mat('#ff3020','emit',s=3),(pi/2,0,0),g);text('ALARM',(0,-.73,2.62),.30,paint('#f4efe2'),(pi/2,0,0),g,.02);[horn((e*.25,-.1,6.2+(e>0)*.9),e*.75,.62,g) for e in(-1,1)];sph((0,0,7.9),.34,mat('#ff5a28','emit',s=9),par=g);cyl((0,0,7.5),.4,.4,.2,Dk(),par=g)
for p,s,c in(((5.0,-1.6,.8),1.6,'#1f7a86'),((5.2,.4,.65),1.3,'#e8a321'),((5.0,-1.5,2.15),1.1,'#d8482f')):box(p,(s,s,s),paint(c),.10,(0,0,.2));[box((p[0],p[1],p[2]+q*s*.36),(s*1.03,s*1.03,.1),Dk(),.02,(0,0,.2)) for q in(-1,1)]
for q in range(3):cyl((-5.3+q*.2,-1.2+q*2.2,1.15),.85,.85,2.3,paint(['#e06a2a','#3b5b8c','#e9e2d2'][q]),n=32,b=.08);[tor((-5.3+q*.2,-1.2+q*2.2,z),.87,.05,Dk()) for z in(.5,1.2,1.9)]
world(elev=24,rot=-128,strength=1.05,sune=5.4,ang=1.6,sunc='#ffbe8c',top='#3a3fa8',mid='#e07a9a',low='#ffc078')
haze((60,110,170),'#ffb49a',.06)
area((-7,-13,9),(-1.6,-3.6,4),5,420,'#ffd0b0');area((7,-9,7),(-1,-3.6,4),3,220,'#4fe0e8');area((1,4,9),(-1.7,-3.6,4.6),3,520,'#ff7ab0')
A=sys.argv[1:] or ['s.png','432','768','24'];print('objs',len(bpy.data.objects))
render('/home/claude/bl/'+A[0],int(A[1]),int(A[2]),int(A[3]),cam=((-.3,-18.4,2.3),(.3,0,8.8)),lens=23,fst=1.6,focus=14.2,exp=.30)
