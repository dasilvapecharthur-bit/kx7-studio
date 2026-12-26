# sound of the test scene : voices already recorded, his own music, own effects . nothing is generated
import numpy as np,subprocess,wave
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.ndimage import uniform_filter1d
SR=48000;TT=13.6;N=int(TT*SR);rng=np.random.default_rng(3);S='/home/claude/e13/snd/';V='/home/claude/e15/snd/'
ld=lambda f,a=None,b=None:np.frombuffer(subprocess.run(['ffmpeg','-v','error']+(['-ss',str(a),'-t',str(b-a)] if a is not None else [])+['-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
flt=lambda x,f,k,o=2:sosfilt(butter(o,f,k,fs=SR,output='sos'),x,axis=0)
lp=lambda x,f:flt(x,f,'lp');hp=lambda x,f,o=2:flt(x,f,'hp',o);db=lambda d:10**(d/20)
def fade(x,a=.01,b=.05):x=x.copy();n=min(int(a*SR),len(x));m=min(int(b*SR),len(x));x[:n]*=np.linspace(0,1,n)[:,None];x[-m:]*=np.linspace(1,0,m)[:,None];return x
def nrm(x,d):h=min(len(x),SR//2);r=max(np.sqrt((x[i:i+h]**2).mean()) for i in range(0,max(1,len(x)-h//2),h//4));return x*(db(d)/(r+1e-9))
def rev(x,T=1.3,m=.05,br=5200):n=int(T*1.5*SR);w=rng.normal(0,1,(n,2))*np.exp(-6.9*np.arange(n)/(T*SR))[:,None];w=lp(hp(w,160),br);w/=np.sqrt((w**2).sum(0));y=np.stack([fftconvolve(x[:,c],w[:,c]) for c in(0,1)],1)*m;y[:len(x)]+=x*(1-m*.35);return y
def comp(x,th=-22,r=2.6):m=np.abs(x).max(1);e=np.maximum(flt(m,18,'lp',1),1e-5);d=20*np.log10(e*1.6);return x*(10**(np.where(d>th,(th-d)*(1-1/r),0)/20))[:,None]
B={k:np.zeros((N,2)) for k in('v','m','f')}
def put(b,x,t,g=0):
    i=int(t*SR);x=x*db(g)
    if i<0:x=x[-i:];i=0
    n=min(len(x),N-i);B[b][i:i+n]+=x[:n]
def voice(x,f,g):x=hp(x,f);x=x+hp(x,2600,1)*.42;return fade(rev(nrm(comp(nrm(x,-19)),g)),.004,.05)
P=.06;VO=[(97.49,99.26,.35),(99.75,101.16,2.35),(101.68,103.01,3.95),(103.38,104.80,5.45)]
for a,b,t in VO:put('v',voice(ld(V+'max_b.mp3',a-P,b+.12),85,-15.6),t-P)
b0=ld(V+'boy_a.mp3',5.39,7.60);put('v',voice(b0,130,-15.2),5.39+2.70)
M=ld('/home/claude/kx7-studio/assets/bg_music.mp3')[:N].astype(float);l=20*np.log10(np.sqrt(uniform_filter1d((M**2).mean(1),3*SR)+1e-7));M=nrm(M*(10**(np.clip(-17.5-l,-6,9)*.6/20))[:,None],-14.6)
t=np.arange(N)/SR;G=[(0,1.5),(.3,1.5),(.5,-2),(3.4,-2),(3.8,-1),(5.4,-1.5),(6.95,-1),(7.05,-4),(8.1,-5.5),(10.2,-5),(11.1,-6),(11.3,1.5),(11.9,1),(12.5,-2.5),(13.0,-4),(13.6,-6)]
v=np.sqrt(np.maximum(uniform_filter1d((B["v"]**2).mean(1),int(.12*SR)),0));du=-2.8*np.clip(v/db(-22),0,1);du=uniform_filter1d(du,int(.15*SR))
put('m',fade(M*(10**((np.interp(t,[g[0] for g in G],[g[1] for g in G])+du)/20))[:,None],.03,.25),0)
n=N;w=rng.normal(0,1,(n,2));wind=lp(hp(w,180),620)*(.6+.4*np.sin(2*np.pi*.21*t+1))[:,None];put('f',fade(nrm(wind,-36),.4,.4),0)
F={k:ld(S+k+'.mp3') for k in('cheer','steps','jingle','rope','stone','breath','shimmer','gull')}
put('f',nrm(F['gull'][:int(1.6*SR)],-32),.1)
sw=lambda d,c:flt(rng.normal(0,1,(int(d*SR),2)),[c*.5,c*2],'bp')*(np.sin(np.pi*np.arange(int(d*SR))/SR/d)**2)[:,None]
put('f',nrm(lp(F['steps'][:int(3.6*SR)],3500),-27),.2)
put('f',nrm(sw(.5,1400),-27),3.5);put('f',nrm(F['jingle'][:int(.5*SR)],-33),4.25)
cloth=lambda d,g,t:put('f',nrm(sw(d,2600),g),t)
cloth(.45,-33,4.3);cloth(.5,-31,5.45);cloth(.5,-33,7.2);cloth(.4,-34,9.2);cloth(.7,-29,11.75)
th=np.sin(2*np.pi*95*t[:int(.25*SR)]*(1-.6*t[:int(.25*SR)]))*np.exp(-t[:int(.25*SR)]/.06);put('f',nrm(np.stack([th,th],1),-27),5.98)# the hand on the shoulder
put('f',nrm(F['breath'][:int(.8*SR)],-30),7.35)
c=fade(nrm(F['cheer'][:int(2.5*SR)],-17.5),.01,.3);k=np.interp(np.arange(len(c))/SR,[0,.9,1.5,2.4],[1,1,.38,.25])[:,None];mu=lp(c,900);q=np.interp(np.arange(len(c))/SR,[0,.8,1.5],[0,0,1])[:,None];put('f',c*k*(1-q)+mu*k*1.7*q,11.3)
hb=lambda t0,g:put('f',nrm(np.stack([np.sin(2*np.pi*52*t[:int(.3*SR)])*np.exp(-t[:int(.3*SR)]/.08)]*2,1),g),t0)
for x in(10.55,10.80,12.55,12.80,13.25):hb(x,-23)
x=B['v']+B['m']+B['f'];x=np.tanh(x*1.05)/1.05 if np.abs(x).max()>.9 else x
wv=lambda f,x:wave.open(f,'wb')
def save(f,x):
    w=wave.open(f,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes());w.close()
save('raw.wav',x);subprocess.run('ffmpeg -v error -y -i raw.wav -af loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000 mix.wav'.split())
for a,b,t0 in VO+[(5.45,7.46,8.15)]:
    i,j=int(t0*SR),int((t0+b-a)*SR);r=lambda q:20*np.log10(np.sqrt((q[i:j]**2).mean())+1e-9);print('voice %.1f'%r(B['v']),'music %.1f'%r(B['m']),'fx %.1f'%r(B['f']))
print(subprocess.run('ffmpeg -hide_banner -i mix.wav -af ebur128=peak=true -f null -'.split(),capture_output=True,text=True).stderr[-420:])
