# matches a harsh ElevenLabs take to the tone of the channel's good voices : static EQ + dynamic de-esser + de-fizz
import numpy as np,wave,sys
from scipy.signal import stft,istft
from scipy.ndimage import uniform_filter1d,maximum_filter1d
def rd(f):
    w=wave.open(f);return np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float)/32768
B=((80,250),(250,500),(500,1000),(1000,2000),(2000,4000),(4000,7000),(7000,12000),(12000,16000));TV=np.array([-7.2,-5.0,-5.5,-9.2,-11.7,-15.8,-23.1,-32.0]);SI=-4.3
x=rd(sys.argv[1]);n=len(x);ker=dict(fs=48000,nperseg=1536,noverlap=1152)
def cls(P,f):
    lo=P[(f>80)&(f<1000)].sum(0);hi=P[(f>4000)&(f<12000)].sum(0);T=lo+hi;a=T>np.percentile(T,95)*1e-2;return a&(lo>4*hi),a&(hi>lo),lo,hi,T
f,t,Z=stft(x*.6,**ker);eq=np.zeros(8);cen=np.log([np.sqrt(a*b) for a,b in B])
for it in range(6):
    G=10**(np.interp(np.log(np.maximum(f,20)),cen,eq)/20);P=np.abs(Z*G[:,None])**2;vo,si,lo,hi,T=cls(P,f);c=np.array([10*np.log10(P[(f>=a)&(f<b)][:,vo].sum()/P[:,vo].sum()) for a,b in B]);eq=np.clip(eq+.8*(TV-c),-11,6.5);eq-=eq[1]*.0
print('EQ',np.round(eq,1));G=10**(np.interp(np.log(np.maximum(f,20)),cen,eq)/20);G*=1/np.sqrt(1+(70/np.maximum(f,1))**8);Y=Z*G[:,None]
# de-esser : high band may not exceed the reference level relative to vowels
P=np.abs(Y)**2;vo,si,lo,hi,T=cls(P,f);ref=T[vo].mean();hb=P[f>3500].sum(0);lim=ref*10**((SI-2.0)/10)
gd=np.minimum(1,(lim/np.maximum(hb,1e-12))**.5*1.0);gd=np.where(hb>lim,gd**.92,1.);gd=-maximum_filter1d(-gd,3);gd=uniform_filter1d(gd,3)
sh=1/(1+np.exp(-(np.log2(np.maximum(f,1))-np.log2(3300))*5));Y=Y*(1-sh[:,None]*(1-gd[None]))
# de-fizz : during vowels, pull the noisy floor above 6 kHz
_,y=istft(Y,**ker);y=y[:n];y=np.pad(y,(0,n-len(y)));y*=.72/abs(y).max()
with wave.open(sys.argv[2],'wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(48000);w.writeframes((y*32767).astype(np.int16).tobytes())
print('part de trames dessifflees %.2f, mediane %.1f dB'%((gd<.9).mean(),20*np.log10(np.median(gd[gd<.9]))))
