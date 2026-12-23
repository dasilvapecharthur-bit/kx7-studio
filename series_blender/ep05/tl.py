import json,wave,numpy as np
SR=48000;w=wave.open('voice.wav');x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
W=json.load(open('/home/claude/kx7-studio/relais/town/2026-12-24-father/words.json'))['words']
# (gap added in the silence that contains t, seconds)
G=[(3.8,.05),(5.2,.55),(10.5,.7),(16.9,.9),(19.9,1.9),(21.2,.8),(22.6,1.5),(25.7,.3),(27.5,.8),(29.7,.3),(35.1,1.2),(40.4,1.3),(45.4,.4),(48.6,.9),(50.0,.45),(55.4,1.5),(59.3,.3),(62.1,.9),(63.6,.5),(66.2,.5),(71.0,.85),(72.7,.5),(75.0,2.3),(77.1,1.2),(78.6,.4),(79.6,.7),(84.4,1.3),(85.7,.4),(88.0,.7),(89.3,1.0),(90.8,1.2),(92.6,.8),(94.0,.6),(96.2,.9),(98.4,.4),(101.7,.7),(103.0,.35)]
TAIL=2.6
o=[];p=0;S=[]
for t,g in G:
    i=int(t*SR);o+=[x[p:i],np.zeros(int(g*SR),np.float32)];p=i;S.append((t,g))
o+=[x[p:],np.zeros(int(TAIL*SR),np.float32)];y=np.concatenate(o)
f=lambda t:t+sum(g for a,g in S if a<=t)
for q in W:q['start']=round(f(q['start']),3);q['end']=round(max(q['start']+.08,min(f(q['end']),q['start']+.9)),3)
json.dump(W,open('words.json','w'));w=wave.open('voice_tl.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((y*32767).astype(np.int16).tobytes());w.close()
ph=[];c=[]
for q in W:
    c.append(q)
    if q['text'].rstrip('"')[-1] in '.!?' :ph.append((c[0]['start'],c[-1]['end'],' '.join(z['text'] for z in c)));c=[]
print("total",len(y)/SR)
