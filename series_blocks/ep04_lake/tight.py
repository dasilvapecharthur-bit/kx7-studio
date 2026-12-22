# voix.mp3 + mots.json -> voice.wav + words.json/w2.json : trims dead air (keeps written pauses), light tempo
import json,sys,subprocess,numpy as np,wave
SR=48000;TP=float(sys.argv[1]) if len(sys.argv)>1 else 1.06;GAP=.62;KEEP=.27
R='/home/claude/kx7-studio/relais/town/2026-12-23-lake/';W=json.load(open(R+'mots.json'));W=W if isinstance(W,list) else W.get('words') or W['transcripts'][0]['words']
W=[w for w in W if w.get('type','word')=='word' and not w['text'].strip().startswith('[')]
rd=lambda f:np.frombuffer(subprocess.run(f'ffmpeg -v error -i {f} -ac 1 -ar 48000 -f f32le -',shell=True,capture_output=True).stdout,np.float32)
a=rd(R+'voix.mp3');a2=rd('clean.wav');a2=np.pad(a2,(0,max(0,len(a)-len(a2))))[:len(a)];h=480;pk=np.abs(a).max();e=np.sqrt(np.convolve(a**2,np.ones(h)/h,'same'))[::h];q=e<.012*pk;keep=np.ones(len(a),bool);i=0
while i<len(q):
    if q[i]:
        j=i
        while j<len(q) and q[j]:j+=1
        if (j-i)*.01>GAP:keep[int((i*.01+KEEP)*SR):int((j*.01-KEEP)*SR)]=False
        i=j
    else:i+=1
lead=np.argmax(np.abs(a)>.02*pk);keep[:max(0,lead-1200)]=False
cum=np.cumsum(keep)/SR/TP;f=lambda t:float(cum[min(len(cum)-1,int(t*SR))])
def wr(n,b):
    with wave.open(n,'wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(b,-1,1)*32767).astype(np.int16).tobytes())
k_=a2.copy();ed=np.flatnonzero(np.diff(keep.astype(int)));fd=240
for q_ in ed: k_[max(0,q_-fd):q_+fd]*=np.abs(np.linspace(-1,1,2*fd))[:len(k_[max(0,q_-fd):q_+fd])]
from pedalboard import time_stretch
z_=k_[keep].astype(np.float32);S_=[f(w['start'])*TP for w in W];E_=[f(w['end'])*TP for w in W];cu=[0]+[int((E_[i]+S_[i+1])/2*SR) for i in range(len(W)-1) if S_[i+1]-E_[i]>.16]+[len(z_)];y=np.zeros(int(len(z_)/TP)+SR//10,np.float32)
for p0,p1 in zip(cu,cu[1:]):
    u=np.concatenate([np.zeros(4800,np.float32),z_[p0:p1],np.zeros(9600,np.float32)]);v_=time_stretch(u[None],SR,stretch_factor=TP,high_quality=True,transient_mode='smooth',use_time_domain_smoothing=True)[0][int(4800/TP):];L_=int((p1-p0)/TP);v_=v_[:L_].copy();v_[:96]*=np.linspace(0,1,96);v_[-96:]*=np.linspace(1,0,96);o_=int(p0/TP);y[o_:o_+len(v_)]+=v_
wr('voice.wav',y)
o=[dict(text=w['text'].strip(),start=f(w['start']),end=f(w['end'])) for w in W];json.dump(o,open('words.json','w'));json.dump(o,open('w2.json','w'));print('brut',len(a)/SR,'final',len(rd('voice.wav'))/SR,len(o),o[-1])
