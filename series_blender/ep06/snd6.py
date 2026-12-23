import os;from synth import *;import wave
P=lambda x,t,db=-12,pan=0.:put(sfx,x,t,db,pan)
def wh(t,d=.6,db=-12,a=200,b=3200,p=0):u=T(d);x=noise(d);P(filt(x,a,b)*np.sin(pi*u/d)**2.2,t-d*.5,db,p)
def imp(t,db=-6,f=48,d=1.4):u=T(d);P(sweep(f*1.8,f*.55,d,.35)*np.exp(-u*3)*env(len(u),.002,.1),t,db);P(filt(noise(.12),200,3000)*np.exp(-T(.12)*40),t,db-6)
def step(t,db=-22,f=85):P(sweep(f*1.6,f*.7,.13)*np.exp(-T(.13)*26),t,db);P(filt(noise(.05),900,5200)*np.exp(-T(.05)*80),t,db-5)
def steps(a,b,p,db=-22,f=85):
    k=int(np.ceil(a/p))
    while k*p<b:step(k*p,db,f);k+=1
def tink(t,db=-10,f=2350):u=T(.7);P(sum(w*np.sin(2*pi*f*h*u)*np.exp(-u*(9+5*h)) for h,w in((1,1),(1.52,.6),(2.31,.45),(3.7,.25)))+.4*filt(noise(.7),3000,9000)*np.exp(-u*160),t,db)
def knock(t,db=-10,f=230):u=T(.22);P(sum(w*np.sin(2*pi*f*h*u)*np.exp(-u*(24+8*h)) for h,w in((1,1),(1.6,.5),(2.7,.3)))+.35*filt(noise(.22),500,4000)*np.exp(-u*120),t,db)
def beat(t,db=-9):
    for o,g in((0,0),(.24,-4)):P(sweep(82,46,.28)*np.exp(-T(.28)*13)*env(int(.28*SR),.004,.05),t+o,db+g)
def hum(a,b,f=62,db=-24,k=6):
    u=T(b-a);P(sum(np.sin(2*pi*f*h*u*(1+.0008*h)+h)*(.6**h) for h in range(1,9))*(.8+.2*np.sin(2*pi*k*u))*env(len(u),.25,.5),a,db)
def vox(f,d,fm=((700,110,1),(1220,140,.5),(2600,220,.2)),v=.02,br=.10):
    u=T(d);p=f*(1+v*np.sin(2*pi*5.5*u));ph=np.cumsum(p)/SR;s=2*(ph%1)-1+br*noise(d);o=0
    for c,w,g in fm:o=o+g*filt(s,max(60,c-w),c+w)
    return o
AH=((720,120,1),(1180,140,.55),(2600,260,.22));HA=((800,140,1),(1400,180,.6),(2800,300,.25));EH=((520,90,1),(1850,180,.5),(2600,240,.25))
def crowd(a,b,n,db,kind='cheer',seed=3):
    r=np.random.RandomState(seed);L=int((b-a)*SR);o=np.zeros((L+SR*2,2))
    for i in range(n):
        f=r.choice([150,180,215,260,310,360])*r.uniform(.93,1.08);t=r.uniform(-.2,b-a-.2);pn=r.uniform(-.9,.9)
        if kind=='laugh':
            k=r.randint(4,8);q=0
            for j in range(k):
                d=.10;x=vox(f*(1.25-.05*j),d,HA)*env(int(d*SR),.012,.06);i0=int(max(0,t+q)*SR);g=.9**j
                if i0+len(x)<len(o):o[i0:i0+len(x),0]+=x*(1-pn)*g;o[i0:i0+len(x),1]+=x*(1+pn)*g
                q+=r.uniform(.15,.19)
        else:
            d=r.uniform(.5,1.2) if kind=='cheer' else r.uniform(.6,1.5);u=T(d);gl=np.interp(u/d,[0,.25,1],[.85,1.25,1.0]) if kind=='cheer' else np.interp(u/d,[0,.15,.7,1],[1.5,2.3,2.2,1.5]);ph=np.cumsum(f*gl*(1+.02*np.sin(2*pi*6*u+i)))/SR;s=2*(ph%1)-1+.25*noise(d)[:len(u)];x=sum(g*filt(s,c-w,c+w) for c,w,g in(AH if i%2 else EH))*env(len(u),.06,.25);i0=int(max(0,t)*SR);x=x[:len(o)-i0];o[i0:i0+len(x),0]+=x*(1-pn);o[i0:i0+len(x),1]+=x*(1+pn)
    e=np.ones(len(o));A=int(.12*SR);e[:A]=np.linspace(0,1,A);e[L-A:L]=np.linspace(1,0,A);e[L:]=0;P(filt(o,140,5200)*e[:,None],a,db)
def stretch(a,b,db=-14,f0=55,f1=140,s=5):
    r=np.random.RandomState(s);u=T(b-a);f=np.interp(u/(b-a),[0,1],[f0,f1])*(1+.25*np.interp(u,np.arange(0,b-a+.2,.09),r.uniform(-1,1,len(np.arange(0,b-a+.2,.09)))));g=np.cumsum(f)/SR%1;x=np.exp(-g*7)*(1+.5*noise(b-a)[:len(u)]);P((filt(x,300,900)+.6*filt(x,1500,3200))*env(len(u),.1,.08)*np.interp(u/(b-a),[0,1],[.4,1]),a,db)
def crackk(t,db=-6):
    r=np.random.RandomState(int(t*100));P(filt(noise(.09),900,9000)*np.exp(-T(.09)*70),t,db);[P(filt(noise(.03),1500,9000)*np.exp(-T(.03)*150),t+.03+r.uniform(0,.13),db-8-r.uniform(0,8)) for _ in range(9)];P(sweep(190,60,.2)*np.exp(-T(.2)*18),t,db-3)
def riser(a,b,db=-10,lo=150,hi=4200,p=2.):u=T(b-a)/(b-a);P(filt(noise(b-a)[:len(u)],lo,hi)*u**p*(1-u**30),a,db)
def servo(a,d,db=-18):u=T(d);P(sum(np.sin(2*pi*h*np.cumsum(np.interp(u/d,[0,.15,.85,1],[60,170,185,70]))/SR)/h for h in range(1,7))*env(len(u),.04,.08),a,db);P(filt(noise(d),2500,9000)*np.exp(-u*3.5),a,db-2)
def glass(t,n=40,db=-8,seed=1):
    r=np.random.RandomState(seed)
    for i in range(n):q=t+abs(r.normal(0,.22));f=r.uniform(1800,6500);u=T(.35);P((np.sin(2*pi*f*u)+.5*np.sin(2*pi*f*1.63*u))*np.exp(-u*r.uniform(12,30)),q,db-r.uniform(3,16),r.uniform(-.8,.8))
    P(filt(noise(.4),2500,11000)*np.exp(-T(.4)*11),t,db)
def hiss(t,d=.7,db=-18):P(filt(noise(d),2000,9000)*env(int(d*SR),.01,d*.8),t,db)
def drum(t,db,f=62):P(sweep(f*1.7,f*.8,.35,.4)*np.exp(-T(.35)*9),t,db)
def snare(t,db):P(filt(noise(.14),700,7000)*np.exp(-T(.14)*28)+.4*sweep(240,180,.14)*np.exp(-T(.14)*30),t,db)
WHL=[4.75, 7.3, 12.4, 16.24, 33.98, 41.32, 49.55, 66.02, 78.62, 101.76, 103.1, 109.6, 9.72, 15.42, 35.02, 48.12, 63.66, 79.62, 85.06, 92.58, 102.4, 103.92, 5.68, 8.18, 10.7, 31.9, 45.95, 48.98, 50.62, 80.4, 86.74]
# ---- signature : what the hole gives back (rise, chord, sparkle) ; dark = the same, wrong
def gift(t,db=-9,k=0,dark=0):
    riser(max(0,t-.34),t+.02,db-6,200,5200,2.2);imp(t,db+1,52,1.1);P(filt(noise(.7),900,9000)*np.exp(-T(.7)*6),t,db-9)
    for i,m in enumerate((60,64,67,72,76) if not dark else (60,63,66,71,75)):P(bell(n2(m+k),2.2),t+.03+i*.045,db-10,(-1)**i*.4)
    for i in range(12):P(celesta(rg.choice([2093,2349,2637,3136,3520]),.9),t+.1+i*.05,db-17-i*.6,rg.uniform(-.8,.8))
n2=lambda m:440*2**((m-69)/12)
def drop(a,b,db=-14,f0=700,f1=150):u=T(b-a);P(np.sin(2*pi*np.cumsum(np.interp(u,[0,b-a],[f0,f1]))/SR)*env(len(u),.03,.1),a,db);wh((a+b)/2+.1,b-a+.2,db+2,300,2400)
def jump(t,db=-12):P(sweep(180,620,.22)*np.exp(-T(.22)*8),t,db-4);wh(t+.15,.45,db)
w=lambda a,b,db,lo=160,hi=800:P(filt(noise(b-a),lo,hi)*env(int((b-a)*SR),.3,.4)*(.65+.35*np.sin(2*pi*.27*T(b-a))),a,db)
# plunge
P(filt(noise(2.1),200,3600)*np.interp(T(2.1),[0,1.7,2.05,2.1],[.25,1,1,0]),0,-8);riser(.2,2.03,-9,120,2600,1.6);P(sweep(900,120,1.9)*env(int(1.9*SR),.2,.1),.1,-23);imp(0.02,-9,40,1.2)
wh(2.16,.28,-7);crowd(2.1,3.5,24,-22,'cheer',2);drop(2.92,3.55,-15);gift(3.76,-8)
wh(4.95,.4,-11);tink(5.35,-14,1500);[tink(5.42+i*.07,-19-i,1900+200*i) for i in range(4)];gift(5.70,-9,2);[P(filt(noise(.10),200,1500)*np.hanning(int(.10*SR)),5.95+i*.185,-12) for i in range(7)];tink(6.4,-11,2900);tink(6.52,-13,2900);wh(6.95,.6,-9)
knock(7.45,-14,180);drop(7.78,8.14,-14,600,200);gift(8.22,-8,4);[P(sweep(120,420,.13)*np.exp(-T(.13)*14),8.25+i*.055,-13-rg.uniform(0,5),rg.uniform(-.8,.8)) for i in range(16)];P(filt(noise(1.4),1500,8000)*env(int(1.4*SR),.05,.9),8.25,-19);crowd(8.4,9.6,26,-19,'cheer',4)
[P(filt(noise(.12),250,900)*np.hanning(int(.12*SR)),9.75+i*.2,-13) for i in range(4)];stretch(9.8,10.5,-16,60,130,3);drop(10.42,10.68,-15);gift(10.76,-7,5);P(moo(.35,330),11.9,-12);P(moo(.35,415),11.9,-13);imp(11.93,-8,58,.7);tink(12.03,-10,3100)
# the whole city
for a,b,p in((12.4,14.05,pi/13),(17.7,19.0,pi/12)):
    for o in(0,.03,.07,.12):steps(a+o,b,p*rg.uniform(.92,1.08),-16)
crowd(12.4,14.1,60,-10,'cheer',6);crowd(14.1,17.1,60,-14,'cheer',7);w(12.4,17.2,-22)
r=np.random.RandomState(8);[knock(14.2+i*.032+r.uniform(0,.03),-13-r.uniform(0,8),r.uniform(170,420)) for i in range(38)]
for i in range(5):P(moo(.28,r.uniform(260,420)),15.45+i*.13,-15-r.uniform(0,4),r.uniform(-.7,.7));imp(15.6+i*.13,-13,70,.4)
wh(16.45,.7,-8,80,1500);imp(16.96,-3,38,1.6);glass(17.0,26,-11);hum(16.9,17.66,58,-10,22);riser(17.15,17.64,-5,150,5000,2.)
imp(17.67,-1,38,2.6);P(whale([(0,60),(.4,120),(1,170)],2.2,1.,10,1800),17.7,-10);[(imp(17.85+i*.085,-13-rg.uniform(0,4),rg.uniform(50,90),.3),knock(17.85+i*.085,-14,rg.uniform(120,260))) for i in range(24)]
riser(19.05,19.75,-8,120,3400,1.);wh(19.5,.9,-7,100,2600);imp(19.72,-8,50,.8);[P(bell(n2(m),3),20.02+i*.07,-13) for i,m in enumerate((60,64,67,72,76,79,84))];P(filt(noise(1.2),2500,9000)*env(int(1.2*SR),.3,.7),20.0,-20)
wh(21.42,.35,-10);tink(22.50,-12,2700);w(21.5,31.9,-27);w(41,58,-26)
# Mia
steps(24.05,24.85,pi/13,-15,120);P(vox(420,.35,HA)*env(int(.35*SR),.03,.15),24.2,-20);stretch(25.2,26.6,-19,60,110,4);[P(filt(noise(.05),900,5000)*np.exp(-T(.05)*60),26.72+i*.05,-11) for i in range(5)];wh(27.0,.3,-9)
P(vox(620,1.5,AH,.05,.12)*np.interp(T(1.5),[0,.05,.5,1.5],[0,1,.7,0])**1.4,27.10,-10);drop(27.0,28.7,-13,800,110);wh(27.9,.9,-9)
for t,q in((28.83,-9),(29.61,-7),(30.53,-5)):beat(t-.02,q);drum(t,q-4,50)
beat(31.05,-7);hum(28.8,31.75,49,-20,.8);riser(31.2,31.82,-8,200,5200,2.)
gift(31.92,-5,0);P(whale([(0,150),(.4,260),(1,330)],1.8,.8,8,3000),31.95,-15);tink(33.55,-14,2200);tink(34.60,-11,3000);wh(33.1,.3,-15)
for i in range(150):P(filt(noise(.02),900,6000)*np.exp(-T(.02)*190),35.08+rg.uniform(0,1.75),-13-rg.uniform(0,8),rg.uniform(-.9,.9))
crowd(35.05,36.8,40,-13,'cheer',9);[steps(35.92,36.24,pi/16,-14)];P(filt(noise(.1),250,1200)*np.exp(-T(.1)*30),36.24,-10)
hiss(36.82,.5,-20);[P(celesta(f,2.),36.95+i*.28,-17) for i,f in enumerate((1047,1319,1568,1319,1175))]
hum(39.1,41.3,58,-17,6);P(sweep(1200,1150,1.3)*env(int(1.3*SR),.5,.3),39.2,-27);imp(39.12,-12,46,1.2);tink(40.2,-13,3400);beat(40.6,-8)
crowd(41.32,42.4,60,-8,'cheer',11)
P(filt(noise(.10),250,1200)*np.exp(-T(.1)*30),43.0,-20);hum(42.5,44.2,44,-18,.6);jump(44.26,-7);P(vox(140,.7,HA)*env(int(.7*SR),.05,.25),44.35,-15);drop(44.6,45.75,-12,500,80);riser(45.3,45.9,-6,120,4200,2.)
gift(45.97,-3,-5);imp(45.97,-1,32,2.6);P(whale([(0,50),(.4,90),(1,70)],2.,1.,10,900),46.1,-8);[imp(47.22+i*.42,-9,40,.6) for i in range(2)]
jump(48.14,-10);drop(48.4,48.95,-14);gift(49.0,-9,2);[jump(49.6+i*.13,-15) for i in range(6)];crowd(49.6,50.6,20,-15,'cheer',13);[gift(50.64+i*.05,-13,i*2) for i in range(5)]
for o in(0,.05,.11,.16):steps(51.05+o,53.7,pi/8,-17)
P(whale([(0,40),(.6,56),(1,42)],2.7,.9,10,700),51.05,-14);gift(52.1,-17,-7,1);gift(52.9,-18,-9,1)
# midnight
[P(bell(n2(48),4.5),53.76+i*1.0,-15) for i in range(3)];[P(filt(noise(.03),2500,8000)*np.exp(-T(.03)*160),53.8+i*.42,-27) for i in range(8)];hum(53.8,59,41,-22,.3)
P(vox(520,.9,AH,.05,.5)*env(int(.9*SR),.2,.5),56.38,-25);drop(57.85,58.88,-13,420,60);wh(58.5,.9,-9)
hum(58.92,62.3,36,-15,.3);P(filt(noise(3.3),90,500)*env(int(3.3*SR),.4,.4),58.95,-20);crowd(60.6,62.3,26,-23,'scream',21);P(whale([(0,46),(1,40)],3.2,1.,8,500),59.,-17)
drop(62.36,63.6,-12,90,600);hum(63.66,67.9,47,-21,.8);crowd(64.6,65.95,34,-14,'scream',23);[knock(64.7+i*.17,-15,150) for i in range(7)]
[(gift(66.10+i*.16,-13,-7,1),imp(66.4+i*.16,-11,48,.5)) for i in range(6)];beat(67.5,-7)
wh(68.42,.6,-6,150,2400);beat(68.95,-5);imp(69.34,-4,34,2.8);hum(69.3,75.3,39,-15,.4);P(whale([(0,58),(1,52)],3.,1.,9,600),69.5,-15);[P(filt(noise(.35),300,1400)*np.hanning(int(.35*SR)),70.7+i*.5,-22) for i in range(3)]
[(P(filt(noise(.03),1200,7000)*np.exp(-T(.03)*150),t,-9),imp(t,-9,52,.5)) for t in(71.76,72.07,72.38)];stretch(72.95,74.1,-14,40,70,6);imp(72.9,-9,38,1.4);P(sweep(1400,1500,1.)*env(int(1.*SR),.6,.1),74.2,-24);riser(74.7,75.30,-9,200,4200,2.)
# chase
imp(75.36,-1,42,1.6)
for i in range(int(8/.25)):
    t=75.4+i*.25
    if t<83.2:drum(t,-9 if i%4==0 else -13,58);snare(t+.125,-19) if i%2 else None
for o in(0,.02,.05,.09,.13):steps(75.4+o,81.4,pi/17*(1+o*.4),-15)
crowd(76.2,81.4,50,-14,'scream',31);wh(76.3,.4,-8);[wh(t,.3,-6,200,4200,p) for t,p in((78.62,-.5),(79.62,.5),(80.42,-.3))];P(moo(.3,370),77.7,-13);[knock(79.7+i*.09,-13,300) for i in range(8)];stretch(79.7,80.3,-13,70,150,7);jump(80.58,-9);imp(81.28,-9,60,.6)
imp(81.46,-7,40,1.6);hum(81.46,83.2,44,-14,1.);[beat(t,-8) for t in(81.7,82.4)]
P(filt(noise(1.),1500,7000)*(.6+.4*np.sin(2*pi*np.cumsum(np.interp(T(1.),[0,1],[40,130]))/SR))*env(SR,.05,.05),83.32,-8);wh(83.8,1.,-9);imp(84.32,-5,54,.9);[P(filt(noise(.05),900,5000)*np.exp(-T(.05)*60),84.4+i*.05,-13) for i in range(4)]
# the idea
hum(85,91.1,52,-19,.5);beat(85.1,-9);wh(85.95,.3,-12);drop(86.05,86.6,-14);gift(86.74,-8,0);hum(87.8,89.1,58,-18,6);tink(89.75,-7,3300);[P(celesta(f,1.6),89.75+i*.09,-13) for i,f in enumerate((1568,1976,2349,3136))];[drum(90.2+i*.22,-15+i*1.4,56) for i in range(5)];riser(90.2,91.1,-11,150,3500,2.)
wh(91.2,.35,-6);P(filt(noise(.09),400,3000)*np.exp(-T(.09)*40),91.56,-4);imp(92.05,-8,64,.5);steps(92.55,93.25,pi/17,-11);crowd(92.5,93.6,30,-13,'scream',41);jump(93.32,-4);riser(93.3,94.25,-9,200,5000,1.4)
P(vox(520,1.,AH,.05,.12)*np.interp(T(1.),[0,.05,.5,1.],[0,1,.7,0])**1.4,94.35,-13);drop(94.33,95.55,-11,700,60)
# eruption
for i in range(5):hum(95.67+i*.33,97.30,31+i*5,-9+i*1.2,17+i*3)
P(filt(noise(1.62),30,260)*np.linspace(.3,1,int(1.62*SR)),95.67,-3);[knock(95.7+i*.06,-14,rg.uniform(120,320)) for i in range(26)];crowd(95.9,97.28,30,-12,'scream',43);riser(96.3,97.30,-4,100,6000,2.)
imp(97.62,2,30,4.2);P(filt(noise(3.6),40,2600)*np.exp(-T(3.6)*.9),97.62,-2);P(filt(noise(.5),1500,9000)*np.exp(-T(.5)*10),97.62,-4);P(whale([(0,60),(.2,210),(.7,260),(1,140)],3.4,1.,11,2600),97.7,-7);glass(98.2,60,-6)
for i in range(60):t=97.9+i*.052;knock(t,-13-rg.uniform(0,8),rg.uniform(120,420)) if i%3 else P(moo(.22,rg.uniform(240,430)),t,-18,rg.uniform(-.8,.8))
[wh(98.6+i*.3,.4,-8,120,3000,(-1)**i*.6) for i in range(7)];[P(filt(noise(.5),2500,10000)*np.exp(-T(.5)*7),99.55+i*.07,-13) for i in range(6)]
[knock(101.12+i*.035,-8-rg.uniform(0,6),rg.uniform(170,420)) for i in range(16)]
for i in range(5):imp(102.02+i*.09,-7,62,.5);P(filt(noise(.12),600,4000)*np.exp(-T(.12)*28),102.02+i*.09,-9)
P(moo(.3,330),102.3,-14);imp(102.68,-2,36,1.5);imp(102.95,-3,40,1.5);[imp(103.40+i*.06,-10,75,.3) for i in range(6)]
crowd(103.9,105.5,60,-8,'cheer',51);jump(105.52,-12);P(vox(560,.5,HA)*env(int(.5*SR),.03,.2),105.6,-14);P(filt(noise(.1),250,1200)*np.exp(-T(.1)*30),105.94,-6);crowd(105.9,107.9,40,-15,'cheer',53);P(vox(520,.10,HA)*env(int(.1*SR),.01,.05),107.45,-17);P(vox(480,.10,HA)*env(int(.1*SR),.01,.05),107.62,-18)
wh(108.8,.6,-9,60,900);imp(109.05,0,34,2.6);P(filt(noise(.5),300,3500)*np.exp(-T(.5)*9),109.05,-6);[tink(109.05+q,-13,900) for q in(.0,.09)]
crowd(109.7,112.4,60,-11,'cheer',55);crowd(110.4,112.2,30,-15,'laugh',56)
# that night
hiss(112.7,.5,-20);[P(filt(noise(.03),2500,8000)*np.exp(-T(.03)*160),112.9+i*.42,-26) for i in range(16)];hum(114.3,119.3,41,-20,.3);beat(116.65,-9);tink(117.05,-8,3300);hum(117.0,119.4,58,-19,6);imp(118.42,-10,40,1.6);beat(118.5,-6);beat(119.1,-6)
drop(119.6,121.9,-10,500,50);wh(120.6,1.4,-7,100,2400);imp(120.72,-6,36,1.8);hum(120.8,125,36,-13,.3);P(whale([(0,60),(1,44)],3.4,1.,9,700),121.2,-14)
P(vox(270,1.5,AH,.04,.2)*np.interp(T(1.5),[0,.08,.8,1.5],[0,1,.8,0]),123.05,-13)
for q in(123.45,123.75,124.05,124.98,125.2):knock(q,-1,120);imp(q,-8,70,.35)
for ln in WHL:wh(ln+.03,.30,-8,250,4200)
# ---- soft chords
C=lambda ns,a,d,db:put(mus,pad(ns,d,1900,.5,.9),a,db)
C([48,55,60,64,67],33.0,2.2,-15);C([53,57,60,64],36.8,2.4,-14);C([45,52,57,60],53.8,3.0,-17);C([41,48,53,56],56.4,2.4,-17);C([48,55,60,64,67],105.5,3.0,-12);C([53,57,60,64,69],109.7,2.8,-12);C([45,52,57,60],112.7,3.4,-15);C([44,51,56,59,63],116.9,2.7,-13);C([38,45,50,53],119.5,5.0,-13)
# ---- series music, loud, but gone before every big hit
b=load('/home/claude/kx7-studio/assets/bg_music.mp3');print('musique',len(b)/SR);m=np.zeros((N,2))
q=0;xf=int(.4*SR)
while q<N:
    s=b.copy();s[:xf]*=np.linspace(0,1,xf)[:,None];s[-xf:]*=np.linspace(1,0,xf)[:,None];n=min(len(s),N-q);m[q:q+n]+=s[:n];q+=len(s)-xf
g=np.interp(np.arange(N)/SR,*zip(*[(0,1.0),(17.55,1.05),(17.60,0),(17.66,0),(17.70,1.1),(21.3,1.1),(21.5,.75),(24,.75),(26.8,.8),(27.05,.5),(28.7,0),(31.9,0),(31.95,1.0),(36.7,1.0),(36.85,.35),(39.0,.35),(39.1,.5),(41.3,.6),(41.35,1.05),(45.3,1.0),(45.85,0),(45.96,0),(46,1.15),(53.6,1.1),(53.8,.25),(57.7,.25),(58.0,0),(62.3,0),(62.6,.45),(65.9,.6),(68.0,.7),(68.15,0),(75.32,0),(75.36,1.2),(81.4,1.2),(81.5,.5),(83.2,.6),(83.35,1.1),(84.9,1.0),(85.1,.45),(89.6,.5),(91.1,.8),(91.2,1.1),(94.25,1.15),(94.35,.2),(95.6,0),(97.6,0),(97.63,1.3),(105.4,1.2),(105.6,.9),(111.0,1.0),(112.4,.9),(112.75,.22),(116.1,.18),(116.6,0),(119.4,0),(119.6,.5),(122.5,.45),(123.3,0),(140,0)]))
f=load('voice_tl.wav',1)[:,0];f=np.pad(f,(0,max(0,N-len(f))))[:N]
rm0=np.sqrt(np.mean(f[np.convolve(np.abs(f),np.ones(4800)/4800,'same')>.012]**2))
if os.path.exists('lift.json'):
    import json;L_=json.load(open('lift.json'));lg=np.zeros(N)
    for i,(t,g_) in enumerate(L_):lg[int((t-.06)*SR if t>.06 else 0):]=g_
    k_=np.hanning(4800);lg=np.convolve(lg,k_/k_.sum(),'same');f=f*10**(lg/20)
rm=lambda x:np.sqrt(np.mean(x**2));act=np.convolve(np.abs(f),np.ones(4800)/4800,'same')>.012;vr=rm0;b0=m/rm(m)
duck=1-.40*np.convolve(act,np.hanning(9600)/np.hanning(9600).sum(),'same')
AC=np.convolve(act,np.hanning(4800)/np.hanning(4800).sum(),'same');S_=filt(rev(sfx,HALL,.17)[:N],32);mx=f[:,None]*(.13/vr)*1.0+rev(f[:,None].repeat(2,1),ROOM,.05)[:N]*0+b0*g[:,None]*duck[:,None]*.13*10**(-6.5/20)+S_*.62*(1-.52*AC[:,None])+filt(rev(mus,HALL,.3)[:N],60)*.62*(1-.4*AC[:,None])
sil=np.ones(N)
for a,c in((2.03,2.10),(17.585,17.655),(31.83,31.905),(45.88,45.95),(68.95,69.32),(75.29,75.355),(97.33,97.605),(124.85,124.97)):sil[int(a*SR):int(c*SR)]=0
h=np.hanning(1200);sil=np.convolve(sil,h/h.sum(),'same');vv=f[:,None]*(.13/vr);dk=np.zeros(N)
if os.path.exists('duck.json'):
    import json
    for x_,y_,z_ in json.load(open('duck.json')):dk[max(0,int((x_-.05)*SR)):int((y_+.03)*SR)]=-z_
    k_=np.hanning(4000);dk=np.convolve(dk,k_/k_.sum(),'same')
mx=(mx-vv)*(sil*10**(dk/20))[:,None]+vv
n=int(125.36*SR);k=int(.03*SR);mx=mx[:int(125.42*SR)];e=np.ones(len(mx));e[n:n+k]=np.linspace(1,.35,k);e[n+k:]=np.linspace(.35,0,len(mx)-n-k);mx*=e[:,None]
gc=np.interp(np.arange(len(mx))/SR,*zip(*[(0,1),(12,0),(17.6,0),(17.7,3),(21.3,0),(28.7,-2),(31.8,-2),(31.95,2),(36.7,2),(36.9,1.5),(41.2,1.5),(41.35,0),(45.9,0),(46,3),(48,1),(53.7,0),(58,1),(62,0),(66,0),(68.9,-2),(69.35,-1),(75.3,-1),(75.4,3),(81.4,2.5),(83.3,1.5),(85,0),(87,1.5),(91,1),(94.3,1),(95.6,0),(97.3,3),(97.6,5),(101,3.5),(105.5,0),(109,1),(112.6,1),(116,2),(119.4,0),(121,0),(126,0)]));mx*=10**(gc/20)[:,None]
print('crete',np.abs(mx).max(),'sfx',np.abs(S_).max());mx*=.95/np.abs(mx).max()
with wave.open('mix.wav','wb') as w_:w_.setnchannels(2);w_.setsampwidth(2);w_.setframerate(SR);w_.writeframes((mx*32767).astype(np.int16).tobytes())
os.system("""L=$(ffmpeg -hide_banner -i mix.wav -af ebur128 -f null - 2>&1 | grep 'I:' | tail -1 | awk '{print $2}'); G=$(python3 -c "print(round(-14.6-($L),2))"); echo gain $G; ffmpeg -v error -y -i mix.wav -af "volume=${G}dB,alimiter=limit=0.84:attack=4:release=90:level=false" -ar 48000 final.wav; ffmpeg -hide_banner -i final.wav -af ebur128=peak=true -f null - 2>&1 | grep -E 'I:|LRA:|Peak:'""")
