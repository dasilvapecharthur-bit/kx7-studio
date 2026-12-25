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
    if w=='k':n_=len(x);y=np.interp(np.arange(int(n_/.985))*.985,np.arange(n_),x).astype(np.float32);x=y
    x=np.stack([x,x],1);x=hp(x,70 if w=='k' else 85 if w in 'mp' else 150);x=x+hp(x,2600,1)*.42
    if i=='p1':m_=int(1.02*SR);x[:m_]=nrm(x[:m_],-19);x[m_:]=nrm(x[m_:],-19)
    x=comp(nrm(x,-19));x=nrm(x,-15.6 if w=='m' else -15.8)
    if w=='k':z=lp(x,900)*.35;d=int(.018*SR);z2=np.zeros_like(z);z2[d:]=z[:-d];x=rev(x+z2,2.4,.03,4200,.24)
    else:x=rev(x,.9,.012,4800,.10) if w in 'cp' else rev(x,1.3,.02,5200,.05)
    x=fade(x,.004,.05);put('voice',x,t);vt.append((t,t+L[i]['d']))
# ---------------- music : Arthur's own track of the series, from the first image to the last, nothing else
from scipy.ndimage import uniform_filter1d
M0=ld('/home/claude/kx7-studio/assets/bg_music.mp3')[:N].copy();h_=int(3*SR)
lv_=np.sqrt(uniform_filter1d((M0**2).mean(1),h_)+1e-9);lv_=20*np.log10(lv_);M0=M0*(10**(np.clip(-17.5-lv_,-6,9)*.6/20))[:,None].astype(np.float32);M0=nrm(M0,-13.4)
t_=np.arange(N)/SR
if len(M0)<N:M0=np.concatenate([M0]*(N//len(M0)+1))[:N]
P_=[(0,0),(SH['four']+.62,0),(SH['four']+.8,-10),(SH['four']+1.5,-10),(SH['four']+1.62,0),(SH['ours'],-1),(SH['one']-.05,-4),(SH['fourth'],-4),(SH['fourth']+.3,-8),(SH['soft'],-3),(SH['before'],-2),(SH['plead'],-3),(SH['push']-.1,0),(SH['above'],-1),(SH['breath'],1),(SH['notknock'],-2),(SH['house']+.7,-2),(SH['house']+1.0,1),(SH['taste'],-1),(SH['wont'],1),(SH['pullpull'],1.5),(SH['fell'],2),(SH['stood'],0),(SH['legs'],1),(SH['looked']+1.5,-3),(SH['away'],0),(SH['sat'],-2),(SH['nobody'],-3),(SH['camp'],1),(SH['you'],0),(SH['tell'],-3),(SH['floor'],-3),(SH['floor']+1.45,-9),(TT,-9)]
put('mus',fade(M0*(10**(np.interp(t_,[p[0] for p in P_],[p[1] for p in P_])/20))[:,None].astype(np.float32),.05,.4),0,0)
# ---------------- effects
F={k:ld(f'snd/{k}.mp3') for k in('call_b','chalk','cheer','fall','heart','jingle','rope','steps','stone','whoosh','wind','breath','boots_a','boots_b','shimmer','knock4_a','knock4_b','stand_a','stand_b','lungs_a','lungs_b','quake_a','panic','gull','ting_b')}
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
rope=F['rope'];ste=F['steps']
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
KO=onsets(F['knock4_a']);print('coups',[round(k/SR,2) for k in KO])
def kk(i):
    j=min(i,len(KO)-1);a=max(0,KO[j]-int(.008*SR));e=KO[j+1]-int(.01*SR) if j+1<len(KO) else a+int(1.6*SR);return fade(F['knock4_a'][a:e],.002,.04)
def big(i,s=1.):return rev(np.asarray(nrm(mixl([(kk(i),0,1/(np.abs(kk(i)).max()+1e-6)),(sub(88,38,.7,.002),0,.95),(tok(230,.09,.7),0,.4)],1.4),-12)),1.8,.015,4200,.26)
def boing(f=170,d=.55):return gliss(f,f*2.1,d,.05,13,(1,.7,.4,.3),.004,.3)
def animal(f0,f1,d,seed=1):x=gliss(f0,f1,d,.03,23,(1,.8,.7,.5,.4,.3),.03,.1);r=np.random.default_rng(seed);return x*(.6+.4*np.abs(lp(r.normal(0,1,(len(x),1)),28))*6).astype(np.float32)
quake=F['quake_a'];ls=F['lungs_a'];st_=F['stand_a']
def tak(x,a,d):return x[int(a*SR):int((a+d)*SR)]
S={'wind':lambda:nrm(F['wind'],-24)[:3*SR],'cold':lambda:nrm(F['wind'],-24)[:2*SR],'whoosh':lambda:nrm(F['whoosh'],-20)[:int(1.2*SR)],
'knock1':lambda:rev(np.asarray(nrm(mixl([(tok(520,.05,1.1),0,1),(sub(130,80,.12,.002),0,.5)],.5),-14)),.8,.01,5000,.16),'knockb':lambda:nrm(mixl([(tok(300,.09,.6),0,1),(boing(120,.4),.02,.35)],.6),-13),
'door':lambda:nrm(creak(.42,150,4),-22)+nrm(tok(260,.06,.7),-22),'pop':lambda:nrm(mixl([(gliss(260,1150,.075,0,1,(1,.2),.003,.02),0,1),(nb(.12,900,5000,.002,40),.05,.5)],.3),-15),
'stare':lambda:rev(np.asarray(nrm(gliss(1900,1880,.8,.006,9,(1,.3,.2),.01,.5),-28)),1.4,.01,8000,.4)+nrm(sub(60,45,.8,.01),-17),
'slam':lambda:rev(np.asarray(nrm(mixl([(tok(150,.10,1.4),0,1),(sub(92,40,.35,.002),0,1),(nb(.18,300,2600,.001,26),0,.8),(tok(700,.02,.6),.04,.25)],.8),-12.5)),1.3,.01,5200,.2),
'clang':lambda:nrm(sum(gliss(f,f*.995,.9,.002,7,(1,),.001,.6)*(np.exp(-5*np.arange(int(.9*SR))/SR)[:,None]*k).astype(np.float32) for f,k in((612,1),(1480,.7),(2390,.5),(3710,.35),(5120,.2))),-17),
'powder':lambda:nrm(nb(.8,300,3800,.05,5),-22),'flop':lambda:nrm(mixl([(nb(.30,120,1600,.002,16),0,1),(sub(100,50,.25,.003),0,.8)],.5),-16),
'stomp':lambda:rev(np.asarray(nrm(mixl([(sub(64,28,1.0,.004),0,1.2),(nb(.45,80,900,.003,9),0,.6),(nb(.5,1200,5200,.02,9),.03,.18)],1.4),-13.5)),2.0,.02,2600,.22),
'gasp':lambda:nrm(hp(speed(tak(F['breath'],0,.9),2.2),700),-24)[:int(.4*SR)],'squeak':lambda:nrm(gliss(900,1500,.22,.08,18,(1,.4),.01,.05),-26),
'suck':lambda:nrm(np.asarray(nb(.40,300,3500,.01,.1))[::1]*np.linspace(0,1,int(.40*SR))[:,None]**2,-16),'bird':lambda:nrm(speed(F['gull'],1.7),-27)[:SR],
'slidew':lambda:nrm(gliss(420,1700,.45,.02,8,(1,.3),.02,.08),-25),'mur':lambda:nrm(lp(F['cheer'],700),-27)[:int(2.5*SR)],
'hop':lambda:nrm(boing(210,.32),-24)+nrm(nb(.08,200,1500,.001,40),-22),'slip':lambda:nrm(gliss(1500,360,.38,.03,14,(1,.4),.01,.05),-21),'giggle':lambda:nrm(speed(tak(F['cheer'],1.,2.4),1.55),-26)[:int(1.4*SR)],
'latch':lambda:nrm(mixl([(tok(1700,.02,1),0,1),(tok(1200,.03,1),.07,.8)],.4),-18),'slide':lambda:nrm(nb(.55,500,4200,.05,3.5),-21),
'bonk':lambda:rev(np.asarray(nrm(mixl([(tok(420,.11,.6),0,1),(tok(640,.07,.3),.01,.5),(boing(150,.4),.03,.25)],.8),-14)),.8,.01,5000,.15),
'plates':lambda:nrm(mixl([(hp(speed(F['jingle'],1.0+.25*j),900)[:int(.5*SR)],.05*j,.8) for j in range(4)]+[(tok(1900+400*j,.03,.3),.03+.07*j,.5) for j in range(6)],1.0),-19),
'snore':lambda:nrm(mixl([(animal(92,70,.62,3),0,1),(nb(.5,1500,4200,.12,3.5),.66,.10),(gliss(700,980,.32,.02,9,(1,.2),.08,.1),.70,.16)],1.15),-17.5),
'gulp':lambda:nrm(mixl([(gliss(300,130,.10,0,1,(1,.3),.006,.03),0,1),(gliss(170,330,.09,0,1,(1,.2),.006,.03),.12,.8)],.3),-18),'gulp2':lambda:nrm(mixl([(gliss(170,60,.22,0,1,(1,.5,.3),.01,.05),0,1),(gliss(80,190,.16,0,1,(1,.4),.01,.05),.24,.9),(sub(60,36,.5,.01),.2,.7)],.8),-13),
'creak':lambda:rev(np.asarray(nrm(creak(1.1,70,3),-22)),1.4,.02,4000,.25),'creakbig':lambda:rev(np.asarray(nrm(creak(1.5,42,7),-19)+nrm(speed(creak(1.6,60,9),.6)[:int(1.5*SR)],-22)),2.0,.02,3600,.28),
'drone':lambda:nrm(sub(48,44,3.0,.8),-17),'deep':lambda:nrm(lp(speed(F['call_b'],.55),420),-19)[:int(2.4*SR)],
'knock4a':lambda:big(0),'knock4b':lambda:big(1),'knock4c':lambda:big(2),'knock4d':lambda:nrm(big(3),-10.5)+nrm(sub(52,26,1.2,.003),-13),
'knock4s':lambda:nrm(mixl([(tok(330,.07,1),t,1) for t in(.08,.24,.40,.56)]+[(sub(110,60,.12,.002),t,.6) for t in(.08,.24,.40,.56)],.9),-14.5),
'thud':lambda:nrm(mixl([(sub(82,38,.4,.003),0,1),(tok(190,.08,.6),0,.4)],.6),-15),'tap1':lambda:rev(np.asarray(nrm(tok(560,.05,.7),-19)),1.2,.01,5000,.25),
'heart':lambda:nrm(lp(F['heart'],700),-16)[:int(1.9*SR)],'swell':lambda:nrm(np.asarray(hp(F['shimmer'],300)[:int(2.2*SR)]),-22),'harp':lambda:nrm(F['shimmer'],-22)[:int(2.4*SR)],
'sniff':lambda:nrm(hp(speed(tak(F['breath'],0,1.),2.6),1200),-25)[:int(.35*SR)],'step1':lambda:nrm(lp(ste,1800),-21)[:int(.5*SR)],
'strain':lambda:nrm(speed(rope,.8),-19)[:int(1.6*SR)]+nrm(creak(1.6,60,5),-23),'strainx':lambda:nrm(speed(rope,.7),-19)[:int(1.9*SR)]+nrm(speed(rope,1.1),-22)[:int(1.9*SR)]+nrm(creak(1.9,50,6),-23),
'drag':lambda:nrm(lp(tak(F['stone'],.3,2.0),2400),-17)+nrm(creak(1.7,90,12),-23),'clap':lambda:nrm(mixl([(nb(.09,700,4500,.001,45),0,1),(nb(.08,900,4000,.001,50),.012,.7)],.25),-20),
'sizzle':lambda:nrm(nb(1.5,3200,9500,.06,2.0),-27),'ouch':lambda:nrm(gliss(520,900,.18,.02,9,(1,.4,.2),.01,.05),-25),
'squish':lambda:nrm(mixl([(nb(.22,250,1900,.02,12),0,1),(gliss(260,640,.20,.05,30,(1,.6,.4),.02,.05),.08,.5),(nb(.18,400,2600,.01,18),.24,.8)],.6),-16),
'drip':lambda:rev(np.asarray(nrm(gliss(850,1500,.06,0,1,(1,.15),.003,.02),-22)),1.6,.01,7000,.4),'yuck':lambda:nrm(animal(210,120,.45,8),-22),
'bones':lambda:rev(np.asarray(nrm(mixl([(tok(300+70*j,.05,.7),.055*j,1) for j in range(14)],1.1),-16)),1.2,.01,4600,.2),'bump3':lambda:nrm(mixl([(tok(210+20*j,.07,.7),.10*j,1) for j in range(7)]+[(sub(100,60,.1,.002),.10*j,.7) for j in range(7)],1.0),-14.5),
'breathin':lambda:nrm(speed(ls,1.0)[:int(1.5*SR)][::-1],-18)+nrm(sub(40,55,1.5,.5),-20),'breathout':lambda:nrm(ls,-17)[:int(1.6*SR)]+nrm(sub(58,36,1.5,.05),-18),
'eyes':lambda:rev(np.asarray(nrm(mixl([(tok(180,.09,1),0,1),(gliss(300,900,.18,0,1,(1,.4),.01,.05),.02,.35),(sub(55,40,.9,.01),0,.9)],1.1),-14)),1.8,.02,5000,.3),
'shutter':lambda:nrm(mixl([(tok(260,.07,1.3),0,1),(tok(390,.05,1),.05,.6)],.4),-15),'stomachr':lambda:nrm(animal(58,42,1.5,11),-15)+nrm(nb(1.4,60,260,.2,1.2),-22),
'slurp':lambda:nrm(mixl([(nb(.95,600,3600,.35,.3),0,.55),(gliss(220,900,.85,.12,27,(1,.6,.5,.3),.1,.08),.05,.5),(gliss(500,1400,.12,0,1,(1,.3),.01,.03),.92,.8)],1.2),-15.5),
'rattle':lambda:nrm(mixl([(tok(420+90*(j%3),.03,1.1),.052*j,1 if j%2 else .6) for j in range(9)]+[(hp(speed(F['jingle'],1.6),1800)[:int(.4*SR)],.0,.25)],.75),-16.5),
'stretch':lambda:nrm(creak(1.1,120,21),-20)+nrm(gliss(140,330,1.1,.03,5,(1,.6,.3),.1,.2),-25),'pat':lambda:nrm(nb(.10,150,1300,.002,32),-17),'grab':lambda:nrm(nb(.12,300,2600,.002,28),-16)+nrm(sub(90,60,.2,.003),-16),
'crack':lambda:nrm(mixl([(tok(700,.03,2),0,1),(tok(430,.05,2),.06,1),(nb(.3,400,5000,.001,16),.0,.9)],.6),-13),'cracks':lambda:nrm(tak(quake,1.0,1.8),-17),
'burstdoor':lambda:rev(np.asarray(nrm(mixl([(nb(.45,120,5000,.001,9),0,1),(sub(80,30,.8,.002),0,1.2),(tok(170,.12,1.5),0,.9),(tok(520,.05,1.5),.05,.6)],1.0),-11.5)),1.8,.01,5000,.2),
'spit':lambda:nrm(mixl([(nb(.16,500,5200,.002,18),0,1),(gliss(420,120,.18,0,1,(1,.5,.3),.004,.05),0,.8),(boing(130,.6),.08,.5)],.8),-15),
'stand':lambda:nrm(tak(st_,0,3.0),-14)+nrm(sub(30,46,2.8,.5),-16),'burp':lambda:nrm(mixl([(animal(74,48,.95,17),0,1),(animal(110,60,.7,19),.02,.6),(nb(.9,90,700,.05,2.5),0,.5)],1.1),-12.5),
'sign':lambda:nrm(mixl([(tok(240,.10,1.3),0,1),(boing(190,.6),.02,.5),(sub(90,50,.2,.002),0,.8)],.8),-14.5),'owl':lambda:rev(np.asarray(nrm(mixl([(gliss(430,400,.16,0,1,(1,.12),.03,.06),0,.8),(gliss(440,385,.5,.012,6,(1,.12),.04,.2),.30,1)],.9),-22)),2.4,.03,3500,.45),
'crackle':lambda:nrm(crackle(1.4),-26),'fire':lambda:nrm(crackle(2.8),-23),'sip':lambda:nrm(np.asarray(nb(.42,1400,5200,.2,.2)),-22)+nrm(gliss(500,1100,.42,.1,30,(1,.4),.2,.05),-29),'aah':lambda:nrm(gliss(150,118,.6,.012,5,(1,.7,.5,.35,.2),.06,.3),-23)}
S['whip']=lambda:nrm(hp(speed(F['whoosh'],1.5),250),-21)[:int(.55*SR)]
S['run']=lambda:nrm(speed(ste,1.5),-21)[:int(.72*SR)]
S['land']=lambda:nrm(mixl([(sub(105,46,.26,.003),0,1),(tok(240,.05,.5),0,.35)],.5),-19)
cnt={}
for n,t,g,*_ in C['c']['fx']:
    cnt[n]=cnt.get(n,0)+1;x=np.asarray(S[n]());
    if cnt[n]>1 and n not in('knock4a','knock4b','knock4c','knock4d','knock4s','snore','stand'):x=speed(x.astype(np.float32),[1.,1.07,.94,1.03,.97][cnt[n]%5])
    put('fx',fade(x,.002,.08),t,20*np.log10(max(g,.05)))
# ---------------- air
def loop(x,d):
    n=int(d*SR);o=np.zeros((n,2),np.float32);f=SR;p=0
    y=fade(x,1,1)
    while p<n:k=min(len(y),n-p);o[p:p+k]+=y[:k];p+=len(y)-f
    return o
put('amb',fade(loop(nrm(lp(F['wind'],2500),-34),TT),.3,.3),0)
for a_,b_ in((SH['above'],SH['notknock']),):put('amb',fade(loop(nrm(lp(ls,900),-27),b_-a_),.3,.3),a_)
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
for (a,b),(i,_) in zip(vt,C['c']['say']):XF=np.maximum(XF,np.interp(t,[a-.08,a,b-.05,b+.08],[0,1,1,0])*{'m7c':7,'m14d':6,'m14e':6,'m14g':5,'m11c':5,'m9a':4,'m26c':3,'m14b':3}.get(i,0))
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
y=limit(mix*g);e_=int(120.95*SR);k_=np.ones(len(y),np.float32);r_=int(.25*SR);k_[e_:e_+r_]=np.linspace(1,db(-4.5),r_);k_[e_+r_:]=db(-4.5);y=y*k_[:,None];print('final',lufs(y));w('mix.wav',y)
# how clear is each line
v=bus['voice'];b=butter(3,[250,4500],'bp',fs=SR,output='sos');V=sosfilt(b,v.mean(1));O=sosfilt(b,oth.mean(1));R={}
for (i,a) in C['c']['say']:
    p,q=int(a*SR),int((a+L[i]['d'])*SR);x=V[p:q];r=10*np.log10((x@x)/(O[p:q]@O[p:q]+1e-9));R[i]=round(float(r),1)
print(R);json.dump({k:max(-3,min(15,round((8.0-r)*.9+lv.get(k,0),1))) for k,r in R.items()},open('lift9.json','w'))
