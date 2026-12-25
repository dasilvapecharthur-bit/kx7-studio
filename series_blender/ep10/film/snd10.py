# the whole soundtrack of "The Masks"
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
for i,t in C['c']['say']:
    x=np.fromfile(f'snd/v_{i}.f32',np.float32);x=np.stack([x,x],1);x=hp(x,85 if i[0]=='m' else 60 if i[0]=='p' else 150);p=hp(x,2600,1)*(.42 if i[0]=='m' else .25);x=x+p
    x=comp(nrm(x,-19));x=nrm(x,-15.6 if i[0]=='m' else -15.2 if i[0]=='p' else -16.6)
    if i[0]=='p':y=speed(x,.94);x=y+.35*lp(y,220);x=rev(nrm(x,-15.2),2.6,.03,3600,.22)
    else:x=rev(x,1.2,.012,4800,.10) if i[0]=='k' else rev(x,1.3,.02,5200,.055)
    put('voice',x,t);vt.append((t,t+L[i]['d']*(1.06 if i[0]=='p' else 1)))
# ---------------- music : Arthur's own track of the series, from the first image to the last, nothing else
from scipy.ndimage import uniform_filter1d
M0=ld('/home/claude/kx7-studio/assets/bg_music.mp3')[:N].copy();h_=int(3*SR)
lv_=np.sqrt(uniform_filter1d((M0**2).mean(1),h_)+1e-9);lv_=20*np.log10(lv_);M0=M0*(10**(np.clip(-17.5-lv_,-6,9)*.6/20))[:,None].astype(np.float32);M0=nrm(M0,-14.8)
t_=np.arange(len(M0))/SR;q=lambda n,o=0:SH[n]+o
P_=[(0,0),(q('noon'),0),(q('noon',.4),-5),(q('quiet',1.6),-5),(q('bread'),1),(q('mid'),0),(q('wait'),-4),(q('twelve',.5),-4),(q('twelve',.8),-9),(q('nothing',1.9),-9),(q('each'),-5),(q('laugh'),1.2),(q('mitten'),1),(q('mitten',.4),-8),(q('ink',1),-7),(q('wrote'),-2),(q('mine'),-4),(q('sad'),-5),(q('good',1.8),-3),(q('street'),-6),(q('coming'),0),(q('b1'),0),(q('hat',1.2),-3),(q('time'),-8),(q('inhand'),-5),(q('years'),-5),(q('wrotome'),-4),(q('took'),-4),(q('tore',.3),-9),(q('tore',1.2),-6),(q('tore',1.7),1),(q('leave'),1),(q('ago'),0),(TT,0)]
put('mus',fade(M0*(10**(np.interp(t_,[p[0] for p in P_],[p[1] for p in P_])/20))[:,None].astype(np.float32),.05,.5),0,0)
# ---------------- effects
F={k:ld(f'snd/{k}.mp3') for k in('bong_a','wind','panic','knock','steps','rope','fire','fest','boots','steps_a','steps_b','paper_a','paper_b')}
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
bong=nrm(F['bong_a'],-14)+.55*nrm(np.pad(lp(speed(F['bong_a'],.5),900),((0,0),(0,0))),-16)[:len(F['bong_a'])]
bong=np.pad(speed(bong,.86),((0,10),(0,0)));rope=F['rope'];ste=F['steps']
class A_(np.ndarray):
    def __add__(a,b):
        a=np.asarray(a);b=np.asarray(b)
        if b.ndim==0:return (a+b).view(A_)
        n=max(len(a),len(b));o=np.zeros((n,2),np.float32);o[:len(a)]+=a;o[:len(b)]+=b;return o.view(A_)
    __radd__=__add__
_nrm=nrm
def nrm(x,d=-20):return _nrm(np.asarray(x),d).astype(np.float32).view(A_)
ns=lambda d,lo,hi,a=.01,p=2.:(lambda n:(sosfilt(butter(2,[lo,hi],'bp',fs=SR,output='sos'),rng.normal(0,1,(n,2)),axis=0)*(np.minimum(1,np.arange(n)/SR/a)*np.maximum(0,1-np.arange(n)/n)**p)[:,None]).astype(np.float32))(int(d*SR))
sg_=F['steps_a'];cheer=lambda d:nrm(F['fest'][int(3*SR):int((3+d)*SR)]+0,-19)+nrm(F['fire'][:int(d*SR)],-21)
heart=lambda:sum(nrm(np.pad(sub(f,40,.22,.006),((int(o*SR),0),(0,0))),g) for f,o,g in((72,.0,-14),(64,.24,-17),(72,.86,-14),(64,1.10,-17)))
pap=lambda k,o,d:nrm(F['paper_'+k][int(o*SR):int((o+d)*SR)],-20)
S={'bong':lambda:rev(bong,3.4,.03,5000,.36),'bongfar':lambda:rev(nrm(lp(bong,900),-24),3.4,.05,1800,.6),'wind':lambda:nrm(F['wind'],-23)[:4*SR],'steps':lambda:nrm(F['boots'],-25)[:int(2.4*SR)],'step1':lambda:nrm(ns(.24,180,1500,.012,2.4),-22),
'stepg':lambda:nrm(mixl([(sub(74,34,.55,.006),0,1),(ns(.38,120,1100,.02,2.),.0,1.1),(ns(.30,900,4200,.03,2.),.03,.28)],.8),-13.5),'cloth':lambda:nrm(swish(.6,1500),-28),'leather':lambda:nrm(lp(speed(F['rope'],.62),1800),-23)[:int(1.4*SR)]+nrm(creak(1.3,55,8),-27),
'paper':lambda:pap('a',.35,.9),'drum':lambda:rev(nrm(mixl([(sub(90,36,.7,.004),0,1),(tok(180,.09,.5),0,.4)],.9),-13),2.2,.02,3000,.3),'whoosh':lambda:nrm(swish(1.0,700),-21),'crowdup':lambda:nrm(F['panic'][int(.6*SR):int(2.9*SR)],-25),
'drone':lambda:nrm(sub(48,44,3.2,.8),-18),'knock':lambda:rev(nrm(F['knock'],-17),1.2,.01,4000,.2),'out':lambda:nrm(sub(110,38,.7,.004),-14)+nrm(swish(.5,500),-20),'drop':lambda:nrm(mixl([(tok(230,.07,.6),0,1),(tok(260,.06,.5),.10,.7),(tok(210,.06,.5),.22,.6),(tok(240,.05,.4),.33,.4)],.8),-18),
'gasp':lambda:nrm(np.asarray(ns(.42,900,4800,.10,1.2)),-25),'pop':lambda:nrm(mixl([(sub(260,520,.12,.004),0,1)],.2),-21),'tock':lambda:rev(nrm(np.pad(tok(310,.07,.6),((0,SR),(0,0))),-19),2.2,.02,5000,.4),'panic':lambda:nrm(F['panic'],-17)[:int(2.1*SR)],'heart':heart,
'sob':lambda:nrm(lp(F['panic'][int(5*SR):int(6.6*SR)],1200),-29),'doorb':lambda:rev(nrm(mixl([(np.asarray(creak(.45,85,4)),0,.35),(tok(150,.10,.6),.42,1)],1.0),-20),1.2,.01,3000,.2),'cheer':lambda:cheer(2.4),'wood':lambda:nrm(mixl([(tok(170,.09,.4),0,1)],.4),-19),
'snap':lambda:nrm(mixl([(ns(.10,1400,7000,.002,3),0,1),(tok(700,.03,1),0,.5)],.3),-19),'jingle':lambda:nrm(mixl([(tok(rng.uniform(2600,5200),.05,.1),rng.uniform(0,.5),rng.uniform(.3,1)) for _ in range(16)],1.),-25),'run':lambda:nrm(mixl([(ns(.16,250,2200,.008,2.6),i*.17,1-.1*(i%2)) for i in range(6)],1.2),-22),
'kick':lambda:nrm(mixl([(sub(170,60,.20,.002),0,1),(tok(320,.04,1),0,.35)],.4),-15),'slide':lambda:nrm(swish(.9,2600),-24),'throw':lambda:nrm(swish(.4,1300),-23),'splat':lambda:nrm(mixl([(ns(.28,200,2600,.002,3),0,1),(sub(130,60,.16,.002),0,.7)],.4),-16),'deep':lambda:nrm(sub(66,44,2.,.2),-22),
'breath':lambda:nrm(ns(1.6,300,1600,.6,1.2),-31),'soft':lambda:nrm(mixl([(ns(.35,120,900,.01,2.2),0,1),(sub(80,45,.25,.004),0,.6)],.5),-17),'stopm':lambda:nrm(np.asarray(swish(.7,600))[::-1],-20)+nrm(sub(64,38,1.2,.01),-17),'drip':lambda:rev(nrm(mixl([(sub(900,1500,.07,.003),0,1)],.8),-24),1.6,.01,5000,.3),
'fire':lambda:nrm(crackle(2.6),-27),'scratch':lambda:nrm(mixl([(ns(.13,2200,6500,.03,1),.16*i+.03*(i%3),.6+.4*(i%2)) for i in range(6)],1.2),-28),'snowc':lambda:nrm(ns(.5,250,2600,.02,1.8),-20),'tear':lambda:nrm(F['paper_b'][int(2.4*SR):int(4.6*SR)],-13.5),
'lights':lambda:rev(nrm(mixl([(tok(f,.35,.0),i*.07,.7) for i,f in enumerate((523,659,784,1047,1319))],2.2),-19),2.6,.02,6000,.4)}
S['whip']=lambda:nrm(swish(.42,1100),-20)
G=dict(bong=.5)
for n,t,g,*_ in C['c']['fx']:x=np.asarray(S[n]());put('fx',fade(x,.002,.12),t,20*np.log10(max(g,.05))+G.get(n,0))
# ---------------- air
def loop(x,d):
    n=int(d*SR);o=np.zeros((n,2),np.float32);f=SR;p=0
    y=fade(x,1,1)
    while p<n:k=min(len(y),n-p);o[p:p+k]+=y[:k];p+=len(y)-f
    return o
put('amb',fade(loop(nrm(lp(F['wind'],2500),-33),TT),.3,2),0);put('amb',fade(loop(nrm(F['fest'],-27),SH['mid']-SH['bread']),.25,.8),SH['bread']);put('amb',fade(loop(nrm(F['wind'],-28),SH['laugh']-SH['wait']),.3,.3),SH['wait']);put('amb',fade(loop(nrm(F['wind'],-27),SH['b1']-SH['nolaugh']),.4,1),SH['nolaugh'])
# ---------------- mix : the music steps back for each word, not further
t=np.arange(N)/SR;duck=np.zeros(N)
for a,b in vt:duck=np.maximum(duck,np.interp(t,[a-.22,a-.02,b-.05,b+.45],[0,1,1,0]))
lv=json.load(open('lift10.json')) if len(sys.argv)>1 else {}
dk=np.full(len(vt),7.5)
D=np.zeros(N)
for (a,b),(i,_) in zip(vt,C['c']['say']):D=np.maximum(D,np.interp(t,[a-.22,a-.02,b-.05,b+.45],[0,1,1,0])*(7.0+lv.get(i,0)))
mus=bus['mus']*(10**(-D/20))[:,None];mid=lp(hp(mus,500),3800);mus=mus-mid*(duck*.35)[:,None]
fx=bus['fx']*(10**(-D*.7/20))[:,None];oth=mus+fx+bus['amb']
mix=bus['voice']+oth
np.save('v.npy',bus['voice'].astype(np.float32));np.save('o.npy',oth.astype(np.float32))
end_=np.interp(t,[C['t']-1.6,C['t']+.35],[1,0])[:,None];mix=mix*end_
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
print(R);json.dump({k:max(-3,min(15,round((8.0-r)*.9+lv.get(k,0),1))) for k,r in R.items()},open('lift10.json','w'))
