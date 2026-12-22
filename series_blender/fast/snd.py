import sys,os,json;sys.path.insert(0,'/home/claude/lake');os.chdir('/home/claude/fast');json.dump([{'text':'x','start':0,'end':7.5}],open('words.json','w'))
from synth import *;import wave
def P(b,x,t,db=-12,pan=0.):put(b,x,t,db,pan)
def wh(t,d=.6,db=-12,a=200,b=3200):u=T(d);x=noise(d);P(sfx,filt(x,a,b)*np.sin(pi*u/d)**2.2,t-d*.5,db)
def imp(t,db=-6,f=48,d=1.4):P(sfx,boom(d,f),t,db);P(sfx,filt(noise(.12),200,3000)*np.exp(-T(.12)*40),t,db-6)
wind=filt(noise(9.2),180,900)[:N]*(.6+.4*np.sin(2*pi*.3*np.arange(N)/SR));P(sfx,wind,0,-30)
d=1.35;u=T(d);P(sfx,filt(noise(d),150,2600)*(u/d)**1.6*(1-(u/d)**14),0,-11);imp(1.30,-9,60,.6)
def al(t0,n,db):
    for i in range(n):
        u=T(.24)
        for k,f in enumerate((587,440)):P(sfx,filt(np.sign(np.sin(2*pi*f*T(.215)))*.6+np.sin(2*pi*f*T(.215)),250,3200)*env(int(.215*SR),.01,.03),t0+i*.444+k*.222,db)
al(1.86,2,-22);al(2.76,1,-15);wh(1.98,.25,-20,500,5000);wh(2.50,.35,-18)
wh(2.98,.55,-7,250,5000);P(sfx,sweep(700,60,.42,1.)*env(int(.42*SR),.02,.05),2.92,-13)   # into the horn, then nothing
P(sfx,sum(np.sin(2*pi*f*T(1.7)+.5*np.sin(2*pi*5*T(1.7))) for f in(146,196,293,294.5))*env(int(1.7*SR),.05,1.0),3.40,-15);imp(3.40,-4,42,1.8);wh(3.6,.9,-12)
wh(4.72,.35,-14,400,6000);u=T(.95);P(sfx,filt(noise(.95),180,4200)*(u/.95)**2.2,4.72,-6)
imp(5.67,-5,55,.7);[ (P(sfx,boom(.16,85),5.70+i*PI_,-12),P(sfx,filt(noise(.05),700,5000)*np.exp(-T(.05)*70),5.70+i*PI_,-17)) for PI_ in(pi/13,) for i in range(4)];al(5.75,2,-22)
wh(6.62,.35,-9,400,6000);P(sfx,filt(noise(.35),900,5000)*np.exp(-T(.35)*8),6.62,-14);imp(6.70,-12,70,.4);wh(7.2,.3,-24)
u=T(1.15);P(sfx,filt(sum(np.sin(2*pi*h*np.cumsum(33*(1+.12*u))/SR)/h for h in range(1,8)),28,320)*env(len(u),.4,.02),7.85,-9);P(sfx,filt(noise(1.15),200,1500)*(u/1.15)**2,7.85,-15)
b=load('/home/claude/kx7-studio/assets/bg_music.mp3')[:N].copy();m=np.ones(N)
for a,c,v in((2.98,3.40,0),(8.93,9.2,0)):m[int(a*SR):int(c*SR)]=v
q=np.hanning(1500);m=np.convolve(m,q/q.sum(),'same')[:,None];b*=10**(-24/20)/np.sqrt(np.mean(b**2));s=filt(rev(sfx,HALL,.16)[:N],40)
mx=b*m+s*.8;g=np.ones(N);g[-int(.12*SR):]=np.linspace(1,0,int(.12*SR));mx*=g[:,None];print(np.abs(mx).max());mx*=.7/np.abs(mx).max()
with wave.open('mix.wav','wb') as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mx*32767).astype(np.int16).tobytes())
