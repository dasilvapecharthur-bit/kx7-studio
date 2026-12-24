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
def box_(x,k=.22):# the voice behind a wooden mask
    y=sosfilt(butter(2,[520,1500],'bp',fs=SR,output='sos'),x,axis=0);d=int(.0021*SR);y2=y.copy();y2[d:]+=.55*y[:-d];return x*(1-k*.5)+y2*k*1.3
for i,t in C['c']['say']:
    x=np.fromfile(f'snd/v_{i}.f32',np.float32);x=np.stack([x,x],1);x=hp(x,85 if i[0] in 'my' else 150);p=hp(x,2600,1)*.42;x=x+p
    x=comp(nrm(x,-19));x=nrm(x,-15.6 if i[0]=='m' else -16.2 if i[0]=='y' else -17.0)
    if i[0] in 'oy':x=box_(x)
    if i=='b3':x=box_(x,.35)
    x=rev(x,3.0,.05,4200,.34) if i[0]=='y' else rev(x,1.1,.012,4800,.10) if i[0] in 'bo' else rev(x,1.3,.02,5200,.055)
    put('voice',x,t);vt.append((t,t+L[i]['d']))
# ---------------- music : Arthur's own track of the series, from the first image to the last, nothing else
from scipy.ndimage import uniform_filter1d
M0=ld('/home/claude/kx7-studio/assets/bg_music.mp3')[:N].copy();h_=int(3*SR)
lv_=np.sqrt(uniform_filter1d((M0**2).mean(1),h_)+1e-9);lv_=20*np.log10(lv_);M0=M0*(10**(np.clip(-17.5-lv_,-6,9)*.6/20))[:,None].astype(np.float32);M0=nrm(M0,-14.8)
t_=np.arange(len(M0))/SR;P_=[(0,0),(SH['silence']-.1,0),(SH['silence']+.35,-9),(SH['mayor']-.2,-9),(SH['mp'],-3),(SH['all'],0),(SH['click']+1.40,0),(SH['click']+1.75,-7),(SH['hands'],-6),(SH['turn']+.4,0),(SH['ring']+.6,1.5),(SH['step'],0),(SH['kneel'],-3),(SH['back'],-3.5),(SH['tight'],-3),(SH['again']+.2,.8),(SH['midnight'],0),(SH['click2']+1.40,1),(SH['click2']+1.7,-5),(SH['girl']+1.2,-3),(TT,0)]
put('mus',fade(M0*(10**(np.interp(t_,[p[0] for p in P_],[p[1] for p in P_])/20))[:,None].astype(np.float32),.05,.5),0,0)
# ---------------- effects
F={k:ld(f'snd/{k}.mp3') for k in('bong_a','call_b','chalk','cheer','fall','heart','jingle','knock','rope','steps','stone','whoosh','wind','breath','click_a','click_b','boots_a','boots_b','ting_b')}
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
S={'bong':lambda:rev(bong,3.4,.03,5000,.36),'snow':lambda:nrm(F['wind'],-30)[:3*SR],'wind':lambda:nrm(F['wind'],-23)[:4*SR],'steps':lambda:nrm(ste,-26)[:int(2.4*SR)],'step1':lambda:nrm(lp(ste,1800),-20)[:int(.55*SR)],
'creak':lambda:rev(nrm(creak(1.1,70,3),-23),1.6,.02,4000,.3),'carve':lambda:nrm(F['chalk'],-17)[:int(1.2*SR)]+nrm(creak(1.2,150,9),-24)[:int(1.2*SR)],'cloth':lambda:nrm(swish(.6,1500),-28),'fire':lambda:nrm(crackle(3.4),-27),'spoon':lambda:nrm(hp(speed(F['jingle'],1.3),1500),-31)[:int(.8*SR)],
'crowd':lambda:nrm(lp(F['cheer'],900),-27)[:int(3*SR)],'tock':lambda:rev(nrm(np.pad(tok(310,.07,.6),((0,SR),(0,0))),-19),2.2,.02,5000,.4),'deep':lambda:nrm(lp(speed(F['call_b'],.55),420),-20)[:int(3*SR)],
'strain':lambda:nrm(speed(rope,.8),-20)[:int(2.0*SR)]+nrm(creak(2.0,60,5),-24),'strainx':lambda:sum(nrm(np.roll(speed(rope,k_),int(o*SR),0),-23)[:int(2.9*SR)] for k_,o in((.7,.2),(.9,1.1),(1.1,1.7)) )+sum(nrm(creak(2.9,f_,q_),-25) for f_,q_ in((50,6),(80,7),(120,8))),
'crowdlow':lambda:nrm(lp(F['boots_a'],1500),-25)[:int(3*SR)],'heart':lambda:nrm(lp(F['heart'],700),-17)[:int(1.9*SR)],
'click':lambda:rev(nrm(mixl([(tok(1450,.022,1.6),0,1),(tok(2300,.015,1.2),.035,.7),(tok(820,.05,.6),.075,.55)],1.6),-13),2.4,.02,8000,.34),
'breathin':lambda:nrm(hp(speed(F['breath'],1.5),500),-26)[:int(1.4*SR)],'turnall':lambda:rev(nrm(swarm(90,1.6,.10,300,900,4),-14)+nrm(creak(1.6,130,11),-21)+nrm(sub(70,36,1.6,.01),-16),2.6,.02,5000,.3),
'tok':lambda:rev(nrm(np.pad(tok(520,.06,1.3),((0,SR),(0,0))),-13),1.8,.015,6000,.28),'toks':lambda:rev(nrm(swarm(150,1.4,.028,360,1000,5),-12)+nrm(sub(62,40,1.4,.005),-17),2.8,.02,6000,.34),
'drone':lambda:nrm(sub(48,44,3.5,.8),-18),'flash':lambda:nrm(F['whoosh'],-22)[:int(.8*SR)]+nrm(sub(80,40,.8,.005),-16),'flick':lambda:nrm(lp(F['whoosh'],1400),-20)[:int(.6*SR)]+nrm(mixl([(sub(60,38,.6,.004),0,1)],.6),-15),
'boots':lambda:nrm(F['boots_b'][int(1.0*SR):],-16)[:int(3.2*SR)],'drop':lambda:rev(nrm(mixl([(tok(420,.09,1),0,1),(tok(470,.07,.8),.30,.55),(tok(450,.05,.6),.46,.3),(tok(480,.04,.5),.55,.18)],1.8),-14),2.0,.02,5000,.3),'wood1':lambda:rev(nrm(np.pad(tok(700,.035,.5),((0,SR//2),(0,0))),-22)+.0,1.2,.01,5000,.2)}
S['whip']=lambda:nrm(hp(speed(F['whoosh'],1.5),250),-21)[:int(.55*SR)]
S['run']=lambda:nrm(speed(ste,1.5),-21)[:int(.72*SR)]
S['land']=lambda:nrm(mixl([(sub(105,46,.26,.003),0,1),(tok(240,.05,.5),0,.35)],.5),-19)
G=dict(bong=.5)
for n,t,g,*_ in C['c']['fx']:
    g*={('tok',int(SH['wood'])):.5,('bong',int(SH['strokes']+.1)):.75,('bong',int(SH['midnight']+.95)):.62}.get((n,int(t)) if n!='bong' or abs(t-SH['strokes']-.1)<.3 or t>90 else 0,1);x=np.asarray(S[n]());put('fx',fade(x,.002,.2),t,20*np.log10(max(g,.05))+G.get(n,0))
for n,o,f0,f1,d,g in(('monster',1.3,60,34,2.0,-14),('there',.1,55,38,2.4,-14),('girl',.9,52,36,2.6,-15)):put('fx',nrm(sub(f0,f1,d,.01),g),SH[n]+o)
# ---------------- air
def loop(x,d):
    n=int(d*SR);o=np.zeros((n,2),np.float32);f=SR;p=0
    y=fade(x,1,1)
    while p<n:k=min(len(y),n-p);o[p:p+k]+=y[:k];p+=len(y)-f
    return o
put('amb',fade(loop(nrm(lp(F['wind'],2500),-33),TT),.3,2),0);put('amb',fade(loop(nrm(F['wind'],-29),SH['mp']-SH['silence']+1),.2,1.5),SH['silence']);put('amb',fade(loop(nrm(F['wind'],-29),4.5),.05,1.5),SH['click']+1.3)
# ---------------- mix : the music steps back for each word, not further
t=np.arange(N)/SR;duck=np.zeros(N)
for a,b in vt:duck=np.maximum(duck,np.interp(t,[a-.22,a-.02,b-.05,b+.45],[0,1,1,0]))
lv=json.load(open('lift9.json')) if len(sys.argv)>1 else {}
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
print(R);json.dump({k:max(-3,min(15,round((8.0-r)*.9+lv.get(k,0),1))) for k,r in R.items()},open('lift9.json','w'))
