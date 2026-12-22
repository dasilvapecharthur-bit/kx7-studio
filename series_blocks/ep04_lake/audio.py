from synth import *; import json,wave
W_=json.load(open('words.json'));nrm=lambda s:''.join(c for c in s.lower() if c.isalpha() or c=="'").strip("'")
def at(w,n=1,e=0):
    k=0
    for q in W_:
        if nrm(q['text'])==w:
            k+=1
            if k==n:return q['end' if e else 'start']
    raise SystemExit(('NOWORD',w,n))
def P(b,x,t,db=-12,pan=0.): put(b,x,t,db,pan)
def E(d,a,r): return env(int(d*SR),a,r)
def drop(t,db=-16,f=900): d=.35;u=T(d);P(sfx,np.sin(2*pi*np.cumsum(f*(1+1.3*u/d))/SR)*np.exp(-u*16),t,db)
def lap(t,d=2.2,db=-24): P(sfx,filt(noise(d),200,1500)*np.sin(pi*T(d)/d)**2*(.6+.4*np.sin(2*pi*1.3*T(d))),t,db)
def creak(t,db=-20,f=190,d=.7): u=T(d);x=np.sign(np.sin(2*pi*np.cumsum(f*(1+.35*np.sin(2*pi*1.1*u)+.05*rg.randn(len(u)).cumsum()/80))/SR));P(sfx,filt(x*(rg.rand(len(u))>.35),250,2200)*np.sin(pi*u/d)**1.5,t,db)
def step(t,db=-14,f=70): P(sfx,boom(.3,f),t,db);P(sfx,filt(noise(.09),200,2400)*np.exp(-T(.09)*40),t,db-3)
def knock(t,db=-6): x=np.sin(2*pi*150*T(.16))*np.exp(-T(.16)*32)+.7*filt(noise(.16),250,2200)*np.exp(-T(.16)*55);P(sfx,x,t,db)
def breath(t,d=1.1,db=-18): P(sfx,filt(noise(d),600,3800)*np.sin(pi*T(d)/d)**2,t,db)
def groan(t,d,f=34,db=-9,br=520): br=min(br,300);u=T(d);p=f*(1+.22*np.sin(2*pi*.27*u)+.10*np.sin(2*pi*.71*u+1));ph=2*pi*np.cumsum(p)/SR;s=sum(np.sin(h*ph+.6*np.sin(h*u*3))/h**.7 for h in range(1,16));P(sfx,filt(s*(1+.35*np.sin(2*pi*19*u)),24,br)*env(len(u),.25*d,.35*d),t,db)
def drone(t,d,m=26,db=-16): u=T(d);P(sfx,filt(sum(np.sin(2*pi*n2f(m)*h*u*(1+.002*np.sin(1.7*u+h)))/h for h in(1,1.06,1.5,2,2.03,3.02)),24,420)*E(d,min(1.4,d/3),min(1.,d/4)),t,db)
def rise(t1,d,db=-17,a=120,b=900): P(sfx,(sweep(a,b,d,2.)+.7*filt(noise(d),500,5000)[:int(d*SR)])*E(d,d*.95,.015),t1-d,db)
def heart(t,db=-11): P(sfx,boom(.26,52),t,db);P(sfx,boom(.22,46),t+.19,db-4)
def squeal(t,d=1.5,db=-17,f=600): # bowed metal
    u=T(d);P(sfx,filt(sum(np.sin(2*pi*f*r*u*(1+.012*np.sin(2*pi*(3+r)*u))+r)*w for r,w in((1,1),(1.06,.8),(1.52,.6),(2.11,.5),(2.87,.3))),350,6000)*env(len(u),.35*d,.4*d),t,db)
def whoosh_(t,db=-20,d=.45,p=0): P(sfx,whoosh(d,250,2600,.55),t-d*.5,db,p)
def splash(t,db=-12,d=1.6): P(sfx,filt(noise(d),250,6000)*np.exp(-T(d)*3.4)*np.minimum(1,T(d)*60),t,db)
def buoy(t,db=-22): P(sfx,bell(311,5.),t,db,.5)
end=N/SR
# beds : lake wind + water by scene
S0=[('lake',0,at('i',2)),('home',at('i',2),at('so',2)-.4),('night',at('so',2)-.4,at('i',9)-.1),('dawn',at('i',9)-.1,end)]
fl=[(at('flat',1),at('it',2)-.15),(at('gone',1)-.02,at('i',2)-.2),(at('flat',2),at('came')-.35)]
wind=filt(noise(end+1),140,700)[:N]*(.6+.4*np.sin(2*pi*.09*np.arange(N)/SR));wat=filt(noise(end+1),300,1300)[:N]*(.5+.5*np.sin(2*pi*.31*np.arange(N)/SR)**2)
g=np.ones(N)
for a,b in fl: g[int(a*SR):int(b*SR)]=0
q=np.hanning(int(.12*SR));g=np.convolve(g,q/q.sum(),'same');h=np.zeros(N)
for n,a,b in S0:
    if n in('lake','night'):h[int(a*SR):int(b*SR)]=1
h=np.convolve(h,q/q.sum(),'same');P(sfx,wind*g,0,-29);P(sfx,wat*g*h,0,-27)
# 0 : hook
groan(.1,2.0,30,-14);drone(0,2.6,24,-17);P(sfx,boom(2.,48),.02,-14);whoosh_(at('drowned')-.2,-15);buoy(at("that's"),-20);creak(at("that's")+.3)
whoosh_(at("it's",1),-19);P(sfx,filt(noise(3),80,700)*np.sin(pi*T(3)/3),at('watched')-.1,-15);groan(at('watched'),2.4,38,-10)
creak(at('sitting'),-19);[P(sfx,sweep(2300,1700,.13)*np.hanning(int(.13*SR)),at('sitting')+.5+.3*i,-27,.6) for i in range(4)]
rise(at('flat',1),1.4,-21);P(sfx,boom(1.6,38),at('flat',1),-9)          # then total silence
drop(at('birds')+.35,-19)
groan(at('something'),2.0,27,-8);drone(at('longer')-.3,at('it',2)-at('longer'),22,-11);groan(at('longer',2)-.3,2.2,24,-6)
squeal(at('touched'),1.2,-19,420);P(sfx,filt(noise(.6),200,1800)*np.exp(-T(.6)*6),at('touched')+.1,-14);heart(at('ankle')+.4);heart(at('ankle')+1.0)
creak(at('leaned'),-15,170,1.);rise(at('gone',1),1.1,-15);P(sfx,boom(2.6,32),at('gone',1),-2)
drop(at('scream',1,1)+.15,-17,700);drop(at('splash',1,1)+.12,-13,520)
r0=at('i',2)-.1;r1=at('i',3)-.1;[step(t,-15) for t in np.arange(r0,r1,.21)];breath(r0+.3,.6,-19);breath(r0+1.1,.6,-19)
P(sfx,boom(1.4,50),at("who's")+.05,-6);drone(at("who's"),2.0,29,-14)
for w,n in(('bedroom',1),('desk',1),('photo',1),('sheriff',1)): whoosh_(at(w,n)-.35,-19)
P(sfx,filt(noise(.05),900,5000)*np.exp(-T(.05)*80),at('bedroom')-.2,-13);creak(at('bedroom'),-19,240)
P(sfx,boom(1.2,46),at('space'),-9);squeal(at('space'),1.3,-23,520)
drone(at('so')-.1,at('it',3)-at('so'),24,-14);[P(sfx,filt(noise(.05),700,4000)*np.exp(-T(.05)*90),at('so')+.5*i,-20) for i in range(12)]
P(sfx,bell(131,5),at('nine')-.1,-15);P(sfx,bell(98,5),at('forty')-.05,-12);P(sfx,boom(1.8,40),at('forty'),-6)
whoosh_(at('nobody',3)-.2,-21);creak(at('asks'),-20,150,1.1)
rise(at('memory')+.2,1.8,-18);P(sfx,sum(bell(f,3.)*w for f,w in((523,1),(554,.8),(784,.4)))[::-1],at('memory')-1.,-20)
[creak(at('rowed')+.9*i,-20,140,.6) for i in range(3)];[splash(at('rowed')+.45+.9*i,-22,.8) for i in range(3)]
P(sfx,sweep(1500,1500,.09)*np.hanning(int(.09*SR)),at('if'),-19);P(sfx,sweep(2000,2000,.09)*np.hanning(int(.09*SR)),at('if')+.12,-19)
[P(sfx,sweep(1800,1800,.05)*np.hanning(int(.05*SR)),at('three')-.3+i,-27) for i in range(int(at('flat',2)-at('three')+1))]
rise(at('flat',2),1.5,-20);P(sfx,boom(1.6,36),at('flat',2),-7);heart(at('bottom')-.1,-13);heart(at('bottom')+.75,-12)
o=at('opened',1)-.08;P(sfx,boom(3.2,28),o,-1);groan(o,1.8,22,-6);[P(sfx,filt(noise(.12),300,2600)*np.exp(-T(.12)*30),o+.02+.055*i,-15-i*.25,(-1)**i*.6) for i in range(18)]
c=at('came')-.3;d=at("didn't",2)-c;splash(c,-3,3.);P(sfx,filt(noise(d+1.5),120,4200)*E(d+1.5,.3,1.2),c,-9);groan(c,d+1.2,26,-3,700);squeal(c+.4,d,-15,330);[P(sfx,boom(1.8,30+3*i),at('up',i+1),-3) for i in range(3)]
[drop(at("didn't",2)+.3+.37*i,-20,600+90*(i%4)) for i in range(5)];breath(at('looked',1)-.2,1.8,-9);groan(at('looked',1),1.8,20,-9)
m=at('opened',2);creak(m-.1,-10,60,2.2);groan(m,2.6,23,-3,900);rise(at('from')-.1,1.8,-13,60,500)
f=at('from')-.12;dd=at('calling')-.4-f;drone(f,dd,21,-9);P(sfx,sum(np.sin(2*pi*x*T(dd)*(1+.003*np.sin(2*pi*(.3+.1*i)*T(dd))))*(.5+.5*np.sin(2*pi*.17*T(dd)+i)) for i,x in enumerate((220,233,262,277,311,330,349)))*E(dd,.6,.5),f,-17);drop(f+.8,-15);drop(f+1.9,-17,500)
[heart(at('calling')+.75*i,-10) for i in range(2)]
lap(at('rowing')-.8,2.4,-17);creak(at('rowing'),-17,150)
r0=at('running')-.35;r1=at('banged')-.2;[step(t,-14) for t in np.arange(r0,r1,.21)];breath(r0+.2,.5,-15);breath(r0+.9,.5,-15)
[knock(at('banged')+.17*i,-4) for i in range(6)];[knock(at('it',10)-.2+.17*i,-6) for i in range(3)]
creak(at('saw')-.1,-13,210,.8);drone(at('she',3)-.2,at('please')-at('she',3),27,-17);P(sfx,boom(2.2,34),at('lost')+.05,-3)
p=at('please');L_=at('is',1,1)+.1-p;P(sfx,filt(noise(L_),1500,9000)*np.linspace(0,1,int(L_*SR))**2,p,-19);[heart(p+.9*i,-13+.4*i) for i in range(int(L_/.9))]
x=at('is',1,1)+.10;P(sfx,boom(2.,34),x,-2);groan(x+.2,1.2,28,-9)
sfx=rev(sfx,HALL,.20);k=int(x*SR);sfx[k:k+400]*=np.linspace(1,.0,400)[:,None]**.0;mm=len(sfx)-N;sfx[:mm]+=sfx[N:N+mm]*0;sfx=sfx[:N]
b=load('/home/claude/kx7-studio/assets/bg_music.mp3');rm=lambda x:np.sqrt(np.mean(x[np.abs(x).sum(1)>1e-3]**2));bg=b[:N].copy();bg*=10**(-19.5/20)/rm(bg)
lp=filt(bg.copy(),None,480,2)*1.6;a=np.zeros(N);mu=np.ones(N)
def rg_(v,s,e,val): v[int(max(0,s)*SR):int(e*SR)]=val
for s,e in((at('something')-.1,at('it',2)),(at('at',2)-.4,at('flat',2)),(at('looked',1)-.2,at('i',9)-.2),(at('she',3)-.2,at('please')-.2)): rg_(a,s,e,1)
for s,e in fl: rg_(mu,s,e,0)
rg_(mu,at('please')-.15,x+.05,.0)       # last line : no music at all
q=np.hanning(int(.30*SR));a=np.convolve(a,q/q.sum(),'same')[:,None];q=np.hanning(int(.10*SR));mu=np.convolve(np.pad(mu,2400,'edge'),q/q.sum(),'same')[2400:-2400][:,None];bg=(bg*(1-a)+lp*a*.95)*mu
v=load('voice.wav');v=np.pad(v,((0,max(0,N-len(v))),(0,0)))[:N];v=filt(v,85);v*=10**(-23/20)/rm(v)
seg=[];s0=W_[0]['start']
for i,w in enumerate(W_):
    y=W_[i+1] if i+1<len(W_) else None
    if y is None or y['start']-w['end']>.28: seg.append((s0,w['end']));s0=y and y['start']
g=np.ones(N);vb=filt(v,300,3500)
for s,e in seg:
    i,j=int(max(0,s-.05)*SR),int((e+.08)*SR);z=vb[i:j];z=z[np.abs(z).sum(1)>.004]
    if len(z)>500: g[i:j]=np.clip((10**(-24/20)/np.sqrt(np.mean(z**2)))**.7,.6,2.2)
k=int(.05*SR);g=np.convolve(np.pad(g,k,'edge'),np.ones(2*k+1)/(2*k+1),'valid')[:N];v*=g[:,None];0
cu=int((at('is',1,1)+.10)*SR);v[cu:]*=0;v[cu-300:cu]*=np.linspace(1,0,300)[:,None]
e=np.sqrt(np.convolve(v[:,0]**2,np.ones(960)/960,'same'));sp=np.convolve((e>.006).astype(float),np.hanning(12000)/np.hanning(12000).sum(),'same')[:,None]
q6=10**(-6/20);env_=np.convolve(np.abs(v[:,0]),np.hanning(1440)/np.hanning(1440).sum(),'same');th=10**(-20/20);cg=np.where(env_>th,(th/np.maximum(env_,1e-6))**.45,1.);cg=np.convolve(cg,np.hanning(1920)/np.hanning(1920).sum(),'same');v*=cg[:,None]
s2=filt(sfx,55)*q6*.72;pkl=np.maximum(1,np.convolve(np.abs(s2).max(1),np.hanning(2400)/np.hanning(2400).sum(),'same')/.11);pkl=np.convolve(pkl,np.hanning(4800)/np.hanning(4800).sum(),'same');s2/=pkl[:,None]
B2=bg*q6*1.16;mx=v+B2*(1-.44*sp)+s2*(1-.72*sp);print('crete avant limiteur',np.abs(mx).max());mx/=max(1,np.abs(mx).max()/.98)
with wave.open('mix_raw.wav','wb') as w: w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mx*32767).astype(np.int16).tobytes())
B_=B2*(1-.44*sp);sfx=s2;print('t voix musique bruitages')
for a_ in range(0,int(end)-8,8):
    i=slice(a_*SR,(a_+8)*SR);G=sp[i][:,0]>.9;d=lambda x:round(20*np.log10(np.sqrt(np.mean(filt(x[i],300,3500)[G]**2))+1e-9),1);print(a_,d(v),d(B_),d(sfx*1.0))
