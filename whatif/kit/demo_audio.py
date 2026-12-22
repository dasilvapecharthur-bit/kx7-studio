"""Synth score + SFX for demo.js (24 s, no voice, original, no samples)."""
import numpy as np;from scipy.signal import butter,sosfilt;from scipy.io import wavfile
R=48000;D=24;N=R*D;t=np.arange(N)/R;rg=np.random.default_rng(4);M=np.zeros((N,2))
lp=lambda x,f,o=2:sosfilt(butter(o,f,'low',fs=R,output='sos'),x);hp=lambda x,f:sosfilt(butter(2,f,'high',fs=R,output='sos'),x)
def add(x,at,g=1,p=0):
    i=int(at*R);x=x[:max(0,N-i)];M[i:i+len(x),0]+=x*g*(1-max(p,0));M[i:i+len(x),1]+=x*g*(1+min(p,0))
def boom(d=2.2):
    u=np.arange(int(d*R))/R;return np.sin(2*np.pi*(38*u+26*(1-np.exp(-u*9))/9*4))*np.exp(-u*2.2)+lp(rg.normal(size=len(u)),260)*np.exp(-u*7)*2.2
def note(f,d,a=.02,r=.5,cut=1600):
    u=np.arange(int(d*R))/R;x=sum(((f*k*u+ph)%1-.5) for k,ph in((1,0),(1.004,.3),(.996,.7),(.5,.1)));return lp(x,cut)*np.minimum(1,u/a)*np.minimum(1,(d-u)/r)
for c,(at,f) in enumerate([(0,36.7),(3.2,43.65),(7,32.7),(10.6,36.7),(15,36.7),(19.5,49)]):
    d=[3.4,4,3.8,2.1,4.7,4.5][c]
    for k in(1,2,3,4.756):add(note(f*k*2,d,.3,.6,500+at*45),at,.10/k**.4,(k%2-.5)*.6)
for at in(0,3.2,7):add(boom(),at,.75)
add(boom(3.4),12.6,1.05);add(boom(4),22.4,.8)
for i in range(int(12.4/.25)):
    if i%2==0 or i>28:u=np.arange(int(.12*R))/R;add(hp(rg.normal(size=len(u)),6500)*np.exp(-u*60),i*.25,.09+.05*(i%4==0),.3*(-1)**i)
for i in range(int(7.4/.1875)):add(note(73.4*[1,1,1.5,1,1.189,1,1.5,2][i%8],.2,.005,.12,700+i*70),15+i*.1875,.10+.0022*i,.4*(-1)**i)
u=np.arange(int(2*R))/R;add(hp(rg.normal(size=len(u)),900)*(u/2)**3,10.6,.30)
w=lp(rg.normal(size=int(3.2*R)),900);v=np.arange(len(w))/R;w=w*(.7+.3*np.sin(v*3));k=int(2.55*R);w[k:]=lp(w,170)[k:]*2.6;add(w*np.minimum(1,v*4)*np.minimum(1,(3.2-v)*6),0,.55)
q=int(12.52*R);g=np.ones(N);g[int(12.42*R):q]=np.linspace(1,0,q-int(12.42*R));g[q:int(12.6*R)]=0;M*=g[:,None]
M[-int(.5*R):]*=np.linspace(1,0,int(.5*R))[:,None];M=np.tanh(M*1.25);M*=.86/np.abs(M).max();wavfile.write('demo.wav',R,(M*32767).astype(np.int16))
