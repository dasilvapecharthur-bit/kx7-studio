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
CU=[2.75,4.72,6.5,10.5,12.35,16.15,18.8,26.75,29.45,32.85,35.05,45.1,53.65,60.45,63.5,65.05,73.5,76.75,88.1]
for i,t in enumerate(CU): whx(.4,-19,t,.3*(-1)**i)
wind=filt(noise(96.),160,800)[:N]*(.55+.45*np.sin(2*pi*.11*np.arange(N)/SR)*np.sin(2*pi*.043*np.arange(N)/SR));P(sfx,wind,0,-31)
P(sfx,boom(1.6,46),0.02,-9);[cloth(t,-17) for t in(.1,.75,1.3)];P(sfx,breath(1.3),.35,-22);[P(sfx,filt(noise(.45),900,4200)*(.5+.5*np.sin(2*pi*7*T(.45)))*E(.45,.1,.15),t,-23) for t in(2.9,3.4,3.9,4.35)]
P(sfx,bell(1250,1.2),4.95,-20);P(sfx,bell(1460,1.),5.5,-22);P(sfx,boom(.6,95),4.75,-13);P(sfx,bell(420,1.4),5.75,-20)
[P(sfx,slide(700+90*i,420,.12),6.8+.5*i,-28) for i in range(4)];rise(7.8,1.4,-21);P(sfx,shriek(1.3,740,1),9.2,-15);P(sfx,boom(1.8,44),9.2,-6);P(sfx,crackle(.6),9.3,-19);P(sfx,breath(1.),9.6,-19)
P(sfx,boom(1.5,50),10.55,-9);[P(sfx,filt(noise(.35),1500,7000)*np.exp(-T(.35)*8),t,-25) for t in(11.4,11.8)];P(sfx,bell(98,4.),12.35,-10);P(sfx,bell(98,4.),14.3,-13);P(sfx,groan(1.7,52,700),14.4,-19)
P(sfx,filt(noise(1.),2500,6000)*E(1.,.2,.3),16.2,-34);[P(sfx,slide(1500,900,.05),16.4+.55*i,-30) for i in range(4)]
P(sfx,filt(noise(.4),1800,9000)*np.exp(-T(.4)*13),18.15,-6);[P(sfx,bell(f,.7),18.15+.03*i,-17-i) for i,f in enumerate((2300,3100,3900,2700,4400))];P(sfx,boom(1.,60),18.15,-8);P(sfx,crackle(.7),18.3,-15)
rise(20.3,1.0,-22);P(sfx,shriek(1.1,830,2),21.3,-15);P(sfx,boom(1.4,46),21.3,-8)
for t in(22.45+.52,22.45+1.14,22.45+1.76): click(t,-10);P(sfx,filt(noise(.2),80,300)*np.exp(-T(.2)*14),t,-14)
P(sfx,groan(1.6,58),23.0,-17);P(sfx,boom(1.4,48),24.5,-8);P(sfx,filt(noise(1.6),2000,8000)*E(1.6,.1,1.),24.6,-28)
[P(sfx,pop(260+40*i),30.4+.2*i,-24) for i in range(3)];P(sfx,boom(.7,80),31.2,-14)
for k in range(9): P(sfx,(np.sin(2*pi*(2100+180*(k%3))*T(.05))*E(.05,.01,.02)),32.9+.47*k,-33,.6*np.sin(k));P(sfx,(np.sin(2*pi*(2100+180*(k%3))*T(.05))*E(.05,.01,.02)),32.98+.47*k,-34,.6*np.sin(k))
P(sfx,whoosh(1.2,200,1800,.3),37.9,-15);P(sfx,boom(1.6,50),38.2,-9);P(sfx,filt(noise(.5),300,2600)*E(.5,.02,.03),38.95,-17);P(sfx,sweep(500,60,.7)*E(.7,.02,.4),39.3,-18)
for i,t in enumerate((41.3,41.48,41.64,41.8,41.95,42.08,42.2,42.34)): click(t,-9);P(sfx,boom(.5,70-3*i),t,-12)
P(sfx,sweep(320,40,1.2)*E(1.2,.02,.8),41.9,-16)
for i in range(7): heart(42.95+.62*i,-12)
P(sfx,crowd(1.7,1.1,3)*(.5+.5*np.sign(np.sin(2*pi*5.5*T(1.7))))[:int(1.7*SR)],45.35,-18)
P(sfx,boom(2.6,38),47.4,-6);drone(sfx,47.4,4.,29,-14);[P(sfx,sweep(700-60*i,240,.7)*E(.7,.1,.5),48.95+.28*i,-21,.5*np.sin(i)) for i in range(5)]
rise(49.9,1.35,-15);P(sfx,boom(3.,34),51.3,-3);P(sfx,groan(2.6,46,900),51.2,-8);P(sfx,shriek(2.,560,5),51.4,-15);P(sfx,boom(2.,40),52.45,-5)
for i in range(6): heart(53.7+.58*i,-13)
P(sfx,sweep(70,260,2.2,1.4)*E(2.2,1.,.5),55.5,-17);P(sfx,boom(1.8,42),57.16,-7);P(sfx,sweep(900,300,1.1)*E(1.1,.05,.8),58.4,-26)
drone(sfx,60.4,9.,30,-12);P(sfx,groan(2.4,50,800),61.6,-13);P(sfx,boom(1.6,44),62.55,-8);P(sfx,bell(87,4.),64.2,-10)
for i,t in enumerate((63.7,65.1,66.75,68.0)): P(sfx,boom(1.4,46),t,-9)
P(sfx,breath(1.2),65.3,-18);[P(sfx,filt(noise(.16),300,1600)*np.exp(-((T(.16)-.05)/.03)**2),66.9+.14*i,-22) for i in range(6)];[P(sfx,np.sin(2*pi*(900+130*(i%4))*T(.03))*np.exp(-T(.03)*120),68.1+.07*i,-23) for i in range(13)];rise(68.1,1.1,-17)
P(sfx,filt(noise(1.9),200,5500)*np.exp(-T(1.9)*2.2),69.3,-7);P(sfx,boom(2.2,40),69.35,-4);P(sfx,groan(1.7,64,1300),69.5,-10)
P(sfx,filt(noise(.9),250,4500)*np.exp(-T(.9)*6),71.28,-6);P(sfx,boom(1.6,46),71.28,-2);P(sfx,shriek(.9,980,7),71.0,-14);[P(sfx,filt(noise(.07),200,1500)*np.exp(-T(.07)*60),71.05+.13*i,-19) for i in range(18)]
for i,t in enumerate((71.95,72.3,72.65,73.0,73.35)): step(t,-6,48)
P(sfx,groan(1.7,70,1500),71.95,-9);drone(sfx,71.,6.,31,-13);P(sfx,breath(1.3),74.0,-13);P(sfx,filt(noise(.9),1800,5200)*(.5+.5*np.sin(2*pi*31*T(.9)))*E(.9,.1,.3),73.8,-23)
P(sfx,filt(noise(1.1),150,2600)*(rg.rand(int(1.1*SR))*.6+.4)*E(1.1,.05,.7),75.35,-8);P(sfx,boom(1.4,50),75.35,-6);P(sfx,crowd(.9,1.2,9),75.7,-19)
for i in range(16): heart(76.85+.66*i,-15 if i<7 else -12)
P(sfx,breath(.8),77.2,-21);P(sfx,breath(.8),78.4,-22);step(79.3,-15,44);step(79.75,-12,44);P(sfx,groan(.9,48,500),79.5,-22)
click(82.33,-9);P(sfx,sweep(900,120,.4)*E(.4,.01,.2),82.33,-18);rise(83.7,2.1,-19,150,1100);P(sfx,shriek(1.2,690,11),85.85,-13);P(sfx,boom(1.8,42),85.85,-6);P(sfx,breath(1.2),86.3,-15);P(sfx,shriek(.8,1050,12),87.4,-14);P(sfx,boom(1.2,48),87.4,-7)
drone(sfx,88.1,6.8,29,-13);[P(sfx,np.sin(2*pi*230*T(.09))*np.exp(-T(.09)*50)+.5*filt(noise(.09),500,3000)*np.exp(-T(.09)*80),t,-14) for t in(88.9,89.3)]
for t in(92.93,93.3,93.8): P(sfx,filt(noise(.28),900,6500)*np.exp(-((T(.28)-.09)/.06)**2),t,-10);P(sfx,boom(.7,60),t,-8)
rise(92.4,1.6,-17);P(sfx,shriek(.8,1100,14),93.98,-10);P(sfx,groan(.9,76,1700),93.95,-8);P(sfx,boom(1.6,44),94.02,-3);cloth(94.4,-9);P(sfx,whoosh(.6,200,1600),94.35,-11);cloth(95.4,-17);P(sfx,breath(1.),95.0,-20)
sfx=rev(sfx,HALL,.20);m=len(sfx)-N;sfx[:m]+=sfx[N:N+m];sfx=sfx[:N]
b=load('/home/claude/kx7-studio/assets/bg_music.mp3');rm=lambda x:np.sqrt(np.mean(x[np.abs(x).sum(1)>1e-3]**2));bg=b[:N].copy()
bl=np.where(np.abs(b).sum(1)>1e-3)[0][-1];k=int(3.*SR);x=np.linspace(0,1,k)[:,None];tail=b[bl-k:bl];bg[-k:]=bg[-k:]*np.sqrt(1-x)+tail*np.sqrt(x);bg*=10**(-21/20)/rm(bg)
lp=filt(bg.copy(),None,520,2)*1.7;a=np.zeros(N)            # muffled only on the scariest beats
for s,e in((42.1,42.95),(47.3,53.5),(82.3,85.8),(94.05,95.2)): a[int(s*SR):int(e*SR)]=1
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
i,j=int(50.9*SR),int(53.65*SR);ec=v[i:j].copy()             # the echo : deep + huge hall
idx=np.arange(0,len(ec)*1.0,.80);lo=np.stack([np.interp(idx,np.arange(len(ec)),ec[:,c]) for c in(0,1)],1)[:len(ec)];w=ec*.75+lo*.85;pad_=np.zeros((SR*4,2));wet=rev(np.concatenate([w,pad_]),HALL,1.1);v[i:j]=0;n_=min(len(wet),N-i);v[i:i+n_]+=wet[:n_]*.95
e=np.sqrt(np.convolve(v[:,0]**2,np.ones(960)/960,'same'));sp=np.convolve((e>.012).astype(float),np.hanning(12000)/np.hanning(12000).sum(),'same')[:,None]
mx=v+bg*(1-.30*sp)+sfx*.80*(1-.30*sp);mx/=max(1,np.abs(mx).max()/.98)
with wave.open('mix_raw.wav','wb') as w: w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mx*32767).astype(np.int16).tobytes())
B_=bg*(1-.30*sp)
for a_ in range(0,96,8):
    i=slice(a_*SR,(a_+8)*SR);G=sp[i][:,0]>.9;d=lambda x:round(20*np.log10(np.sqrt(np.mean(filt(x[i],300,3500)[G]**2))+1e-9),1);print(a_,d(v),d(B_),d(sfx*.8))
