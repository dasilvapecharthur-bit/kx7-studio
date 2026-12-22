from synth import *; import json,wave
def P(b,x,t,db=-12,pan=0.): put(b,x,t%D,db,pan)
def E(d,a,r): return env(int(d*SR),a,r)
def pizz(m,d=.55): t=T(d);f=n2f(m);return sum(np.sin(2*pi*f*h*t*(1+.0004*h*h))*np.exp(-t*(6+3.2*h))/h**1.1 for h in range(1,9))*env(len(t),.001,.05)+.15*filt(noise(d),1500,5000)[:len(t)]*np.exp(-t*120)
def mar(m,d=.7): t=T(d);f=n2f(m);return (np.sin(2*pi*f*t)*np.exp(-t*7)+.35*np.sin(2*pi*4*f*t)*np.exp(-t*20))*env(len(t),.001,.05)
def bass(m,d=.35): t=T(d);f=n2f(m);return np.tanh(1.6*(np.sin(2*pi*f*t)+.4*np.sin(4*pi*f*t))*np.exp(-t*4))*env(len(t),.004,.06)
def kick(): t=T(.28);return np.sin(2*pi*np.cumsum(46+110*np.exp(-t*34))/SR)*np.exp(-t*13)
def clap(): t=T(.18);return filt(noise(.18),900,5200)*(np.exp(-t*30)+.6*np.exp(-np.abs(t-.012)*300))
def hat(d=.05): return filt(noise(d),7000)*np.exp(-T(d)*90)
def piano(m,d=2.4): t=T(d);f=n2f(m);return sum(np.sin(2*pi*f*h*t*(1+.0003*h*h))*np.exp(-t*(1.1+.7*h))/h**1.35 for h in range(1,10))*env(len(t),.003,.2)
def crowd(d,bright=1.,seed=0):
    r=np.random.RandomState(seed);t=T(d);o=np.zeros(len(t))
    for i in range(26):
        f=r.uniform(170,420)*(1+.12*np.sin(2*pi*r.uniform(.6,2)*t+r.uniform(0,6)))*(1+.15*np.exp(-t*3));ph=2*pi*np.cumsum(f)/SR;s=sum(np.sin(h*ph)/h**.8 for h in range(1,9));o+=s*(.6+.4*np.sin(2*pi*r.uniform(2,5)*t+r.uniform(0,6)))
    return (filt(o,500,1100)+.7*bright*filt(o,1600,2900)+filt(noise(d),800,4500)[:len(t)]*6)*env(len(t),.15,.4)
def slide(a,b,d): t=T(d);x=sweep(a,b,d,.8);return (x+.3*np.sign(x)*abs(x)**.6)*env(len(t),.02,.08)
def whx(d=.45,db=-15,t=0,p=0): P(sfx,whoosh(d,300,3400,.55),t-d*.5,db,p)
def step(t,db=-10,f=60): P(sfx,boom(.6,f),t,db);P(sfx,filt(noise(.15),100,900)*np.exp(-T(.15)*22),t,db-5)
def knock(t,db=-9): x=np.sin(2*pi*210*T(.09))*np.exp(-T(.09)*55)+.6*filt(noise(.09),500,2600)*np.exp(-T(.09)*90);P(sfx,x,t,db)
def drone(b,t,d,m=33,db=-15): P(b,filt(sum(np.sin(2*pi*n2f(m)*h*T(d)*(1+.0015*np.sin(2.3*T(d)+h)))/h for h in(1,1.06,1.5,2,2.03,3)),30,480)*E(d,min(1.2,d/3),min(1.,d/3)),t,db)
def shriek(d=1.4,f=900,seed=0):      # strings cluster
    r=np.random.RandomState(seed);t=T(d);o=0
    for i in range(9): f0=f*(1+.045*i)*(1+.012*np.sin(2*pi*(5+i*.4)*t+i));ph=2*pi*np.cumsum(f0*np.ones(len(t)))/SR;o=o+sum(np.sin(h*ph)/h for h in range(1,7))
    return filt(o,500,6500)*env(len(t),.015,d*.5)
def groan(d=2.,f=62,br=1100):         # monster voice
    t=T(d);p=f*(1+.25*np.sin(2*pi*.5*t+1)+.05*np.sin(2*pi*11*t));ph=2*pi*np.cumsum(p)/SR;s=np.tanh(1.8*sum(np.sin(h*ph+h)/h**.7 for h in range(1,16)))*(.7+.3*np.sin(2*pi*23*t));return (filt(s,60,br)+.35*filt(noise(d),500,2600)[:len(t)]*(.5+.5*np.sin(2*pi*17*t)))*env(len(t),.12*d,.35*d)
def breath(d=1.1): t=T(d);return filt(noise(d),700,4200)*np.sin(pi*t/d)**2
def crackle(d=.5): x=noise(d)*(rg.rand(int(d*SR))>.996);return filt(np.convolve(x,np.exp(-np.arange(400)/60),'same'),1200,9000)*np.exp(-T(d)*4)
def heart(t,db=-12): P(sfx,boom(.24,54),t,db);P(sfx,boom(.2,48),t+.17,db-4)
def rise(t0,d,db=-20,a=200,b=1500): P(sfx,(sweep(a,b,d,1.7)+.6*filt(noise(d),800,5000)[:int(d*SR)])*E(d,d*.92,.02),t0,db)
def cloth(t,db=-20): P(sfx,filt(noise(.55),500,3800)*np.exp(-((T(.55)-.2)/.12)**2),t,db)
def click(t,db=-15): P(sfx,filt(noise(.03),1500,8000)*np.exp(-T(.03)*160),t,db)
CU=[2.8,4.45,5.68,6.83,9.63,11.88,13.5,15.45,16.9,18.85,20.95,23.95,26.42,29.5,32.25,35.15,37.72,45.4,47.42,49.52,51.02,52.8,54.3,55.85,57,58.98,60.32,63.22,68.72,70.05]
for i,t in enumerate(CU): whx(.36,-21,t,.3*(-1)**i)
wind=filt(noise(75.),160,800)[:N]*(.55+.45*np.sin(2*pi*.107*np.arange(N)/SR));P(sfx,wind,0,-31)
def match(t): P(sfx,filt(noise(.22),1800,9000)*np.exp(-((T(.22)-.1)/.06)**2),t-.12,-14);P(sfx,filt(noise(.9),900,6000)*np.exp(-T(.9)*5),t,-16);P(sfx,crackle(.8),t+.1,-21)
def stomp(t,db=-4): P(sfx,boom(2.,38),t,db);P(sfx,filt(noise(.9),60,1400)*np.exp(-T(.9)*6),t,db-5);P(sfx,crackle(.6),t+.05,db-14)
def shine(t,db=-15): [P(sfx,bell(f,1.6),t+.035*i,db-i) for i,f in enumerate((660,880,1320,1760))]
def sting(t,db=-13,f=760,s=1): P(sfx,shriek(1.2,f,s),t,db);P(sfx,boom(1.8,44),t,db+7)
# hook
P(sfx,crackle(2.4),.1,-24);P(sfx,breath(1.),.6,-20);rise(1.2,1.4,-19);P(sfx,groan(1.4,48,600),1.3,-15);P(sfx,whoosh(.7,200,1700),2.1,-13);P(sfx,boom(1.4,46),2.62,-5);P(sfx,breath(.4),2.6,-15)
for i in range(6): click(2.85+.22*i,-9);P(sfx,boom(.35,80-4*i),2.85+.22*i,-15)
P(sfx,breath(.5),4.75,-11);P(sfx,filt(noise(.5),400,2500)*np.exp(-T(.5)*7),4.95,-17)
P(sfx,whoosh(.35,300,2600,.7),5.78,-12);P(sfx,filt(noise(.4),1800,9000)*np.exp(-T(.4)*13),6.1,-7);[P(sfx,bell(f,.6),6.1+.03*i,-18-i) for i,f in enumerate((2300,3100,3900))];P(sfx,boom(.8,70),6.1,-5)
drone(sfx,6.8,3.,29,-13)
for t in(7.3,9.0): P(sfx,filt(noise(1.5),90,900)*np.sin(pi*T(1.5)/1.5)**2,t,-14);P(sfx,groan(1.5,40,360),t,-19)
rise(9.7,.95,-20);sting(10.62,-12,740,1);P(sfx,boom(1.2,50),11.25,-9)
stomp(12.35,-5);stomp(13.2,-6);P(sfx,groan(1.6,52,900),12.7,-12);P(sfx,groan(1.7,44,700),14.0,-14);P(sfx,crackle(1.2),14.3,-21)
P(sfx,filt(noise(1.3),300,2200)*E(1.3,.4,.5),15.5,-23);P(sfx,breath(1.2),15.9,-17)
rise(16.9,.6,-19);P(sfx,filt(noise(1.),200,5000)*np.exp(-T(1.)*4),17.5,-10);sting(17.52,-12,830,2)
P(sfx,groan(1.6,56,800),19.3,-15);P(sfx,filt(noise(.8),200,2400)*np.exp(-T(.8)*5),19.3,-13);P(sfx,crackle(.8),19.4,-15);P(sfx,slide(900,300,.5),20.3,-22)
match(22.15);[heart(22.5+.5*i,-14) for i in range(3)];rise(22.0,.9,-23);sting(22.95,-14,900,3)
P(sfx,bell(98,4.),24.0,-12);P(sfx,bell(87,4.),25.7,-11);drone(sfx,24.,2.6,30,-18)
[P(sfx,pop(300+60*i),26.9+.22*i,-22) for i in range(4)];stomp(28.2,-12);P(sfx,groan(1.4,50,700),27.9,-18)
[P(sfx,filt(noise(.05),1500,5000)*E(.05,.01,.02),30.3+.14*i,-30) for i in range(12)];P(sfx,boom(.7,80),31.1,-15)
[P(sfx,celesta(f,1.4),32.4+.42*i,-24) for i,f in enumerate((784,659,523,587,659,523))]
P(sfx,breath(1.2),35.5,-20);P(sfx,breath(1.2),36.7,-20)
click(38.72,-7);shine(38.75,-15);P(sfx,crackle(.5),38.8,-22);P(sfx,groan(.8,46,600),39.45,-13);P(sfx,boom(1.4,44),39.5,-7)
P(sfx,whoosh(.45,200,1500,.8),40.4,-9);stomp(40.77,-1);stomp(41.2,-8);[P(sfx,filt(noise(.12),200,1500)*np.exp(-T(.12)*30),40.9+.09*i,-17) for i in range(8)]
P(sfx,filt(noise(1.2),150,5000)*(rg.rand(int(1.2*SR))*.6+.4)*E(1.2,.05,.6),41.7,-6);P(sfx,groan(1.1,66,1500),41.8,-8);P(sfx,crackle(1.),41.8,-9)
P(sfx,whoosh(.6,150,1800,.75),42.85,-8);P(sfx,boom(1.4,46),43.4,-4);P(sfx,crowd(1.1,1.2,5),43.6,-19);P(sfx,groan(1.6,58,1200),43.8,-10);P(sfx,sweep(120,420,1.4)*E(1.4,.5,.4),43.8,-20)
[step(45.45+.20*i,-19,90) for i in range(10)]
def zap(d=.35): x=np.sign(np.sin(2*pi*100*T(d)))*.4+noise(d);return filt(x,900,8000)*(rg.rand(int(d*50)+1).repeat(SR//50)[:int(d*SR)]>.45)*np.exp(-T(d)*3)
[P(sfx,zap(),45.5+.33*i,-20) for i in range(6)];P(sfx,filt(np.sign(np.sin(2*pi*50*T(4.))),40,600)*E(4.,.4,.4),45.4,-26)
P(sfx,filt(noise(.35),200,2400)*E(.35,.2,.05),48.02,-13);P(sfx,boom(1.6,52),48.42,-2);P(sfx,zap(1.),48.42,-9);P(sfx,bell(196,2.),48.42,-14)
P(sfx,sweep(60,420,1.5,1.3)*E(1.5,.9,.4),49.45,-15)
for i in range(9): P(sfx,boom(.5,90-5*i),49.6+.11*i,-11);click(49.6+.11*i,-10)
shine(50.5,-15);P(sfx,crowd(.7,1.,8),51.1,-24);click(51.05,-8)
P(sfx,groan(1.4,54,1100),53.1,-7);P(sfx,filt(noise(1.),80,1200)*E(1.,.3,.4),53.1,-14);stomp(53.95,-6)
for i in range(5): stomp(54.35+.331*i,-5+.6*i)
P(sfx,shriek(1.4,800,6),54.4,-19);P(sfx,crowd(1.4,1.2,9),54.4,-22);rise(54.6,1.2,-18)
P(sfx,groan(1.1,42,500),55.95,-18);[P(sfx,filt(noise(.12),300,1800)*np.exp(-T(.12)*28),56.05+.12*i,-20) for i in range(5)]
P(sfx,whoosh(.55,300,2400,.5),57.2,-11);P(sfx,boom(.5,95),57.62,-10);cloth(57.6,-12);shine(57.7,-17)
P(sfx,crowd(1.2,1.2,11),58.95,-17);shine(59.0,-15);[P(sfx,pop(420+60*i),59.05+.13*i,-21) for i in range(7)]
drone(sfx,60.4,5.,31,-19);[heart(63.6+.62*i,-14+i) for i in range(4)];rise(64.5,1.3,-21)
P(sfx,boom(2.4,36),65.96,-3);P(sfx,filt(noise(.5),60,900)*np.exp(-T(.5)*6),65.96,-7);sting(66.5,-9,620,12);P(sfx,boom(2.6,34),66.5,-2);P(sfx,groan(2.1,36,600),66.45,-7);drone(sfx,66.4,2.6,26,-11);P(sfx,filt(noise(.4),300,1600)*np.exp(-((T(.4)-.15)/.08)**2),67.2,-15)
P(sfx,groan(1.1,88,1700),69.0,-13)
P(sfx,groan(3.0,30,520),70.05,-5);P(sfx,boom(3.,32),70.1,-3);drone(sfx,70.,3.2,24,-10);P(sfx,boom(1.6,38),71.0,-4);sting(71.0,-12,540,15)
P(sfx,boom(.6,60),72.6,-9);click(72.6,-9);match(73.75);P(sfx,breath(.7),73.2,-17)
sfx=rev(sfx,HALL,.20);m=len(sfx)-N;sfx[:m]+=sfx[N:N+m];sfx=sfx[:N]
b=load('/home/claude/kx7-studio/assets/bg_music.mp3');rm=lambda x:np.sqrt(np.mean(x[np.abs(x).sum(1)>1e-3]**2));bg=b[:N].copy()
bl=np.where(np.abs(b).sum(1)>1e-3)[0][-1];k=int(3.*SR);x=np.linspace(0,1,k)[:,None];tail=b[bl-k:bl];bg[-k:]=bg[-k:]*np.sqrt(1-x)+tail*np.sqrt(x);bg*=10**(-21/20)/rm(bg)
lp=filt(bg.copy(),None,520,2)*1.7;a=np.zeros(N)            # muffled only on the scariest beats
for s,e in((10.6,11.9),(39.45,40.75),(65.9,67.9),(72.6,73.7)): a[int(s*SR):int(e*SR)]=1
q=np.hanning(int(.5*SR));a=np.convolve(a,q/q.sum(),'same')[:,None];bg=bg*(1-a)+lp*a*.9
v=load('voice.wav');v=np.pad(v,((0,max(0,N-len(v))),(0,0)))[:N];v=filt(v,85);v+=.15*filt(v,3500,9000);v*=10**(-17/20)/rm(v)
W_=json.load(open('words.json'));seg=[];s0=W_[0]['start']
for i,w in enumerate(W_):
    y=W_[i+1] if i+1<len(W_) else None
    if y is None or y['start']-w['end']>.28: seg.append((s0,w['end']));s0=y and y['start']
g=np.ones(N);vb=filt(v,300,3500)
for s,e in seg:
    i,j=int(max(0,s-.05)*SR),int((e+.08)*SR);z=vb[i:j];z=z[np.abs(z).sum(1)>.012]
    if len(z)>500: g[i:j]=np.clip(10**(-17.2/20)/np.sqrt(np.mean(z**2)),.6,7.)
k=int(.05*SR);g=np.convolve(np.pad(g,k,'edge'),np.ones(2*k+1)/(2*k+1),'valid')[:N];v*=g[:,None];v=np.tanh(v*1.1)/1.1
e=np.sqrt(np.convolve(v[:,0]**2,np.ones(960)/960,'same'));sp=np.convolve((e>.012).astype(float),np.hanning(12000)/np.hanning(12000).sum(),'same')[:,None]
mx=v+bg*(1-.30*sp)+sfx*.80*(1-.30*sp);mx/=max(1,np.abs(mx).max()/.98)
with wave.open('mix_raw.wav','wb') as w: w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mx*32767).astype(np.int16).tobytes())
B_=bg*(1-.30*sp)
for a_ in range(0,72,8):
    i=slice(a_*SR,(a_+8)*SR);G=sp[i][:,0]>.9;d=lambda x:round(20*np.log10(np.sqrt(np.mean(filt(x[i],300,3500)[G]**2))+1e-9),1);print(a_,d(v),d(B_),d(sfx*.8))
