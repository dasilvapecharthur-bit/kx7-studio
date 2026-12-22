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
# ---------------- MUSIC
B=60/126.; Cs=[(48,52,55),(45,48,52),(41,45,48),(43,47,50)]          # C Am F G
mel=[72,76,79,76,74,72,76,79, 81,79,76,72,74,76,72,69, 77,76,72,69,72,77,81,77, 79,78,79,74,71,74,79,83]
def groove(t0,t1,lv=0,drums=True,tr=0):
    n=int(round((t1-t0)/(B/2)))
    for i in range(n):
        t=t0+i*B/2;c=Cs[(i//8)%4];
        if t>=t1-.02: break
        if i%4==0: P(mus,bass(c[0]-12+tr),t,-13+lv)
        if i%4==2: P(mus,bass(c[0]-5+tr),t,-16+lv)
        if i%2: [P(mus,pizz(m+12+tr),t,-19+lv,.35*(-1)**k) for k,m in enumerate(c)]
        P(mus,pizz(mel[i%32]+tr) if (i//32)%2==0 else mar(mel[(i*3+5)%32]+tr),t,-15+lv,.15) if i%8 not in(3,7) else None
        if drums:
            if i%4==0: P(mus,kick(),t,-11+lv)
            if i%4==2: P(mus,clap(),t,-19+lv)
            P(mus,hat(),t,-27+lv,.3)
groove(0,18.15);groove(21.9,35.4,-1)
for k,(ch,t) in enumerate((((57,60,64),18.4),((53,57,60),19.9))): [P(mus,pizz(m+12,.8),t+.12*i,-15) for i,m in enumerate(ch)]
for t,ms in ((36.95,(45,57,60,64)),(38.4,(41,53,57,60)),(39.8,(43,55,59,62))): [P(mus,piano(m),t+.09*i,-13-i) for i,m in enumerate(ms)]
P(mus,pad((45,52,57,60),4.6,1500,.8,1.2),36.9,-20)
P(mus,pad((41,48,53,57,60),2.4,2200,.9,.8),40.9,-17);[P(mus,celesta(n2f(m)),41.1+.16*i,-19) for i,m in enumerate((72,77,81,84,89))]
groove(42.95,47.45,-4,False)
# growth build : epic, rising by tone
hits=[47.6,49.55,50.9,52.45,53.9,55.15,56.4]
for k,(t,ch) in enumerate(zip(hits,((48,55,60,64),(50,57,62,66),(52,59,64,68),(53,60,65,69),(55,62,67,71),(57,64,69,73),(48,60,64,67,72)))):
    d=(hits+[58.25])[k+1]-t;P(mus,pad(ch,d+.4,3200,.05,.4),t,-12);P(mus,strings_low(ch[0]-12,d),t,-15)
    for i in range(int(d/(B/2))):
        P(mus,kick(),t+i*B/2,-12 if i%2==0 else -17);P(mus,celesta(n2f(ch[(i*2)%len(ch)]+24),.8),t+i*B/2,-22,.4*np.sin(i))
        if i%4==2: P(mus,clap(),t+i*B/2,-16)
groove(58.25,59.85,1)
# stop -> silence, then dark
P(mus,pad((45,52,57,60),4.2,1300,1.2,1.2),61.2,-17);[P(mus,piano(m,2.),t,-14) for m,t in ((69,61.35),(68,61.95),(64,62.5),(57,63.1))]
def drone(t,d,m=33,db=-13): P(mus,filt(sum(np.sin(2*pi*n2f(m)*h*T(d)*(1+.001*np.sin(3*T(d))))/h for h in(1,1.5,2,2.02,3)),30,420)*E(d,1.,.6),t,db)
drone(62.4,8);[P(mus,boom(1.3,55),t,-10) for t in(64.38,65.6,66.95,67.92)];P(mus,sweep(180,900,1.6,1.5)*E(1.6,1.2,.03),67.2,-24);P(mus,boom(2.6,42),69.12,-4);P(mus,pad((33,39,45,51),2.2,1400,.02,1.4),69.12,-9)
drone(71.5,5.,32);P(mus,boom(2.4,40),73.95,-7);P(mus,pad((32,38,44,50,56),3.,1800,.04,1.6),74.55,-11)
for i in range(18): t=75.5+i*.52;(P(sfx,boom(.22,52),t,-14),P(sfx,boom(.2,46),t+.15,-17))
drone(75.6,10.,33,-14);[P(mus,celesta(n2f(m),1.6)[::1],t,-20) for m,t in((69,79.9),(70,80.6),(69,81.4),(64,82.5),(65,83.1),(64,83.7))];P(mus,sweep(200,1200,1.3,2)*E(1.3,1.1,.02),84.7,-23)
P(mus,boom(2.4,44),86.05,-5);P(mus,pad((33,40,45,48,52),2.4,1600,.4,.6),86.9,-14)
for t,ch,d in((88.95,(48,55,60,64,67),1.2),(90.15,(53,60,65,69,72),1.2)): P(mus,pad(ch,d+.3,3000,.08,.3),t,-12);[P(mus,celesta(n2f(m+12)),t+.1*i,-17) for i,m in enumerate(ch)]
P(mus,pad((32,38,44,50),2.,1500,.1,.6),91.32,-11);P(mus,slide(700,90,1.7),91.4,-20);[P(mus,pizz(m),93.3+B/2*i,-15) for i,m in enumerate((67,69,71,74,77))]
# ---------------- SFX
CU=[1.9,3.72,6.45,8.72,11.85,14.28,15.28,21.3,22.12,24.62,26.65,29.32,31.4,33.8,37.92,41.02,45.58,56.38,58.32,64.38,65.6,71.82]
for i,t in enumerate(CU): whx(.4,-17,t,.3*(-1)**i)
for t in(.25,.6,.95,1.3): P(sfx,pop(420+t*300),t,-17)
[step(t,-13) for t in(2.2,2.9)];P(sfx,pop(700),4.0,-15);[P(sfx,slide(1500,2100,.09),t,-24,.4) for t in(4.6,4.75,5.3,5.45)];P(sfx,pop(520),6.7,-16);P(sfx,pop(430),9.0,-15);[step(t,-14,75) for t in(9.4,10.3)];step(12.0,-10,45);step(13.0,-10,45)
P(sfx,filt(noise(1.6),300,5200)*np.exp(-((T(1.6)-.25)/.35)**2),15.35,-12);[P(sfx,pop(300+80*(i%5)),15.8+.17*i,-23,.5*np.sin(i)) for i in range(13)];q=slide(900,620,.14);[P(sfx,np.sign(q)*abs(q)**.4,t,-22,.4) for t in(16.9,17.15)]
P(sfx,slide(1500,190,.75),18.2,-17);whx(.9,-11,18.6);P(sfx,pop(260),19.05,-13);[P(sfx,celesta(n2f(m)),21.35+.08*i,-19) for i,m in enumerate((79,84,88))];P(sfx,pop(380),23.75,-15)
for i in range(9): P(sfx,filt(noise(.16),300,1800)*np.exp(-((T(.16)-.06)/.04)**2),24.7+.21*i,-17)
P(sfx,wd:=filt(noise(2.),400,2000)*E(2.,.3,.5),24.65,-24);t=T(.3);[P(sfx,np.sin(2*pi*np.cumsum(430+60*np.sin(2*pi*22*t))/SR)*env(len(t),.05,.1),x,-21) for x in(25.0,25.5)]
[P(sfx,slide(700,1100,.1),26.8+.35*i,-24) for i in range(4)];P(sfx,boom(.4,120),28.45,-9);P(sfx,clap(),28.45,-11)
[P(sfx,pop(600+100*i),29.5+.3*i,-22) for i in range(4)];[P(sfx,pop(900+40*(i%9)),31.5+.055*i,-27,.3*np.sin(i)) for i in range(21)];P(sfx,slide(180,900,.85),32.78,-15);step(33.55,-8);P(sfx,filt(noise(.8),500,2500)*E(.8,.2,.3)*(.5+.5*np.sign(np.sin(2*pi*23*T(.8)))),34.0,-24)
P(sfx,sweep(900,140,.42)*E(.42,.05,.05),36.3,-17);step(36.72,-3,55);P(sfx,filt(noise(.35),500,5000)*np.exp(-T(.35)*11),36.72,-10);[step(38.15+.714*i,-11-2*i,60) for i in range(2)]
P(sfx,filt(noise(1.7),2500,9000)*E(1.7,.4,.5),39.35,-31);[P(sfx,slide(1900+300*(i%3),2500,.08),41.3+.23*i,-27,.5*np.sin(i*2)) for i in range(7)];P(sfx,pop(300),44.0,-15);P(sfx,slide(300,700,.2),46.55,-19)
for t in(47.92,48.42,48.92): P(sfx,slide(200+(t-47.9)*160,520+(t-47.9)*200,.22),t,-15);step(t+.12,-12,90)
P(sfx,slide(150,800,.65),49.6,-14);step(50.2,-6,50);P(sfx,crowd(1.2,1.2,3),49.7,-19);P(sfx,slide(130,850,.9),50.95,-14);step(51.8,-6,45);P(sfx,slide(110,900,.85),52.45,-14);step(53.25,-4,40)
P(sfx,crowd(2.6,1.,1),53.8,-13);P(sfx,crowd(3.6,1.1,2),56.2,-12);P(sfx,boom(1.6,48),56.4,-7);[P(sfx,filt(noise(.5),1500,7000)*np.exp(-T(.5)*9),t,-19,p) for t,p in((56.5,-.6),(56.9,.6),(57.5,0))]
t=T(.42);scr=filt(noise(.42),400,4200)*np.abs(np.sin(2*pi*(3+9*t)*t))*env(len(t),.01,.05);P(sfx,scr,59.82,-9);wind=filt(noise(4.5),200,900)*(.6+.4*np.sin(2*pi*.3*T(4.5)))*E(4.5,.8,1.2);P(sfx,wind,60.1,-25)
P(sfx,slide(520,380,.5)*(1+.3*np.sin(2*pi*9*T(.5))),61.6,-27);[P(sfx,filt(noise(.12),1200,6000)*np.exp(-T(.12)*30),t,-15) for t in(64.4,64.75,65.1,65.6,66.0,66.3)];P(sfx,boom(1.2,60),70.35,-9);whx(1.1,-12,72.4)
for x in(77.56,77.88,78.2,78.5,78.73): knock(x,-7)
P(sfx,filt(noise(.5),300,2400)*E(.5,.15,.25),79.03,-13);P(sfx,whoosh(.7,150,2000,.4),79.0,-14);P(sfx,pop(700),80.55,-18);P(sfx,slide(900,900,.05),82.5,-30);P(sfx,boom(.8,50),83.08,-13)
P(sfx,crowd(.8,.4,6),87.4,-24);P(sfx,crowd(2.6,1.1,7),88.9,-13);P(sfx,slide(250,700,.3),89.4,-16);P(sfx,slide(300,950,.35),90.1,-15);[P(sfx,celesta(n2f(m)),90.1+.07*i,-17) for i,m in enumerate((76,79,84,88,91))];step(91.45,-7,45);whx(.6,-12,93.25)
sfx,mus=rev(sfx,ROOM,.14),rev(mus,HALL,.16)
for q in(sfx,mus): m=len(q)-N;q[:m]+=q[N:N+m]
sfx,mus=sfx[:N],mus[:N]
v=load('voice.wav');v=np.pad(v,((0,max(0,N-len(v))),(0,0)))[:N];v=filt(v,85);v+=.15*filt(v,3500,9000);r_=lambda x:np.sqrt(np.mean(x[np.abs(x).sum(1)>1e-3]**2));v*=10**(-17/20)/r_(v)
W_=json.load(open('words.json'));seg=[];a=W_[0]['start']
for x,y in zip(W_,W_[1:]+[None]):
    if y is None or y['start']-x['end']>.28: seg.append((a,x['end']));a=y and y['start']
g=np.ones(N)
for a,b in seg: i,j=int(max(0,a-.05)*SR),int((b+.08)*SR);q=v[i:j];q=q[np.abs(q).sum(1)>.02];g[i:j]=np.clip(10**(-16/20)/np.sqrt(np.mean(q**2)),.7,4.2) if len(q)>500 else 1
k=int(.05*SR);g=np.convolve(np.pad(g,k,'edge'),np.ones(2*k+1)/(2*k+1),'valid')[:N];v*=g[:,None]
e=np.sqrt(np.convolve(v[:,0]**2,np.ones(960)/960,'same'));sp=np.convolve((e>.012).astype(float),np.hanning(12000)/np.hanning(12000).sum(),'same')[:,None]
mx=v+mus*1.1*(1-.36*sp)+sfx*1.05*(1-.25*sp);mx/=max(1,np.abs(mx).max()/.98)
with wave.open('mix_raw.wav','wb') as w: w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mx*32767).astype(np.int16).tobytes())
for a in range(0,94,6):
    i=slice(a*SR,(a+6)*SR);G=sp[i][:,0]>.9;d=lambda x:20*np.log10(np.sqrt(np.mean(filt(x[i],300,3500)[G]**2))+1e-9);print(a,'voix',round(d(v),1),'mus',round(d(mus*.6*(1-.36*sp)),1),'sfx',round(d(sfx*.85),1))
