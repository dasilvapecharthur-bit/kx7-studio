import numpy as np,wave,sys
from scipy.signal import stft
B=((80,250),(250,500),(500,1000),(1000,2000),(2000,4000),(4000,7000),(7000,12000),(12000,16000))
def rd(f):
    w=wave.open(f);x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float)/32768;return x.reshape(-1,w.getnchannels()).mean(1)
for n in sys.argv[1:]:
    x=rd(n);f,t,Z=stft(x,48000,nperseg=2048,noverlap=1024);P=np.abs(Z)**2;lo=P[(f>80)&(f<1000)].sum(0);hi=P[(f>4000)&(f<12000)].sum(0);T=lo+hi;act=T>np.percentile(T,95)*1e-2
    vo=act&(lo>4*hi);si=act&(hi>lo)
    q=lambda m:' '.join('%6.1f'%(10*np.log10(P[(f>=l)&(f<h)][:,m].sum()/P[:,m].sum()+1e-12)) for l,h in B)
    print(n.split('/')[-1][:26].ljust(27),'voyelles',q(vo),'| siffl. part %.2f niveau %.1f'%(si.sum()/act.sum(),10*np.log10(T[si].mean()/T[vo].mean())) if si.any() else '')
