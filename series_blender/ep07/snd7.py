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
WHL=[3.92, 9.24, 18.68, 24.38, 29.96, 38.04, 42.17, 46.22, 58.02, 62.98, 65.68, 67.72, 103.72, 7.84, 11.02, 20.8, 31.02, 34.88, 39.14, 48.62, 66.52, 68.84, 72.78, 96.94, 1.86, 15.66, 16.76, 23.32, 31.88, 32.8, 44.8, 54.1, 61.98, 90.34, 92.54, 99.86]
n2=lambda m:440*2**((m-69)/12)
w=lambda a,b,db,lo=160,hi=800:P(filt(noise(b-a),lo,hi)*env(int((b-a)*SR),.3,.4)*(.65+.35*np.sin(2*pi*.27*T(b-a))),a,db)
def peep(t,db=-8,k=1.,d=.13):u=T(d);P(np.sin(2*pi*np.cumsum((2900+1500*np.sin(pi*u/d)**1.2)*k)/SR)*np.sin(pi*u/d)**.7+.25*np.sin(2*pi*np.cumsum((5800+3000*np.sin(pi*u/d)**1.2)*k)/SR)*np.sin(pi*u/d),t,db)
def cheep(t,db=-9,k=1.):peep(t,db,k);peep(t+.17,db-2,k*1.08)
def roar(t,d=1.2,db=-5,f=62,seed=1):
    r=np.random.RandomState(seed);u=T(d);p=np.interp(u/d,[0,.2,.7,1],[f*1.1,f*1.9,f*1.5,f*.8])*(1+.06*np.interp(u,np.arange(0,d+.1,.03),r.uniform(-1,1,len(np.arange(0,d+.1,.03)))));ph=np.cumsum(p)/SR;s_=(2*(ph%1)-1)*(.6+.4*np.sign(np.sin(2*pi*ph*.5)))+.7*filt(noise(d)[:len(u)],100,2500);o=sum(g*filt(s_,c-w_,c+w_) for c,w_,g in((420,160,1),(900,240,.7),(2100,500,.25)));P(np.tanh(o*2.5)*env(len(u),.08,.35*d),t,db);P(sweep(f*1.3,f*.6,d)*env(len(u),.1,.4*d),t,db-4)
def trump(t,d=.8,db=-7,f=420):u=T(d);p=np.interp(u/d,[0,.15,.6,1],[f*.7,f*1.25,f*1.45,f*.95])*(1+.02*np.sin(2*pi*28*u));ph=np.cumsum(p)/SR;x=sum(np.sin(2*pi*ph*h)/h**.7 for h in range(1,10));P(np.tanh(filt(x+.5*noise(d)[:len(u)],300,4500)*.8)*env(len(u),.04,.2),t,db)
def snort(t,db=-9):P(filt(noise(.32),200,1600)*env(int(.32*SR),.02,.22)*(1+.6*np.sin(2*pi*34*T(.32))),t,db)
def hoof(t,db=-14,f=90):P(sweep(f*1.7,f*.6,.10)*np.exp(-T(.10)*34),t,db,rg.uniform(-.7,.7));P(filt(noise(.04),500,3200)*np.exp(-T(.04)*90),t,db-4)
def herd(a,b,rate,db=-12):
    for i in range(int((b-a)*rate)):hoof(a+rg.uniform(0,b-a),db-rg.uniform(0,7),rg.uniform(55,120))
    P(filt(noise(b-a),30,150)*env(int((b-a)*SR),.25,.25)*(1+.4*np.sin(2*pi*9*T(b-a))),a,db+3)
def fireb(a,b,db=-10,lo=80,hi=1400):
    n=int((b-a)*SR);x=filt(noise(b-a)[:n],lo,hi)*(.6+.4*np.abs(np.interp(np.arange(n)/SR,np.arange(0,b-a+.2,.08),rg.uniform(-1,1,len(np.arange(0,b-a+.2,.08))))));P(x*env(n,.35,.35),a,db)
    for i in range(int((b-a)*22)):P(filt(noise(.012),1500,9000)*np.exp(-T(.012)*300),a+rg.uniform(0,b-a),db-3-rg.uniform(0,9),rg.uniform(-.8,.8))
def flap(t,db=-5,d=.5):u=T(d);P(filt(noise(d),50,900)*np.sin(pi*u/d)**1.6,t-d/2,db);P(sweep(95,45,d)*np.sin(pi*u/d)**2,t-d/2,db-2)
def cryb(t,d=1.6,db=-6,f=900):u=T(d);p=np.interp(u/d,[0,.12,.45,1],[f*.8,f*1.7,f*1.45,f*.9])*(1+.012*np.sin(2*pi*8*u));ph=np.cumsum(p)/SR;x=sum(g*np.sin(2*pi*ph*h) for h,g in((1,1),(2,.55),(3,.35),(4.02,.2),(.5,.5)));P((x+.25*filt(noise(d)[:len(u)],1500,7000))*env(len(u),.05,.5*d),t,db);P((x)*env(len(u),.05,.5*d),t+.16,db-9,.6)
def lute(t,m,db=-15,p=0):f=n2(m);u=T(1.3);P(sum(np.sin(2*pi*f*h*u*(1+.0006*h*h))*np.exp(-u*(3+1.6*h))/h**.9 for h in range(1,9)),t,db,p)
def bellc(t,db=-9,m=48):P(bell(n2(m),4.),t,db);P(bell(n2(m+12),2.5),t,db-10)
def gold(t,db=-10,k=0):[P(bell(n2(m+k),2.4),t+i*.05,db,(-1)**i*.4) for i,m in enumerate((60,64,67,72,76,79))]
# ---- opening
P(filt(noise(1.9),200,3400)*np.interp(T(1.9),[0,1.5,1.8,1.9],[.25,1,.8,0]),0,-10);imp(.04,-9,52,1.0);tink(.05,-15,2600);tink(.14,-18,3100);roar(.10,.85,-10,70,3);P(filt(noise(.8),2500,9500)*np.exp(-T(.8)*3.2),.05,-17);wh(.72,.5,-6,90,2200);wh(.99,.35,-9);bellc(1.0,-11,55);[lute(.1+i*.14,m,-14,(-1)**i*.4) for i,m in enumerate((55,59,62,67,71,74,79,74,71,67))];crowd(1.2,3.0,26,-19,'cheer',2);steps(1.9,3.0,pi/7,-18);snort(2.5,-17)
[lute(3.1+i*.12,m,-17) for i,m in enumerate((67,71,74))];[(P(pop(300+110*i),3.95+i*.31,-9),imp(3.97+i*.31,-16,70+15*i,.3)) for i in range(4)];P(bark(420,.16),5.0,-13)
hum(5.2,7.8,49,-21,.5);bellc(5.25,-13,43);P(filt(noise(.9),900,6000)*env(int(.9*SR),.1,.6),6.95,-20)
P(moo(.7,95),8.3,-13);snort(8.6,-15);[P(pop(620+90*i),9.35+i*.18,-13) for i in range(2)];[P(bark(760,.10),9.9+i*.22,-16) for i in range(3)]
[knock(11.3+i*.55,-15,160) for i in range(4)];tink(12.55,-16,1500);tink(13.45,-16,1300);stretch(13.5,14.3,-24,40,60,2)
[P(sum(filt(sum(np.sin(2*pi*n2(m+q)*h*T(d)+h*.2)/h for h in range(1,9)),200,3400) for q in(0,-5,-8))*env(int(d*SR),.02,.10),t,-12) for t,m,d in((14.86,67,.16),(15.04,67,.16),(15.2,72,.45))]
[imp(15.75+i*.42,-9,46,.7) for i in range(3)];snort(16.2,-12);roar(17.05,1.5,-1,58,3);[knock(17.3+i*.05,-19,200) for i in range(12)]
# ---- birth
steps(18.7,20.8,pi/12,-16);herd(18.7,20.8,24,-15);crowd(18.7,20.8,40,-13,'cheer',6);bellc(18.72,-11,55);bellc(19.6,-13,55);trump(20.1,.5,-15)
P(vox(520,.35,HA),21.3,-20);hum(22.0,23.3,60,-19,5);riser(22.1,23.3,-12,200,4200,2.);[knock(22.3+i*.14*(1-.03*i),-13,700) for i in range(7)]
crackk(23.33,-9);glass(23.35,12,-18);cheep(23.62,-5);tink(23.4,-14,2900)
crowd(24.38,26.3,95,-5,'laugh',31);roar(24.7,.5,-14,110,5);peep(25.7,-9)
wh(26.4,.25,-13);P(pop(520),26.5,-12);P(pop(760),27.18,-13);cheep(27.62,-7)
# ---- they got bigger
[(imp(28.56+i*.34,-7+i,60-8*i,.6),P(pop(260+70*i),28.56+i*.34,-10)) for i in range(4)];herd(29.95,31.0,40,-9);crowd(29.95,31.0,40,-14,'cheer',7)
herd(31.02,31.9,60,-6);snort(31.2,-6);wh(31.4,.6,-7,80,1400);trump(32.05,.75,-4);[imp(31.9+i*.33,-9,44,.5) for i in range(3)];P(filt(noise(.6),1500,8000)*env(int(.6*SR),.05,.4),32.2,-15)
stretch(33.1,33.6,-16,60,120,4);P(filt(noise(.35),500,5000)*np.exp(-T(.35)*8),33.62,-9);P(vox(560,.4,AH),33.7,-13);crowd(33.8,34.8,24,-15,'laugh',8)
P(sweep(500,300,.5)*env(int(.5*SR),.05,.2),34.95,-19);peep(36.0,-11,.9);[P(pop(900-60*i),36.7+i*.045,-20) for i in range(12)];peep(37.5,-12,.95)
# ---- parade
for i in range(12):drum(38.1+i*.25,-9 if i%2==0 else -14,60);snare(38.1+i*.25+.125,-18) if i%2 else None
[P(sum(filt(sum(np.sin(2*pi*n2(m+q)*h*T(d)+h*.2)/h for h in range(1,9)),200,3400) for q in(0,-5,-8))*env(int(d*SR),.02,.08),t,-14) for t,m,d in((38.1,67,.2),(38.35,71,.2),(38.6,74,.4),(39.1,72,.2),(39.35,74,.4))]
crowd(38.05,40.9,70,-10,'cheer',9);[imp(39.2+i*.5,-9,42,.5) for i in range(3)];hum(40.4,41.1,44,-13,.6);peep(40.55,-10);wh(41.05,.22,-6,80,900)
imp(41.15,3,34,2.4);P(filt(noise(.5),60,1600)*np.exp(-T(.5)*9),41.15,-2);crackk(41.16,-12);P(filt(noise(.28),300,1500)*np.exp(-T(.28)*14),41.2,-7)
crowd(42.2,42.7,26,-15,'scream',11);P(vox(480,.7,AH,.04,.3)*env(int(.7*SR),.04,.3),43.05,-14);beat(43.5,-8)
snort(44.15,-15);P(sweep(180,760,.20)*np.exp(-T(.2)*7),44.2,-8);P(pop(900),44.36,-8);cheep(44.40,-1);tink(44.55,-15,3100);P(filt(noise(.5),2500,9000)*(np.sin(2*pi*11*T(.5))>0)*env(int(.5*SR),.02,.2),44.85,-17);peep(45.6,-9)
# ---- strange things
steps(46.3,47.5,pi/7,-20);P(vox(300,.35,EH),46.5,-20);tink(48.3,-15,1900)
P(filt(noise(3.4),300,1800)*env(int(3.4*SR),.6,.8)*(.6+.4*np.sin(2*pi*.6*T(3.4))),48.6,-20);[P(celesta(n2(m),2.4),49.7+i*.22,-15) for i,m in enumerate((72,76,79,84,79,83,86))];hiss(49.75,1.2,-19);[P(pop(700+80*i),50.2+i*.13,-19) for i in range(7)];peep(51.3,-14,.85)
hum(52.0,56.2,41,-14,.4);[P(pop(1500),52.05+i*.12,-24) for i in range(12)];P(whale([(0,46),(.5,66),(1,50)],2.6,1.,9,800),53.2,-7);flap(53.9,-7,.7);flap(54.7,-3,.8);flap(55.6,-6,.8);riser(53.3,54.15,-12,90,1200,2.);imp(54.12,-3,34,2.6);cryb(54.6,1.2,-19,420)
# ---- the sky turned red
[lute(56.4+i*.17,m,-18) for i,m in enumerate((67,71,74,71))];P(whale([(0,60),(.5,48),(1,40)],2.6,1.,9,900),56.9,-9);riser(56.9,58.0,-13,60,1600,1.6);bellc(58.05,-7,43);bellc(58.9,-8,43);bellc(59.75,-9,43);crowd(58.1,59.2,24,-17,'scream',21)
riser(59.3,60.45,-8,80,3000,1.8);imp(60.47,1,30,3.4);fireb(60.4,69.9,-9);roar(61.3,1.6,-4,42,7);crowd(62.0,63.0,50,-11,'scream',22);steps(62.0,63.0,pi/13,-15);herd(62.0,63.0,40,-12)
imp(63.0,-8,50,.8);wh(63.4,.35,-9);roar(63.55,.45,-10,75,9);beat(64.05,-6);P(sweep(900,500,.45)*env(int(.45*SR),.05,.2),64.25,-17);wh(64.72,.5,-6);herd(64.66,65.7,22,-8);P(vox(170,.5,AH),64.9,-13)
herd(65.68,66.5,26,-7);P(moo(.6,110),65.75,-9);wh(66.1,.5,-8,90,1500);herd(66.5,67.7,60,-3);snort(66.7,-6);snort(67.1,-7);herd(67.7,70.15,110,-2);trump(67.9,.7,-6);trump(68.9,.8,-5,470);P(bark(420,.16),68.4,-10);P(bark(440,.16),69.1,-10);roar(69.3,.8,-9,80,12);crowd(67.7,70.1,70,-8,'scream',23);P(moo(.8,230),69.5,-12)
wh(70.15,.5,-7,100,2000);fireb(70.1,79.2,-15);peep(70.75,-8)
# ---- Pip walks
for a,b in((71.5,72.75),(72.8,76.7)):
    t=a
    while t<b:P(pop(1700+rg.uniform(-200,200)),t,-17);t+=.185
hum(71.4,78.8,37,-13,.5);P(whale([(0,44),(1,58)],5.,1.,9,700),72.8,-11);peep(75.2,-11);roar(73.2,1.4,-9,40,14);crowd(76.75,77.7,1,-12,'scream',30);P(vox(560,1.0,AH,.05,.15)*np.interp(T(1.),[0,.05,.6,1.],[0,1,.8,0]),76.85,-13)
riser(77.9,79.1,-3,120,6000,2.);roar(78.2,.9,-5,45,16);cheep(78.75,-10);imp(79.13,2,30,3.);P(filt(noise(1.6),80,3000)*np.exp(-T(1.6)*4),79.13,-2)
# ---- silence, the feather
P(filt(noise(6.5),200,900)*env(int(6.5*SR),1.2,1.5),79.9,-29);[P(celesta(n2(m),3.),81.0+i*.55,-19) for i,m in enumerate((84,79,76,72,67))];P(filt(noise(1.5),3000,9000)*env(int(1.5*SR),.4,.8),80.9,-30)
[beat(t,-12) for t in(84.3,85.2)];[beat(t,-8) for t in(86.0,86.5)];[P(filt(noise(.03),2500,9000)*np.exp(-T(.03)*150),86.9+i*.11,-14+i*.6,(-1)**i*.5) for i in range(14)];riser(86.9,88.62,-5,150,6500,2.4);hum(87.2,88.65,60,-12,16);cheep(87.0,-15,.8)
# ---- the phoenix
fireb(88.7,99.8,-13);hum(88.7,90.4,45,-10,.8);riser(89.0,90.36,-3,80,6000,2.2);imp(90.40,3,30,4.);P(filt(noise(2.6),60,3000)*np.exp(-T(2.6)*1.6),90.40,-2);cryb(90.85,2.0,0,760);gold(90.45,-8,0);gold(90.9,-10,5)
[flap(t,d) for t,d in((91.0,-2),(91.9,-3),(92.75,0),(93.4,0),(94.05,1))];wh(93.6,1.6,-4,100,3000);P(whale([(0,55),(.4,82),(1,73)],3.2,1.,11,1600),94.15,-5);gold(94.2,-8,7);cryb(95.4,1.6,-8,640)
[flap(97.0+i*.42,-1) for i in range(3)];roar(97.2,1.5,-3,46,18);cryb(97.7,.9,-5,820);u=T(1.15);P(filt(noise(1.15),200,5000)*np.linspace(.1,1,len(u))**2,98.5,-1);P(sweep(900,70,1.15)*np.linspace(.2,1,len(u)),98.5,-10);imp(99.66,1,36,2.4)
flap(100.0,-3);flap(100.5,-6);gold(100.0,-13,0);imp(101.3,-10,44,.8);P(filt(noise(.6),200,1500)*env(int(.6*SR),.1,.4),101.2,-14);peep(101.9,-11)
# ---- the rule
[lute(102.45+i*.2,m,-17) for i,m in enumerate((60,64,67,72))];[P(pop(420+110*i),103.75+i*.68,-14) for i in range(3)];peep(102.9,-17)
P(filt(noise(2.4),500,2400)*env(int(2.4*SR),.7,.8),105.8,-24);bellc(108.15,-13,43);bellc(110.4,-14,43);bellc(111.45,-14,41);P(filt(noise(4.6),250,900)*env(int(4.6*SR),.8,.8),108.1,-25)
[(tink(112.8+i*.37,-13,1900+240*i),wh(112.8+i*.37,.2,-13)) for i in range(5)]
# ---- four hundred years later
imp(114.64,-6,40,2.);wh(115.4,1.6,-9,120,2600);P(filt(noise(6.4),120,700)*env(int(6.4*SR),.8,.8),114.7,-23);P(moo(.35,330),115.9,-24,.6);P(moo(.35,415),115.9,-25,.6);hum(114.7,120.8,55,-22,.35);tink(117.9,-14,2700);cheep(119.42,-4);P(filt(noise(.3),700,5000)*np.exp(-T(.3)*9),119.42+.0,-14);imp(119.40,-6,52,1.2);fireb(119.45,120.9,-15);gold(119.45,-12,0);cryb(119.9,1.0,-22,760);imp(120.90,-3,38,1.4)
for ln in WHL:wh(ln+.03,.30,-10,250,4200)
C=lambda ns,a,d,db:put(mus,pad(ns,d,1900,.5,.9),a,db)
C([45,52,57,60],5.2,2.6,-15);C([48,55,60,64,67],22.0,1.4,-16);C([53,57,60,64],34.9,3.0,-16);C([45,50,57,60],49.6,2.4,-15);C([45,52,57,60],79.9,4.0,-14);C([41,48,53,57,60],83.4,3.0,-14);C([43,50,55,59,62],86.0,2.6,-14);C([48,55,60,64,67,72],90.4,3.6,-8);C([53,57,60,65,69,72],94.1,3.0,-8);C([55,59,62,67,71],96.9,2.8,-9);C([48,55,60,64,67],99.9,2.6,-10);C([45,52,57,60,64],104.0,4.0,-15);C([41,48,53,57],108.0,2.6,-13);C([43,50,55,58],110.3,2.6,-13);C([48,52,55,60,64],114.6,3.0,-11);C([53,57,60,64,69],117.0,3.8,-11)
# ---- series music, loud, but gone before every big hit
b=load('/home/claude/kx7-studio/assets/bg_music.mp3');print('musique',len(b)/SR);m=np.zeros((N,2))
q=0;xf=int(.4*SR)
while q<N:
    s=b.copy();s[:xf]*=np.linspace(0,1,xf)[:,None];s[-xf:]*=np.linspace(1,0,xf)[:,None];n=min(len(s),N-q);m[q:q+n]+=s[:n];q+=len(s)-xf
g=np.interp(np.arange(N)/SR,*zip(*[(0,1.0),(5.1,1.0),(5.25,.25),(7.7,.25),(7.86,.95),(21.9,.95),(22.1,.4),(23.2,.35),(23.33,0),(24.35,0),(24.4,1.0),(34.8,1.0),(35.0,.4),(37.9,.4),(38.05,1.15),(40.3,1.1),(40.45,.35),(41.12,0),(46.2,0),(46.4,.6),(48.6,.45),(51.9,.4),(52.0,.3),(53.1,.0),(56.4,.35),(56.9,0),(60.4,0),(60.5,1.0),(63,.9),(64.0,.5),(64.68,1.2),(70.1,1.2),(70.2,.15),(71.4,.2),(76.7,.5),(79.0,.8),(79.12,0),(90.38,0),(90.42,1.25),(99.6,1.25),(101,.8),(102.4,.55),(105.8,.35),(108,.12),(112.7,.12),(112.85,.45),(114.55,.5),(114.66,.9),(118.2,.9),(119.3,.5),(119.42,.8),(120.88,.8),(120.92,0),(140,0)]))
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
for a,c in((23.24,23.32),(41.04,41.13),(43.95,44.12),(79.05,79.12),(80.2,80.7),(88.60,88.68),(90.30,90.39),(119.30,119.39)):sil[int(a*SR):int(c*SR)]=0
h=np.hanning(1200);sil=np.convolve(sil,h/h.sum(),'same');vv=f[:,None]*(.13/vr);dk=np.zeros(N)
if os.path.exists('duck.json'):
    import json
    for x_,y_,z_ in json.load(open('duck.json')):dk[max(0,int((x_-.05)*SR)):int((y_+.03)*SR)]=-z_
    k_=np.hanning(4000);dk=np.convolve(dk,k_/k_.sum(),'same')
mx=(mx-vv)*(sil*10**(dk/20))[:,None]+vv
n=int(121.55*SR);k=int(.03*SR);mx=mx[:int(121.63*SR)];e=np.ones(len(mx));e[n:n+k]=np.linspace(1,.35,k);e[n+k:]=np.linspace(.35,0,len(mx)-n-k);mx*=e[:,None]
gc=np.interp(np.arange(len(mx))/SR,*zip(*[(0,1),(5.1,1),(5.3,3),(7.7,3),(7.9,1),(24.3,1),(24.4,1),(34.8,1),(35,4),(37.9,4),(38,1),(41.1,2.5),(42.2,3),(43,4),(44.1,4),(44.3,3),(45,5),(52,5),(54,3),(56.4,3),(60.4,1.5),(64.6,1),(70.1,1),(70.3,2),(71.4,6),(76.6,5),(76.8,1.5),(79.1,3),(79.6,3),(80.8,5.5),(88.4,4),(90.4,3),(96,2),(99.6,2),(101,4),(102.4,4),(108,5),(114.5,5),(114.7,4),(118.4,5),(119.3,2),(126,1)]));mx*=10**(gc/20)[:,None]
print('crete',np.abs(mx).max(),'sfx',np.abs(S_).max());mx*=.95/np.abs(mx).max()
with wave.open('mix.wav','wb') as w_:w_.setnchannels(2);w_.setsampwidth(2);w_.setframerate(SR);w_.writeframes((mx*32767).astype(np.int16).tobytes())
os.system("""L=$(ffmpeg -hide_banner -i mix.wav -af ebur128 -f null - 2>&1 | grep 'I:' | tail -1 | awk '{print $2}'); G=$(python3 -c "print(round(-14.6-($L),2))"); echo gain $G; ffmpeg -v error -y -i mix.wav -af "volume=${G}dB,alimiter=limit=0.84:attack=4:release=90:level=false" -ar 48000 final.wav; ffmpeg -hide_banner -i final.wav -af ebur128=peak=true -f null - 2>&1 | grep -E 'I:|LRA:|Peak:'""")
