# the whole soundtrack of "Four Knocks"
import numpy as np,subprocess,json,wave,sys
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
SR=48000;C=json.load(open('cues.json'));TT=C['t']+.6;N=int(TT*SR);SH={n:a for n,a,d in C['s']};L=json.load(open('lines.json'));rng=np.random.default_rng(3)
def ld(f,extra=''):
    a=np.frombuffer(subprocess.run(f'ffmpeg -v error -i {f} {extra} -ac 2 -ar {SR} -f f32le -'.split(),capture_output=True).stdout,np.float32).reshape(-1,2).copy();return a
def lp(x,f,o=2):return sosfilt(butter(o,f,'lp',fs=SR,output='sos'),x,axis=0)
def hp(x,f,o=2):return sosfilt(butter(o,f,'hp',fs=SR,output='sos'),x,axis=0)
db=lambda d:10**(d/20)
def fade(x,a=.01,b=.05):
    x=x.copy();n=min(int(a*SR),len(x));m=min(int(b*SR),len(x));x[:n]*=np.linspace(0,1,n)[:,None]
    if m:x[-m:]*=np.linspace(1,0,m)[:,None]
    return x
def speed(x,k):# pitch and time together
    n=int(len(x)/k);t=np.arange(n)*k;return np.stack([np.interp(t,np.arange(len(x)),x[:,c]) for c in(0,1)],1).astype(np.float32)
def nrm(x,d=-20):# loudness of the loud half second
    h=SR//2;r=max(np.sqrt((x[i:i+h]**2).mean()) for i in range(0,max(1,len(x)-h//2),h//4));return x*(db(d)/(r+1e-9))
_ir={}
def rev(x,T=2.2,pre=.02,bright=5000,mixv=.35):
    if (T,bright) not in _ir:n=int(T*1.6*SR);e=np.exp(-6.9*np.arange(n)/(T*SR));w=rng.normal(0,1,(n,2))*e[:,None];w=lp(hp(w,160),bright);_ir[T,bright]=w/np.sqrt((w**2).sum(0))
    ir=_ir[T,bright];w=np.stack([fftconvolve(x[:,c],ir[:,c]) for c in(0,1)],1);p=int(pre*SR);o=np.zeros((len(w)+p,2),np.float32);o[p:]+=w*mixv;o[:len(x)]+=x*(1-mixv*.35);return o
bus={k:np.zeros((N,2),np.float32) for k in('voice','mus','fx','amb')}
def put(b,x,t,g=0):
    i=int(t*SR);x=x*db(g)
    if i<0:x=x[-i:];i=0
    n=min(len(x),N-i)
    if n>0:bus[b][i:i+n]+=x[:n]
# ---------------- voices
vt=[]
def comp(x,th=-22,r=2.6):
    m=np.abs(x).max(1);e=np.maximum(sosfilt(butter(1,18,'lp',fs=SR,output='sos'),m),1e-5);d=20*np.log10(e*1.6);g=np.where(d>th,(th-d)*(1-1/r),0);return x*(10**(g/20))[:,None]
def box_(x,k=.22):# the voice behind a wooden mask
    y=sosfilt(butter(2,[520,1500],'bp',fs=SR,output='sos'),x,axis=0);d=int(.0021*SR);y2=y.copy();y2[d:]+=.55*y[:-d];return x*(1-k*.5)+y2*k*1.3
for i,t in C['c']['say']:
    x=np.fromfile(f'snd/v_{i}.f32',np.float32);w=i[0]
    if w=='g':x=speed(np.stack([x,x],1),.93)[:,0]
    if w=='s':x=speed(np.stack([x,x],1),.90)[:,0]
    x=np.stack([x,x],1);x=hp(x,65 if w in 'gs' else 85 if w=='m' else 150);x=x+hp(x,2600,1)*(.42 if w=='m' else .25)
    x=comp(nrm(x,-19));x=nrm(x,-15.6 if w=='m' else -16.0)
    if w in 'gs':
        z=lp(x,700)*.45;d=int(.022*SR);z2=np.zeros_like(z);z2[d:]=z[:-d];x=rev(x+z2,2.6,.05,3800,.26);x=nrm(x,-15.4)
    elif i=='j2' :x=rev(x,1.4,.02,5200,.2)
    else:x=rev(x,.9,.012,4800,.10) if w in 'bj' else rev(x,1.3,.02,5200,.05)
    x=fade(x,.004,.05);put('voice',x,t);vt.append((t,t+L[i]['d']))
# ---------------- music : Arthur's own track of the series, from the first image to the last, nothing else
from scipy.ndimage import uniform_filter1d
M0=ld('/home/claude/kx7-studio/assets/bg_music.mp3')[:N].copy();h_=int(3*SR)
lv_=np.sqrt(uniform_filter1d((M0**2).mean(1),h_)+1e-9);lv_=20*np.log10(lv_);M0=M0*(10**(np.clip(-17.5-lv_,-6,9)*.6/20))[:,None].astype(np.float32);M0=nrm(M0,-13.4)
t_=np.arange(N)/SR
if len(M0)<N:M0=np.concatenate([M0]*(N//len(M0)+1))[:N]
P_=[(0,0),(SH['tight']+.80,0),(SH['tight']+.88,-9),(SH['gone'],-7),(SH['gone']+.14,1),(SH['boots']-.05,1),(SH['boots']+.12,-9),(SH['think'],-6),(SH['ten']+.5,0),(SH['grab'],1),(SH['roofs'],2),(SH['clouds']+1.2,1),(SH['thick']+.2,-5),(SH['breath'],-7),(SH['surf']+1.0,-12),(SH['surf']+1.40,-14),(SH['surf']+1.48,2.5),(SH['sea']-.1,-3),(SH['sea']+1.2,-3),(SH['sea']+1.5,1),(SH['sky1'],0),(SH['boat'],1),(SH['caught'],-1),(SH['palm'],-1),(SH['eye'],-3),(SH['looked2'],0),(SH['back'],-2),(SH['lower'],0),(SH['fell'],1),(SH['pond'],-1),(SH['broke']+1.05,-1),(SH['broke']+1.12,-6),(SH['told'],-3),(SH['lookup'],-3),(SH['abv1'],-1),(SH['beaut'],-3),(SH['hanging']+.6,1),(SH['hanging']+3.9,2),(SH['hanging']+4.30,-6),(SH['hanging']+4.36,-60),(TT,-60)]
put('mus',fade(M0*(10**(np.interp(t_,[p[0] for p in P_],[p[1] for p in P_])/20))[:,None].astype(np.float32),.05,.4),0,0)
# ---------------- effects
F={k:ld(f'snd/{k}.mp3') for k in('hook_a','hook_b','surf_a','surf_b')}
def sub(f0,f1,d,a=.02):
    n=int(d*SR);t=np.arange(n)/SR;f=f0*(f1/f0)**(t/d);p=2*np.pi*np.cumsum(f)/SR;x=np.sin(p)*np.minimum(1,t/a)*np.exp(-3.2*t/d);return np.stack([x,x],1).astype(np.float32)
def tok(f=620,d=.09,b=1.,pan=0):# a wooden block
    n=int(.35*SR);t=np.arange(n)/SR;x=sum(a*np.sin(2*np.pi*f*r*t+i)*np.exp(-t/(d/(1+.6*i))) for i,(r,a) in enumerate(((1,1),(2.31,.55),(3.87,.32),(5.6,.18))));x+=b*.7*rng.normal(0,1,n)*np.exp(-t/.0035);x*=np.minimum(1,t/.0006);return np.stack([x*(1-.6*max(0,pan)),x*(1+.6*min(0,pan))],1).astype(np.float32)
def mixl(L_,d):
    o=np.zeros((int(d*SR),2),np.float32)
    for x,t,g in L_:i=int(t*SR);n=min(len(x),len(o)-i);o[i:i+n]+=x[:n]*g
    return o
def swarm(n,d,sp,lo=380,hi=1100,seed=1):r=np.random.default_rng(seed);return mixl([(tok(r.uniform(lo,hi),r.uniform(.03,.08),.8,r.uniform(-1,1)),abs(r.normal(0,sp)) if sp<.2 else r.uniform(0,sp),r.uniform(.3,1)*(1 if j else 1.4)) for j in range(n)],d)
def creak(d=1.,f=90,seed=2):# dry wood under strain
    r=np.random.default_rng(seed);n=int(d*SR);t=np.arange(n)/SR;ph=np.cumsum(f*(1+.5*np.sin(2*np.pi*.7*t+r.uniform(0,6))+.25*r.normal(0,1,n).cumsum()/np.sqrt(n)))/SR;x=(np.diff(np.floor(ph),prepend=0)>0).astype(float)*r.uniform(.4,1,n);y=sum(a*sosfilt(butter(1,[c*.94,c*1.06],'bp',fs=SR,output='sos'),x) for c,a in((430,1),(910,.8),(1750,.6),(2900,.35)));y*=np.minimum(1,t/.08)*np.minimum(1,(d-t)/.2);return np.stack([y,y],1).astype(np.float32)
def swish(d=.5,c=1800):n=int(d*SR);t=np.arange(n)/SR;x=rng.normal(0,1,(n,2));x=sosfilt(butter(2,[c*.5,c*2],'bp',fs=SR,output='sos'),x,axis=0)*(np.sin(np.pi*t/d)**2)[:,None];return x.astype(np.float32)
def crackle(d):
    n=int(d*SR);x=np.zeros((n,2),np.float32)
    for q in range(int(d*16)):i=rng.integers(0,n-600);x[i:i+500]+=(rng.normal(0,1,(500,1))*np.exp(-np.arange(500)/70)[:,None]*rng.uniform(.1,1)).astype(np.float32)
    return hp(x,900)+.5*lp(rng.normal(0,.12,(n,2)).astype(np.float32),260)
class A_(np.ndarray):
    def __add__(a,b):
        a=np.asarray(a);b=np.asarray(b)
        if b.ndim==0:return (a+b).view(A_)
        n=max(len(a),len(b));o=np.zeros((n,2),np.float32);o[:len(a)]+=a;o[:len(b)]+=b;return o.view(A_)
    __radd__=__add__
_nrm=nrm
def nrm(x,d=-20):return _nrm(np.asarray(x),d).astype(np.float32).view(A_)

def gliss(f0,f1,d,wob=0,wr=6,h=(1,.5,.3,.15),a=.02,rel=.08):
    n=int(d*SR);t=np.arange(n)/SR;f=f0*(f1/f0)**(t/d)*(1+wob*np.sin(2*np.pi*wr*t));p=2*np.pi*np.cumsum(f)/SR;x=sum(k*np.sin((i+1)*p) for i,k in enumerate(h))*np.minimum(1,t/a)*np.minimum(1,(d-t)/rel);return np.stack([x,x],1).astype(np.float32)
def nb(d,lo,hi,a=.005,dec=6,seed=5):r=np.random.default_rng(seed);n=int(d*SR);t=np.arange(n)/SR;x=sosfilt(butter(2,[lo,hi],'bp',fs=SR,output='sos'),r.normal(0,1,(n,2)),axis=0)*(np.minimum(1,t/a)*np.exp(-dec*t))[:,None];return x.astype(np.float32)
def onsets(x):
    e=np.sqrt(uniform_filter1d((x**2).mean(1),240));th=e.max()*.22;o=[];i=0
    while i<len(e):
        if e[i]>th:o.append(i);i+=int(.16*SR)
        else:i+=1
    return o
def boing(f=170,d=.55):return gliss(f,f*2.1,d,.05,13,(1,.7,.4,.3),.004,.3)
def animal(f0,f1,d,seed=1):x=gliss(f0,f1,d,.03,23,(1,.8,.7,.5,.4,.3),.03,.1);r=np.random.default_rng(seed);return x*(.6+.4*np.abs(lp(r.normal(0,1,(len(x),1)),28))*6).astype(np.float32)
rnd_=lambda i:float(np.abs(np.sin(i*127.1+3)*43758.5453)%1)
def bellp(f,d=1.6,h=((1,1),(2.0,.5),(2.76,.45),(5.4,.22),(8.9,.10)),dec=3.2):
    n=int(d*SR);t=np.arange(n)/SR;x=sum(a*np.sin(2*np.pi*f*r*t+i)*np.exp(-t*dec*(1+.35*i)) for i,(r,a) in enumerate(h))*np.minimum(1,t/.0015);return np.stack([x,x],1).astype(np.float32)
def water(d,lo=200,hi=1800,seed=1,rate=9):
    r=np.random.default_rng(seed);n=int(d*SR);t=np.arange(n)/SR;w=sosfilt(butter(2,[lo,hi],'bp',fs=SR,output='sos'),r.normal(0,1,(n,2)),axis=0);e=.55+.45*np.sin(2*np.pi*.32*t+seed)*np.sin(2*np.pi*.13*t+1);return (w*e[:,None]).astype(np.float32)
def bubs(d,n,seed=1,lo=260,hi=1100):
    r=np.random.default_rng(seed);return mixl([(gliss(f,f*r.uniform(1.5,2.3),r.uniform(.03,.09),0,1,(1,.12),.004,.02),r.uniform(0,d-.1),r.uniform(.2,1)) for f in r.uniform(lo,hi,n)],d)
def musbox(notes,dt=.21,oct=1):return rev(np.asarray(mixl([(bellp(440*2**(k/12)*oct,1.5,((1,1),(3.0,.35),(6.1,.12)),4.2),i*dt,.8+.2*(i%3==0)) for i,k in enumerate(notes) if k is not None],len(notes)*dt+1.4)),1.6,.02,8000,.3)
def step_(k=1):r=np.random.default_rng(int(k*10));return mixl([(nb(.11,300,2600,.004,26,int(k*7)),0,1),(sub(120,70,.09,.002),0,.6),(nb(.16,2500,7000,.02,18,int(k*3)),.01,.35)],.3)
def runs():return mixl([(step_(1+i%4),i*.165,1) for i in range(5)],1.0)
MB=[7,11,14,16,14,11,7,None,9,12,16,19,16,12]
def reel_(d=1.4):x=F['hook_a'][int(.8*SR):int((.8+d+.6)*SR)];return speed(np.asarray(x),1.25)[:int(d*SR)]
def ld_(x,a,d):return x[int(a*SR):int((a+d)*SR)]
hk=F['hook_b'];sf=F['surf_b'];sa=F['surf_a']
whoo=lambda d=.9,c=900:nrm(np.asarray(swish(d,c))+.6*np.asarray(swish(d*.9,c*2.2))[:0].sum() if 0 else swish(d,c),-20)
wd_=lp(rng.normal(0,1,(6*SR,2)).astype(np.float32),700)*(.6+.4*np.sin(2*np.pi*.21*np.arange(6*SR)/SR))[:,None]
S={'wind':lambda:nrm(hp(wd_,180)[:3*SR],-27),'whoosh':lambda:whoo(1.0,850),'whip':lambda:whoo(.42,2200),'swish':lambda:nrm(swish(.4,2600),-24),'flap':lambda:nrm(mixl([(nb(.07,300,2600,.004,30,i),i*.09,1) for i in range(8)],.9),-22),
'tick':lambda:nrm(mixl([(tok(2300,.012,.7),0,1),(tok(1500,.016,.6),.27,.7)],.5),-20),'tock':lambda:rev(np.asarray(nrm(mixl([(tok(330,.05,1.2),0,1),(sub(120,70,.2,.002),0,.7),(tok(260,.05,1.2),.30,.8)],.7),-15)),1.6,.02,4500,.25),
'chime':lambda:rev(np.asarray(nrm(mixl([(bellp(f,1.6),i*.07,.9-.12*i) for i,f in enumerate((1318,1760,2093,2637))],2.0),-23)),2.2,.02,9000,.4),'shimmer':lambda:rev(np.asarray(nrm(mixl([(bellp(1200+1700*rnd_(i),1.2),i*.09,.4+.5*rnd_(i+9)) for i in range(16)],2.7),-24)),2.4,.02,9000,.45),
'swell':lambda:nrm(np.asarray(lp(nb(2.0,300,4200,1.2,.1),3800))*np.sin(np.linspace(0,np.pi,int(2.0*SR)))[:,None]**2,-25)+nrm(sub(52,60,2.0,1.0),-21),
'slap':lambda:rev(np.asarray(nrm(mixl([(nb(.09,700,4500,.001,45),0,1),(tok(420,.03,1.4),0,.6)],.25),-14)),.8,.01,5000,.15),'gasp':lambda:nrm(hp(nb(.42,900,5200,.16,3),700),-25),'gaspb':lambda:nrm(np.asarray(nb(.62,600,4800,.34,1.6))+.35*np.asarray(animal(240,310,.62,5)),-17),
'step1':lambda:nrm(step_(2),-24),'run':lambda:nrm(runs(),-20),'pant':lambda:nrm(mixl([(nb(.22,900,3600,.08,6,i),i*.33,1) for i in range(5)],1.8),-26),
'mbox':lambda:nrm(musbox(MB[:7],.17),-19),'mboxf':lambda:nrm(rev(np.asarray(musbox(MB,.20,.5)+.6*musbox(MB,.20,1)[:]),2.6,.03,6000,.45),-19),
'fire':lambda:nrm(crackle(2.4),-28),'gulp':lambda:nrm(mixl([(gliss(300,130,.10,0,1,(1,.3),.006,.03),0,1),(gliss(170,330,.09,0,1,(1,.2),.006,.03),.12,.8)],.3),-20),
'tight0':lambda:nrm(gliss(520,1750,.09,0,1,(1,.6,.4,.3),.003,.03),-21)+nrm(creak(.3,240,4),-25),
'twang':lambda:rev(np.asarray(nrm(mixl([(sum(np.asarray(gliss(f,f*.985,1.3,.004,31,(1,.7,.55,.4,.3,.2),.001,.9))*np.exp(-3.6*np.arange(int(1.3*SR))/SR)[:,None]*k for f,k in((196,1),(393,.5),(789,.3))).astype(np.float32),0,1),(tok(1800,.02,1.4),0,.5)],1.4),-14)),1.6,.02,6500,.25),
'drone':lambda:nrm(sub(48,44,2.8,.8),-17),'deep':lambda:nrm(mixl([(sub(62,36,2.2,.2),0,1),(lp(nb(2.2,50,260,.4,1.),240),0,.8)],2.4),-17),
'hop':lambda:nrm(boing(230,.30),-26)+nrm(step_(1),-23),'giggle':lambda:nrm(mixl([(gliss(620+90*(i%2),540+60*(i%3),.085,.02,20,(1,.55,.35,.18),.012,.03),i*.125,1-.10*i) for i in range(6)],.9),-26),
'ding':lambda:rev(np.asarray(nrm(bellp(1568,1.6),-19)),1.8,.01,9000,.35),'whistle':lambda:nrm(mixl([(gliss(a,b,.17,.012,6,(1,.06),.02,.05),t,1) for a,b,t in((1175,1180,0),(1319,1310,.20),(1175,1170,.40),(988,960,.62))],.95),-25),
'click':lambda:rev(np.asarray(nrm(mixl([(tok(2600,.018,1.6),0,1),(tok(1250,.05,1.2),.018,1),(bellp(3150,.5,dec=9),.02,.35),(sub(140,70,.12,.001),.015,.6)],.6),-12.5)),.9,.01,8000,.14),
'reel':lambda:nrm(reel_(1.5),-15),'yell':lambda:nrm(speed(animal(330,520,.9,7),1.0),-24),'fwoosh':lambda:nrm(np.asarray(nb(1.0,200,3200,.05,2.2))+np.asarray(mixl([(sub(90,40,.6,.004),0,.5)],1.0)),-15),
'cork':lambda:nrm(tok(520,.05,.7)+.4*np.asarray(sub(150,90,.12,.002))[:0].sum() if 0 else tok(520,.05,.7),-17),'heart':lambda:nrm(mixl([(sub(66,40,.22,.006),0,1),(sub(58,36,.26,.006),.24,.8),(sub(66,40,.22,.006),.92,1),(sub(58,36,.26,.006),1.16,.8)],1.6),-16),
'harp':lambda:rev(np.asarray(nrm(mixl([(bellp(f,1.4,((1,1),(2,.4),(3,.15)),3.),i*.075,.8) for i,f in enumerate((523,659,784,988,1175,1319,1568))],2.0),-24)),2.2,.02,8000,.4),
'squeak':lambda:nrm(gliss(980,1650,.17,.08,22,(1,.45,.2),.01,.05),-25),'slide':lambda:nrm(nb(.5,500,4200,.05,4),-21),'silence':lambda:np.zeros((100,2),np.float32),
'jump':lambda:nrm(np.asarray(swish(.35,1200)),-21),'bell':lambda:nrm(mixl([(bellp(2350,.8,dec=6),0,1),(bellp(2370,.8,dec=6),.09,.9)],1.0),-18.5),
'air':lambda:nrm(hp(wd_,300)[SR:int(2.6*SR)],-20),'under':lambda:nrm(np.asarray(lp(water(2.8,60,420,3),380)),-18)+nrm(bubs(2.6,14,4),-28),'bub':lambda:nrm(bubs(1.6,22,7),-22),
'shiver':lambda:nrm(mixl([(tok(1700+200*(i%3),.012,.9),i*.052,.7+.3*(i%2)) for i in range(16)],1.0),-24),'rise':lambda:nrm(np.asarray(nb(1.25,160,2600,1.1,.05))*np.linspace(0,1,int(1.25*SR))[:,None]**2,-15),
'surf':lambda:nrm(sf[:int(4.6*SR)],-10.5)*np.interp(np.arange(int(4.6*SR))/SR,[0,.75,1.35,4.6],[1,.8,.12,.07])[:,None].astype(np.float32),'waves':lambda:nrm(ld_(sa,2.4,2.8),-23)+nrm(water(2.6,150,1500,5),-27),'gull':lambda:rev(np.asarray(nrm(mixl([(gliss(1500,1050,.24,.03,11,(1,.5,.3,.2),.02,.08),t,g) for t,g in((0,1),(.33,.8),(.62,.6))],1.1),-28)),2.,.03,6000,.4),
'creakb':lambda:rev(np.asarray(nrm(creak(1.5,46,7),-19)),1.8,.02,3600,.28),'thudp':lambda:nrm(mixl([(sub(95,42,.4,.003),0,1),(nb(.2,100,900,.004,16),0,.6)],.6),-15.5),'blinkb':lambda:nrm(mixl([(nb(.16,120,1300,.02,14),0,1),(sub(80,50,.25,.01),0,.7),(nb(.14,160,1500,.02,16),.20,.7)],.6),-17),
'pats':lambda:nrm(mixl([(sub(100,60,.2,.004),0,1),(nb(.12,200,1400,.003,24),0,.6)],.4),-18),'sniff':lambda:nrm(hp(nb(.30,1200,6000,.14,3),1000),-24),'waterin':lambda:nrm(ld_(sa,.6,2.4),-19),
'birds':lambda:nrm(mixl([(gliss(2300+300*(i%4),2900-200*(i%3),.07,.03,28,(1,.15),.008,.03),.12*i+.25*(i//4),.5+.5*rnd_(i)) for i in range(16)],3.2),-28),'drip':lambda:rev(np.asarray(nrm(gliss(850,1500,.06,0,1,(1,.15),.003,.02),-22)),1.6,.01,7000,.4),
'snap':lambda:rev(np.asarray(nrm(mixl([(tok(900,.02,2.2),0,1),(tok(430,.05,2),.012,1),(nb(.18,700,6000,.001,24),0,.9),(tok(1500,.015,1.5),.05,.5)],.5),-11.5)),1.4,.01,6000,.18),'flop':lambda:nrm(mixl([(nb(.20,200,1800,.002,20),0,1),(tok(700,.03,.8),.02,.5)],.4),-20),
'clickend':lambda:rev(np.asarray(nrm(mixl([(tok(1500,.05,1.8),0,1),(tok(620,.10,1.4),.03,1),(bellp(1700,.7,dec=7),.03,.4),(sub(90,34,.8,.002),.02,1.2)],1.0),-9.5)),2.4,.01,6000,.3)}
cnt={}
for n,t,g,*_ in C['c']['fx']:
    cnt[n]=cnt.get(n,0)+1;x=np.asarray(S[n]());
    if cnt[n]>1 and n not in('mbox','mboxf','heart','waves','surf','under'):x=speed(x.astype(np.float32),[1.,1.07,.94,1.03,.97][cnt[n]%5])
    put('fx',fade(x,.002,.08),t,20*np.log10(max(g,.05)))
# ---------------- air
def loop(x,d):
    n=int(d*SR);o=np.zeros((n,2),np.float32);f=SR;p=0
    y=fade(x,1,1)
    while p<n:k=min(len(y),n-p);o[p:p+k]+=y[:k];p+=len(y)-f
    return o
put('amb',fade(loop(nrm(lp(water(9.,80,700,2),600),-36),TT),.3,.3),0)
up_=(SH['surf']+1.42,SH['fell']);put('amb',fade(loop(nrm(water(9.,140,1600,9),-32),up_[1]-up_[0]),.02,.3),up_[0]);put('amb',fade(loop(nrm(water(9.,140,1600,9),-32),SH['hanging']+4.3-SH['upthere']),.02,.05),SH['upthere']);put('amb',fade(loop(nrm(lp(water(9.,60,420,4),380),-26),SH['surf']+1.4-SH['thick']),.3,.02),SH['thick'])
# ---------------- mix : the music steps back for each word, not further
t=np.arange(N)/SR;duck=np.zeros(N)
for a,b in vt:duck=np.maximum(duck,np.interp(t,[a-.16,a-.01,b-.10,b+.22],[0,1,1,0]))
lv=json.load(open('lift9.json')) if len(sys.argv)>1 else {}
dk=np.full(len(vt),7.5)
D=np.zeros(N)
for (a,b),(i,_) in zip(vt,C['c']['say']):D=np.maximum(D,np.interp(t,[a-.16,a-.01,b-.10,b+.22],[0,1,1,0])*(7.0+lv.get(i,0)))
from scipy.ndimage import maximum_filter1d as mxf
ev=np.sqrt(uniform_filter1d((bus['voice']**2).mean(1),int(.05*SR))+1e-10);ac=uniform_filter1d(mxf((ev>10**(-36/20)).astype(np.float32),int(.14*SR)),int(.16*SR));D=D*(.48+.52*ac)
mus=bus['mus']*(10**(-D/20))[:,None];mid=lp(hp(mus,500),3800);mus=mus-mid*(duck*.35)[:,None]
XF=np.zeros(N)
for (a,b),(i,_) in zip(vt,C['c']['say']):XF=np.maximum(XF,np.interp(t,[a-.08,a,b-.05,b+.08],[0,1,1,0])*{'m6':4,'m9b':4,'m12a':3,'m12c':4,'m14':2,'s2':4,'m15':8,'m24b':5,'m25':5,'m24a':3,'m1b':3}.get(i,0))
fx=bus['fx']*(10**(-(D+XF)/20))[:,None];oth=mus+fx+bus['amb']
mix=bus['voice']+oth
np.save('v.npy',bus['voice'].astype(np.float32));np.save('o.npy',oth.astype(np.float32))
end_=np.interp(t,[C['t']-.15,C['t']+.1],[1,0])[:,None];mix=mix*end_
# gentle limiter, look ahead
def limit(x,c=db(-2.9)):
    m=np.abs(x).max(1);h=int(.004*SR);from scipy.ndimage import maximum_filter1d,uniform_filter1d;e=maximum_filter1d(m,2*h+1);g=np.minimum(1,c/np.maximum(e,1e-6));g=uniform_filter1d(np.minimum(g,uniform_filter1d(g,int(.12*SR))),2*h+1);return x*g[:,None]
def w(f,x):
    with wave.open(f,'w') as q:q.setnchannels(2);q.setsampwidth(2);q.setframerate(SR);q.writeframes((np.clip(x,-1,1)*32767).astype(np.int16).tobytes())
def lufs(x):w('t.wav',x);r=subprocess.run('ffmpeg -hide_banner -i t.wav -af ebur128=peak=true -f null -',shell=True,capture_output=True,text=True).stderr;import re;return float(re.findall(r'I:\s+(-?[\d.]+)',r)[-1]),float(re.findall(r'LRA:\s+(-?[\d.]+)',r)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+)',r)[-1])
g=1.
for _ in range(3):y=limit(mix*g);l=lufs(y);g*=db(-14.8-l[0])
y=limit(mix*g);print('final',lufs(y));w('mix.wav',y)
# how clear is each line
v=bus['voice'];b=butter(3,[250,4500],'bp',fs=SR,output='sos');V=sosfilt(b,v.mean(1));O=sosfilt(b,oth.mean(1));R={}
for (i,a) in C['c']['say']:
    p,q=int(a*SR),int((a+L[i]['d'])*SR);x=V[p:q];r=10*np.log10((x@x)/(O[p:q]@O[p:q]+1e-9));R[i]=round(float(r),1)
_p,_q=[(int(a*SR),int((a+L[i]['d'])*SR)) for i,a in C['c']['say'] if i=='m15'][0];print('m15 bus',{k:round(20*np.log10(np.sqrt((sosfilt(b,x[_p:_q].mean(1))**2).mean())+1e-9),1) for k,x in(('v',bus['voice']),('mus',mus),('fx',fx),('amb',bus['amb']))});print(R);json.dump({k:max(-3,min(15,round((8.0-r)*.9+lv.get(k,0),1))) for k,r in R.items()},open('lift9.json','w'))
