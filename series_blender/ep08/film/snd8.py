# the whole soundtrack of "The Bell"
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
    x=np.fromfile(f'snd/v_{i}.f32',np.float32);x=np.stack([x,x],1);x=hp(x,85 if i[0]!='n' else 150);p=hp(x,2600,1)*.42;x=x+p
    x=comp(nrm(x,-19));x=nrm(x,-15.6 if i in('m12','m13','m14','m15') else -16.4 if i[0]=='m' else -17.8)
    if i in('n2','n3'):x=rev(x,2.4,.03,4200,.34)
    elif i[0] in'an':x=rev(x,1.1,.012,4800,.13)
    else:x=rev(x,1.3,.02,5200,.055)
    put('voice',x,t);vt.append((t,t+L[i]['d']))
# ---------------- music : the score, and under it the music of the series in the same key
def xf(a,b,at,cut,f=.35):# keep a until 'at', then b from 'cut'
    n=int(f*SR);i=int(at*SR);j=int(cut*SR);w=np.sin(np.linspace(0,np.pi/2,n))[:,None];return np.concatenate([a[:i],a[i:i+n]*w[::-1]+b[j:j+n]*w,b[j+n:]])
m1,m2,m3=[ld(f'snd/mus{k}.mp3') for k in(1,2,3)]
def env(x,pts):# (time,gain db) on the clip
    t=np.arange(len(x))/SR;return x*(10**(np.interp(t,[p[0] for p in pts],[p[1] for p in pts])/20))[:,None]
t_=SH['still']+3.2
put('mus',env(m1,[(0,7),(6,9),(12,5),(20,3),(34,0),(46,1),(50,8),(t_-1,9),(t_+1.4,-50),(80,-70)]),0,-2)
# awakening : the storm falls on the square, the last chord dies when the eye looks
E0=SH['square']-12.05;end=SH['eye']+2.35
def best(x,at,lo,hi):# splice point that sounds alike
    n=int(1.2*SR);A=np.abs(np.fft.rfft((x[int(at*SR):int(at*SR)+n].mean(1))*np.hanning(n)))[:6000];b=(-9,0)
    for c in np.arange(lo,hi,.02):
        B=np.abs(np.fft.rfft((x[int(c*SR):int(c*SR)+n].mean(1))*np.hanning(n)))[:6000];q=(A@B)/np.sqrt((A@A)*(B@B));b=max(b,(q,c))
    return b
need=43.05-(end-E0);q,c=best(m2,23.2,23.2+need-.25,23.2+need+.25);print('raccord 2',q,need);M2=xf(m2,m2,23.2,23.2+need);put('mus',env(M2,[(0,2),(8,2),(11.9,1),(12.1,1.5),(60,1.5)]),E0,0)
# the answer : quiet piano, then everything opens when it answers
T3=SH['glow']-29.0;off=SH['breath']+.3-T3;b3=m3.copy()
want=SH['ilo']+1.2-SH['glow'];have=59.0-29.0;ext=want-have;print('allonger de',ext)
if ext>1:
    qs=[]
    for a in np.arange(44,57,.1):
        n=int(1.0*SR);A=np.abs(np.fft.rfft(m3[int(a*SR):int(a*SR)+n].mean(1)*np.hanning(n)))[:6000]
        for d in np.arange(ext-1.2,ext+1.2,.05):
            if a-d<30:continue
            B=np.abs(np.fft.rfft(m3[int((a-d)*SR):int((a-d)*SR)+n].mean(1)*np.hanning(n)))[:6000];qs.append(((A@B)/np.sqrt((A@A)*(B@B)),a,d))
    q,a,d=max(qs);print('raccord 3',q,a,d);b3=xf(m3,m3,a,a-d,.30)
b3=fade(b3[int(off*SR):],1.2,3.0);put('mus',env(b3,[(0,9),(6,7),(20,6),(29-off-.4,4),(29-off,1.5),(29-off+34,1.5),(29-off+40,6),(90,7)]),SH['breath']+.3,0)
def base(semi):
    k=2**(semi/12);return ld('/home/claude/kx7-studio/assets/bg_music.mp3',f'-af rubberband=pitch={k:.6f}')
def bg(semi,a,b,g,fi=1.,fo=1.,start=0,hpf=0):
    x=base(semi)[int(start*SR):int((start+b-a)*SR)]
    if hpf:x=hp(x,hpf)
    put('mus',fade(nrm(x,-20),fi,fo),a,g)
# one music at a time (Arthur, 24/12 : two musics were playing together around 1:30)
_t=np.arange(N)/SR;_x=SH['ear']-.4
bus['mus']*=np.sin(np.clip((_t-_x)/1.6,0,1)*np.pi/2)[:,None].astype(np.float32)      # the score comes in ...
bg(-4,.35,_x+1.6,2.2,.8,1.6)                                                          # ... as the series music leaves
bus['mus']*=(10**(np.interp(_t,[SH['end']-.5,SH['end']+1.5],[0,2.5])/20))[:,None].astype(np.float32)
# ---------------- effects
F={k:ld(f'snd/{k}.mp3') for k in('bong_a','bong_b','ting_a','ting_b','call_a','call_b','quake_a','quake_b','rise','breath','rope','panic','wind','sunset','gull','steps','knock','chalk','heart','fall','jingle','stone','cheer','whoosh','shimmer','thrum')}
def sub(f0,f1,d,a=.02):
    n=int(d*SR);t=np.arange(n)/SR;f=f0*(f1/f0)**(t/d);p=2*np.pi*np.cumsum(f)/SR;x=np.sin(p)*np.minimum(1,t/a)*np.exp(-3.2*t/d);return np.stack([x,x],1).astype(np.float32)
bong=nrm(F['bong_a'],-14)+.55*nrm(np.pad(lp(speed(F['bong_a'],.5),900),((0,0),(0,0))),-16)[:len(F['bong_a'])];ting=nrm(F['ting_b'],-20);tk=lambda k:speed(ting,k)
hard=lambda x,k:np.tanh(x*k)/np.tanh(k)
S={'bong':lambda:rev(bong,3.0,.02,6000,.30),'ting':lambda:rev(tk(.92)+.35*np.pad(tk(1.84),((0,len(tk(.92))-len(tk(1.84))),(0,0))),2.4,.02,9000,.42),'ting2':lambda:rev(np.pad(tk(1.16),((0,SR),(0,0))),3.2,.05,7000,.6),
'deep':lambda:nrm(lp(speed(F['call_b'],.55),420),-19),'rope':lambda:nrm(F['rope'][SR//2:],-25),'strain':lambda:nrm(F['rope'],-23),'gull':lambda:nrm(F['gull'],-16),'steps':lambda:nrm(F['steps'],-24)[:int(2.6*SR)],'steps2':lambda:rev(nrm(F['steps'],-23)[:int(3.4*SR)],1.2,.02,4000,.2),
'chalk':lambda:nrm(F['chalk'],-20),'knock':lambda:nrm(F['knock'],-21),'thrum':lambda:nrm(lp(F['thrum'],500),-15)+np.pad(nrm(sub(58,49,2.6,.25),-17),((0,max(0,len(F['thrum'])-int(2.6*SR))),(0,0)))[:len(F['thrum'])],
'wind':lambda:nrm(F['wind'],-27)[:4*SR],'heart':lambda:nrm(lp(F['heart'],700),-17)[:int(2.4*SR)],'heart2':lambda:nrm(lp(speed(F['heart'],.8),500),-15)[:int(3.2*SR)],'drop':lambda:nrm(F['fall'],-17)+np.pad(nrm(sub(70,38,.8,.004),-17),((0,len(F['fall'])-int(.8*SR)),(0,0))),'lamp':lambda:nrm(hp(F['jingle'],900),-27)[:int(1.2*SR)],
'hbdrop':lambda:rev(sum(np.pad(tk(k)*g,((int(o*SR),int((1.4-o)*SR)),(0,0)))[:int(2.4*SR)] for k,g,o in((1.0,1,0),(1.12,.7,.26),(1.05,.5,.45),(1.2,.35,.58),(1.1,.25,.67)) if 1) if 0 else np.concatenate([tk(1.0)[:int(.26*SR)],tk(1.12)[:int(.2*SR)]*.7,tk(1.05)[:int(.13*SR)]*.5,tk(1.2)*.4]),2.2,.02,8000,.35),
'runs':lambda:nrm(speed(F['steps'],2.6),-21)[:int(1.1*SR)],'tick':lambda:np.zeros((10,2),np.float32),'wake':lambda:nrm(lp(F['shimmer'],3000),-22)+0,'quake':lambda:nrm(F['quake_b'],-15)[:int(8*SR)],'jingle':lambda:nrm(F['jingle'],-21),'panic':lambda:nrm(F['panic'][int(1.5*SR):],-19)[:4*SR],'horn':lambda:nrm(lp(speed(F['call_a'],1.5),900),-22)[:int(1.6*SR)],
'rise':lambda:nrm(F['rise'],-15),'roar':lambda:rev(nrm(speed(F['call_a'],.62),-14)[:int(6*SR)],3.5,.03,3500,.35),'stone':lambda:nrm(F['stone'],-17),'breath':lambda:nrm(F['breath'],-17),'hum':lambda:nrm(lp(speed(F['call_b'],.7),900),-21)[:int(4*SR)],'wake2':lambda:nrm(F['shimmer'],-17),
'call':lambda:rev(nrm(F['call_a'],-13)[:int(7.5*SR)],4.2,.04,5000,.45),'call2':lambda:rev(nrm(lp(speed(F['call_a'],1.18),2600),-17)[:int(6*SR)],5.0,.12,2600,.75),'cheer':lambda:nrm(F['cheer'],-18),'whoosh':lambda:nrm(F['whoosh'],-16),'farbong':lambda:rev(nrm(lp(speed(F['bong_a'],1.12),1500),-18),5.5,.10,2200,.8)}
G=dict(bong=1.5,ting=2,thrum=1.5)
for n,t,g,*_ in C['c']['fx']:
    x=S[n]();put('fx',fade(x,.004,.25),t,20*np.log10(max(g,.05))+G.get(n,0))
for n,o,f0,f1,d,g in(('square',0,62,30,2.2,-12),('rise',.4,58,26,3.2,-10),('eye',1.25,70,32,1.4,-14),('glow',0,64,33,2.6,-11),('alone',.55,60,41,2.4,-12),('second',1.5,58,30,3.,-11)):put('fx',nrm(sub(f0,f1,d,.01),g),SH[n]+o)
# ---------------- air of each place
def loop(x,d):
    n=int(d*SR);o=np.zeros((n,2),np.float32);f=SR;p=0
    y=fade(x,1,1)
    while p<n:k=min(len(y),n-p);o[p:p+k]+=y[:k];p+=len(y)-f
    return o
put('amb',fade(loop(nrm(F['sunset'],-31),SH['climb']-3),.5,3),0);put('amb',fade(loop(nrm(F['wind'],-29),SH['glow']-SH['edge']-1.5),2.5,1.5),SH['edge']+1.5);put('amb',fade(loop(nrm(F['sunset'],-32),TT-SH['wakes']),1.5,2),SH['wakes'])
for a,b,d in((SH['under']+1.6,SH['pull'],-16),(SH['eyes'],SH['crack'],-14)):# under the clouds : no air, only pressure
    i,j=int(a*SR),int(b*SR);bus['amb'][i:j]*=db(d);x=nrm(lp(rng.normal(0,1,(j-i,2)).astype(np.float32),110,3),-24);put('amb',fade(x,.05,.05),a)
# ---------------- mix : the music steps back for each word, not further
t=np.arange(N)/SR;duck=np.zeros(N)
for a,b in vt:duck=np.maximum(duck,np.interp(t,[a-.22,a-.02,b-.05,b+.45],[0,1,1,0]))
lv=json.load(open('lift8.json')) if len(sys.argv)>1 else {}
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
print(R);json.dump({k:max(-3,min(15,round((8.0-r)*.9+lv.get(k,0),1))) for k,r in R.items()},open('lift8.json','w'))
