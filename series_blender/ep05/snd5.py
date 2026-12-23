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
# ---- beds
w=lambda a,b,db,lo=160,hi=800:P(filt(noise(b-a),lo,hi)*env(int((b-a)*SR),.3,.4)*(.65+.35*np.sin(2*pi*.27*T(b-a))),a,db)
w(0,12.2,-27);w(16,22,-26);w(44.4,51,-25,150,900);w(97,120,-28);w(120,137,-30)
# 0 helmets
for i in range(7):P(bell([660,740,880,990,1175,1320,1480][i],1.1),.22+i*.24,-25+i*.6,.5-.15*i)
wh(.45,1.1,-13);wh(1.8,1.2,-16,150,1800)
u=T(1.14);P(filt(noise(1.14),40,1400)*np.interp(u,[0,.15,.9,1.14],[0,1,.6,.35])+.6*sweep(60,95,1.14),2.40,-13);P(filt(noise(.09),900,7000)*np.exp(-T(.09)*50),3.53,-15);P(bell(1400,1.8),3.53,-26)
hiss(6.0,.25,-28);knock(6.22,-22,520);P(np.sin(2*pi*1180*T(.09))*env(int(.09*SR),.005,.03),6.34,-27)
steps(7.42,9.55,pi/13,-17);wh(8.62,.35,-16);wh(11.0,.8,-24,150,1200);P(bell(1760,2.),11.4,-31)
for t,f in((12.2,1.),(13.42,1.19),(14.7,1.42)):wh(t,.4,-11,250,5000);P(sweep(260*f,620*f,.16)*env(int(.16*SR),.01,.08),t+.02,-15);P(bell(392*f,1.6),t+.05,-17)
for k in range(9):P(np.sin(2*pi*(900+k%2*260)*T(.03))*np.exp(-T(.03)*90),12.2+k*.42,-25)
P(filt(noise(1.3),1200,9000)*env(int(1.3*SR),.05,.15),13.42,-21)
crowd(16.1,17.3,9,-12,'laugh',4);wh(17.15,.3,-17)
u=T(.42);P(filt(noise(.42),300,2600)*(.5+.5*np.sin(2*pi*13*u))**2,17.2,-19);u=T(.38);ph=np.cumsum(np.interp(u/.38,[0,.25,1],[900,1500,1050]))/SR;P(filt(2*(ph%1)-1,900,4200)*env(len(u),.03,.12),18.32,-20)
riser(19.6,20.55,-20,600,5000);P(sum(np.sin(2*pi*f*T(1.1)) for f in(880,1320,1762))*(T(1.1)/1.1)**2*env(int(1.1*SR),.1,.05),19.5,-24)
riser(20.55,22.62,-7,60,3000,1.7);u=T(2.05);P(sweep(48,120,2.05,1.6)*(u/2.05)**1.3,20.57,-10);wh(22.35,.5,-7,200,6000)
imp(22.82,-3,42,2.2);wh(23.1,1.3,-10,90,1500);hum(22.9,29.4,58,-23,5);hiss(22.95,1.4,-18)
servo(24.35,.95,-13);imp(25.24,-11,75,.5);hiss(24.4,1.3,-17);P(filt(noise(.4),600,3000)*env(int(.4*SR),.15,.2),25.75,-26)
[ (imp(26.45+i*.63,-13,62,.4),knock(26.45+i*.63,-20,160)) for i in range(2)];wh(27.75,.6,-12);imp(28.0,-14,50,1.)
steps(28.52,28.95,pi/16,-16);knock(28.95,-11,120);hiss(28.97,.25,-20)
wh(29.45,.5,-9,300,6000);crowd(29.45,33.7,46,-9,'cheer',7);crowd(33.7,37.55,22,-17,'cheer',9)
for i in range(8):drum(30.72+i*.30,-9 if i%2==0 else -13);snare(30.72+i*.30+.15,-15);i%2 or snare(30.72+i*.30+.075,-20)
for k,(t,m) in enumerate(((30.72,67),(31.02,67),(31.17,67),(31.32,72),(31.92,76),(32.22,72))):
    d=.26 if k<3 else .5;P(sum(filt(sum(np.sin(2*pi*n2f(m+q)*h*T(d)+h*.2)/h for h in range(1,9)),200,3400) for q in(0,-5,-8))*env(int(d*SR),.02,.10),t,-13)
wh(31.88,.3,-14);wh(33.82,.4,-18);[knock(35.45+i*.24,-20,110) for i in range(2)];crowd(36.35,37.6,34,-8,'laugh',12)
# night home
hum(37.62,44.4,49,-25,.7);[ (P(np.sin(2*pi*(2100 if i%2 else 1700)*T(.02))*np.exp(-T(.02)*200),37.75+i*.5,-23)) for i in range(13)]
for a,b in((39.58,39.66),(39.98,40.26)):P(filt(np.sign(np.sin(2*pi*100*T(b-a))),200,5000),a,-19)
for t in(41.05,41.32):tink(t,-23,3100)
wh(42.2,.4,-22);tink(42.62,-15,2700);crackk(43.04,-8);tink(43.05,-9,1900)
for i in range(5):P(filt(noise(.08),500,5000)*np.exp(-T(.08)*32),43.14+i*.185,-13-i);tink(43.15+i*.185,-19-i,2300+200*i)
P(sweep(260,90,.2)*env(int(.2*SR),.03,.08),44.05,-15)
wh(45.75,1.1,-9,150,2600);imp(46.25,-13,40,1.6);[hiss(47.3+i*.357,.2,-25) for i in range(4)];wh(48.7,.8,-13)
for q in(.95,1.25,1.55):P(bell(1568,2.6),48.36+q,-12);P(sweep(70,50,.5)*np.exp(-T(.5)*6),48.36+q,-16)
P(filt(noise(.45),700,4200)*env(int(.45*SR),.2,.12),50.22,-19)
wh(51.0,.45,-12);steps(51.0,51.8,pi/9,-18)
wh(52.5,.7,-11,300,7000);[P(bell(f,2.6),52.55+i*.13,-21) for i,f in enumerate((523,659,784,1047))]
for q in(.18,.50,.82):tink(54.68+q,-9)
P(filt(noise(.12),200,1600)*np.exp(-T(.12)*25),56.55,-17);beat(56.62,-8);beat(57.25,-9)
for q in(.42,.74,1.06):knock(57.90+q,-9)
hum(59.4,69.1,41,-23,.5);stretch(60.8,61.95,-21,40,75)
hiss(63.1,.2,-25);u=T(1.5)
r=np.random.RandomState(8)
for i in range(16):d=r.uniform(.07,.16);P(filt(noise(d),150,r.uniform(500,1700))*env(int(d*SR),.03,.05)*(1+np.sin(2*pi*r.uniform(18,40)*T(d))),66.1+i*.10+r.uniform(0,.04),-14-r.uniform(0,6))
P(moo(1.5,58),66.1,-17);imp(67.90,-5,46,1.4);P(sum(np.sin(2*pi*f*T(1.1)) for f in(1244,1318,1396))*np.exp(-T(1.1)*3.5),67.90,-15);wh(67.95,.35,-12);P(filt(noise(.35),700,4500)*env(int(.35*SR),.12,.1),68.0,-17)
# medal
wh(69.35,1.1,-9,200,5000);crowd(69.2,73.5,50,-9,'cheer',21)
for k,(t,m) in enumerate(((69.25,67),(69.45,72),(69.65,76),(69.85,79),(70.35,76),(70.6,79))):d=.2 if k<3 else .5;P(sum(filt(sum(np.sin(2*pi*n2f(m+q)*h*T(d)+h*.2)/h for h in range(1,9)),200,3400) for q in(0,-5,-8))*env(int(d*SR),.02,.10),t,-13)
tink(70.88,-12,1650);steps(72.42,73.2,pi/11,-15);wh(73.5,.4,-13);wh(74.72,.3,-11);P(filt(noise(.10),250,1200)*np.exp(-T(.1)*30),76.75,-24)
crowd(77.2,79.2,95,-5,'laugh',31);wh(77.8,.25,-17);wh(78.42,.25,-17)
hum(79.2,87.03,44,-19,.6);hiss(79.3,.5,-22);stretch(80.6,81.2,-17,45,80,2);stretch(82.2,83.95,-13,50,120,3);stretch(84.15,85.4,-12,70,150,4);stretch(85.55,86.95,-10,80,230,6);riser(84.5,87.03,-15,80,1400,2.)
[P(filt(noise(.02),2500,9000)*np.exp(-T(.02)*200),82.3+i*.13,-20,(-1)**i*.7) for i in range(36)];tink(86.95,-13,2900)
# out of the body
for q in(.06,.30,.55,.80):crackk(87.90+q,-4)
hum(88.0,92.2,73,-15,11);riser(88.1,90.0,-14,200,3000);P(vox(330,.7,AH,.03,.3)*env(int(.7*SR),.05,.2),89.12,-13)
u=T(1.3);P(filt(noise(1.3),500,6500)*(.55+.45*np.sign(np.sin(2*pi*np.cumsum(np.interp(u,[0,1.3],[24,70]))/SR)))*env(len(u),.05,.1),90.05,-10);P(moo(1.2,48),90.3,-9)
imp(91.38,-7,60,.8);wh(91.45,.7,-9,100,2500)
imp(92.48,0,34,3.4);P(filt(noise(2.6),60,2400)*np.exp(-T(2.6)*2.2),92.48,-3);P(filt(noise(.3),1500,9000)*np.exp(-T(.3)*16),92.48,-5)
P(whale([(0,60),(.3,190),(.7,150),(1,95)],3.4,1.,11,2200),93.0,-5);crowd(92.7,94.6,30,-13,'scream',5);glass(94.05,60,-5);imp(94.05,-8,60,.8)
P(whale([(0,45),(.4,110),(1,52)],3.4,.8,11,1500),94.7,-5);hum(94.6,99.8,36,-12,.9);wh(96.95,.7,-9);tink(97.35,-12,1100)
crowd(97.98,100.6,52,-8,'scream',17);[steps(97.98+o,100.4,pi/14,-19-i) for i,o in enumerate((0,.05,.11))];wh(98.9,.4,-12);[wh(99.9+i*.22,.25,-13,300,5000,(-1)**i*.7) for i in range(6)]
[beat(t,-9) for t in(100.75,101.6,102.5,103.35)];hum(101.4,106.55,39,-15,.8);P(whale([(0,50),(.5,62),(1,44)],3.0,.7,9,700),103.4,-14)
[P(filt(noise(.03),2500,8000)*np.exp(-T(.03)*160),105.4+i*.18,-26) for i in range(4)]
u=T(1.5);P(filt(noise(1.5),90,900)*env(len(u),.3,.9),107.8,-11);P(whale([(0,58),(.4,50),(1,40)],1.5,1.,7,500),107.8,-13)
wh(110.1,1.7,-11,60,900);P(moo(1.8,40),109.5,-14);hum(109.3,117.2,46,-25,.4)
for q in(.22,.62,1.02):tink(112.36+q,-5,1750);P(sweep(95,50,.4)*np.exp(-T(.4)*9),112.36+q,-9)
imp(115.08,-12,52,1.);[beat(t,-7) for t in(115.5,116.35,118.1,119.0)]
[P(bell(f,3.2),115.15+i*.12,-15) for i,f in enumerate((392,494,587,784))]
[P(celesta(f,2.4),117.35+i*.31,-15) for i,f in enumerate((784,784,784,1175,988,784))]
wh(120.2,.6,-7);wh(121.0,.8,-9,300,6000);imp(121.45,-9,40,2.)
hum(121.4,133.0,55,-19,.35);hum(124.9,133,82.5,-22,.5)
for i in range(46):P(bell(rg.choice([1175,1318,1568,1760,2093,2349]),2.),121.5+i*.12,-27+rg.uniform(-4,3),rg.uniform(-.9,.9))
[servo(127.68+i*.05,.7,-17) for i in range(3)];wh(128.9,.5,-11);[hiss(129.5+i*.4,.22,-18) for i in range(9)]
for i in range(34):P(filt(noise(.022),1200,7000)*np.exp(-T(.022)*170),131.75+i*.031,-15-rg.uniform(0,4))
tink(132.8,-15,1300)
for q in(2.72,3.02,3.32):tink(133.08+q,-4)
# ---- soft chords where the heart is
C=lambda ns,a,d,db:put(mus,pad(ns,d,1900,.5,.9),a,db)
C([48,55,64,67],52.4,2.8,-17);C([45,52,60,64],55.0,3.0,-17);C([43,50,59,62,67],114.9,2.8,-14);C([48,55,64,67,71],117.2,3.0,-13);C([45,57,60,64],119.9,2.0,-15)
C([41,53,57,60,64],121.4,3.6,-13);C([43,55,59,62,67],124.8,3.2,-12);C([45,52,57,60,64],127.7,3.8,-12);C([44,51,56,59,63],131.3,5.0,-13)
# ---- series music, loud, but gone before every big hit
b=load('/home/claude/kx7-studio/assets/bg_music.mp3');print('musique',len(b)/SR);m=np.zeros((N,2))
q=0;xf=int(.4*SR)
while q<N:
    s=b.copy();s[:xf]*=np.linspace(0,1,xf)[:,None];s[-xf:]*=np.linspace(1,0,xf)[:,None];n=min(len(s),N-q);m[q:q+n]+=s[:n];q+=len(s)-xf
g=np.interp(np.arange(N)/SR,*zip(*[(0,.9),(11,.9),(19.1,.9),(19.4,.45),(20.5,.8),(22.55,.9),(22.62,0),(22.80,0),(22.85,.8),(26.2,.6),(29.4,.7),(29.5,1.05),(33.7,1.05),(33.9,.35),(35.2,.5),(37.55,.9),(37.62,0),(44.3,0),(44.6,.55),(48.3,.8),(49.1,.25),(50.1,.25),(50.4,.7),(52.4,.5),(52.6,.30),(57.7,.30),(58,.55),(62.2,.5),(62.5,0),(69.15,0),(69.2,1.1),(73.4,1.1),(75.9,.9),(76.28,0),(79.4,0),(79.8,.45),(82,.55),(86.9,.85),(87.03,0),(92.45,0),(92.5,1.1),(97.9,1.2),(100.5,1.1),(101.4,.6),(105.5,.6),(106.5,.4),(106.62,0),(119.9,0),(121.4,.6),(125,.95),(131,1.0),(133,.8),(135.6,.55),(135.75,0),(140,0)]))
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
for a,c in((22.62,22.80),(76.35,76.70),(87.08,87.94),(92.22,92.455),(107.35,107.70)):sil[int(a*SR):int(c*SR)]=0
h=np.hanning(1200);sil=np.convolve(sil,h/h.sum(),'same');vv=f[:,None]*(.13/vr);mx=(mx-vv)*sil[:,None]+vv
n=int(137.0*SR);k=int(.03*SR);mx=mx[:int(137.36*SR)];e=np.ones(len(mx));e[n:n+k]=np.linspace(1,.35,k);e[n+k:]=np.linspace(.35,0,len(mx)-n-k);mx*=e[:,None]
gc=np.interp(np.arange(len(mx))/SR,*zip(*[(0,-1.5),(19,-2),(20.5,0),(22.6,0),(22.85,2.5),(24.2,0),(29.4,0),(29.5,1.5),(37.5,1.5),(37.7,-4),(44.3,-4),(46,-2.5),(62,-3),(62.5,-4.5),(67.8,-4),(67.9,1.5),(69.2,1.5),(76.3,2),(77.2,2.5),(79.1,0),(80,-2),(87,-.5),(87.9,1),(92.2,1),(92.45,5),(97,4.5),(100,3),(101.5,-1),(105,0),(106.6,-3),(112,-3),(114.5,-3),(121,-1.5),(125,1),(132,1.5),(133,-1),(140,-1.5)]));mx*=10**(gc/20)[:,None]
print('crete',np.abs(mx).max(),'sfx',np.abs(S_).max());mx*=.95/np.abs(mx).max()
with wave.open('mix.wav','wb') as w_:w_.setnchannels(2);w_.setsampwidth(2);w_.setframerate(SR);w_.writeframes((mx*32767).astype(np.int16).tobytes())
os.system("""L=$(ffmpeg -hide_banner -i mix.wav -af ebur128 -f null - 2>&1 | grep 'I:' | tail -1 | awk '{print $2}'); G=$(python3 -c "print(round(-14.6-($L),2))"); echo gain $G; ffmpeg -v error -y -i mix.wav -af "volume=${G}dB,alimiter=limit=0.84:attack=4:release=90:level=false" -ar 48000 final.wav; ffmpeg -hide_banner -i final.wav -af ebur128=peak=true -f null - 2>&1 | grep -E 'I:|LRA:|Peak:'""")
