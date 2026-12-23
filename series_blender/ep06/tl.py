import json,wave,numpy as np
SR=48000;P='/home/claude/kx7-studio/relais/town/2026-12-24-hole/'
def rd(f):w=wave.open(f);return np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
x=rd('voice.wav');mia=rd('mia_c.wav');ma=rd('maire_c.wav');W=[q for q in json.load(open(P+'words.json'))['words'] if q['type']=='word']
rms=lambda v:np.sqrt(np.mean(v[np.abs(v)>.02]**2))
mia=mia*rms(x)/rms(mia)*.85;ma=ma*rms(x)/rms(ma)*1.05
S1=mia[int(.28*SR):int(3.30*SR)];S1=np.concatenate([S1[:int(.62*SR)],S1[int(.98*SR):]]);S2=mia[int(4.05*SR):int(6.68*SR)];S2=np.concatenate([S2[:int(.62*SR)],S2[int(.95*SR):]])
MW1=[('Leo?',0,.5),("It's",.70,.85),('so',.85,1.0),('full',1.0,1.4),('down',1.75,2.0),('here.',2.0,2.6)];MW2=[('Leo...',0,.6),('who',.80,1.0),('fixed',1.0,1.3),('your',1.3,1.45),('glasses?',1.45,2.2)]
SM=ma[:int(1.86*SR)];MW3=[('Your',0,.4),('turn...',.4,.86),('Leo.',1.29,1.82)]
# silence limits, new length, line inserted
G=[(1.81,2.42,.32),(3.63,4.01,.24),(4.95,5.49,.32),(6.3,6.7,.12),(8.07,8.48,.18),(9.29,9.68,.12),(11.01,11.44,.18),(12.3,12.75,.14),(13.96,14.46,.42),(16.04,16.41,.16),(17.64,17.87,.08),(18.6,18.85,.08),(19.75,20.18,.50),(21.48,21.92,.18),(22.54,23.09,.20),(23.73,24.25,.80),(24.84,25.24,.16),(26.9,27.19,.20),(29.67,30.11,.34),(31.0,31.52,1.0),(31.99,32.51,.34),(33.0,33.46,.34),(34.02,34.52,.95),(35.45,35.83,.16),(36.72,36.96,.12),(37.84,38.32,.20),(39.47,39.91,.60),(41.92,42.41,.30),(43.66,44.33,.95),(45.18,45.76,.28),(47.1,47.49,.50),(48.3,48.76,.90),(50.44,50.87,.45),(52.02,52.27,.24),(53.5,53.94,.30),(56.18,56.64,.45),(57.37,57.64,.2),(58.9,59.37,.40),(60.6,61.12,.28),(61.82,62.48,.42,'S1',.75),(64.32,64.87,.32),(66.21,66.57,.20),(67.94,68.42,.75),(69.25,69.68,.50),(71.45,71.8,.35),(72.55,73.02,.55,'SM',.55),(73.76,74.08,.20),(76.27,76.62,.40),(77.29,77.56,.18),(78.1,78.31,.16),(79.05,79.43,.30),(80.65,81.03,.60),(82.43,82.85,.35),(85.23,85.78,.30),(87.02,87.24,.2),(88.48,89.05,.80),(90.82,91.08,.35),(91.86,92.24,1.55),(93.34,93.62,.85),(95.55,95.91,1.5),(96.52,96.76,.08),(97.33,97.52,.08),(98.12,98.38,.08),(98.93,99.24,.28),(100.24,100.62,.60),(101.28,101.64,.35),(102.76,103.2,.80),(104.27,104.77,.35),(105.77,106.15,.35),(106.82,107.36,.80),(108.12,108.47,.2),(110.53,111.12,.45,'S2',.95),(111.9,112.43,.35)]
o=[];p=0;M=[];ins=[];n=0
for g in G:
    a,b,d=g[:3];i,j=int((a+.05)*SR),int((b-.05)*SR);o.append(x[p:i]);n+=i-p;M.append((a+.05,b-.05,n/SR));o.append(np.zeros(int(max(0,d-.10)*SR),np.float32));n+=len(o[-1])
    if len(g)>3:
        L,mw,who={'S1':(S1,MW1,'mia'),'S2':(S2,MW2,'mia'),'SM':(SM,MW3,'maire')}[g[3]];t0=n/SR;ins+=[dict(text=w,start=round(t0+u,3),end=round(t0+v,3),who=who) for w,u,v in mw];o.append(L);n+=len(L);o.append(np.zeros(int(g[4]*SR),np.float32));n+=len(o[-1])
    M[-1]+=(n/SR,);p=j
o+=[x[p:],np.zeros(int(3.0*SR),np.float32)];y=np.concatenate(o)
def f(t):
    s=0.;t0=0.
    for a,b,na,nb in M:
        if t<a:break
        if t<b:return na
        s=nb;t0=b
    return s+t-t0
R=[]
for q in W:
    s=round(f(q['start']),3);e=round(max(s+.08,min(f(q['end']),s+.9)),3);R.append(dict(text=q['text'],start=s,end=e))
R=sorted(R+ins,key=lambda q:q['start']);json.dump(R,open('words.json','w'));w=wave.open('voice_tl.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(y,-.99,.99)*32767).astype(np.int16).tobytes());w.close();print('total',round(len(y)/SR,2));c=[]
for q in R:
    c.append(q)
    if q['text'].rstrip('"')[-1] in '.!?':print(f"{c[0]['start']:7.2f} {c[-1]['end']:7.2f}  {' '.join(z['text'] for z in c)}");c=[]
