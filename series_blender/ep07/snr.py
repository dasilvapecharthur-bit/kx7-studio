import wave,json,numpy as np
from scipy.signal import butter,sosfilt
def rd(f):
    w=wave.open(f);x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768;return x.reshape(-1,w.getnchannels()).mean(1)
s=butter(3,[250,4500],'bp',fs=48000,output='sos');v=sosfilt(s,rd('voice_tl.wav'));a=sosfilt(s,rd('mix.wav'));o=[];p=[]
for q in json.load(open('words.json')):
    p.append(q)
    if q['text'].rstrip('"')[-1] in '.!?':
        i,j=int(p[0]['start']*48000),int(p[-1]['end']*48000);x,y=v[i:j],a[i:j];g=x@y/(x@x);r=y-g*x;o.append((round(float(10*np.log10((g*g*(x@x))/(r@r))),1),round(p[0]['start'],1),' '.join(z['text'] for z in p)));p=[]
import sys
if len(sys.argv)>1:json.dump([(b,min(3.2,max(0,5.2-a))) for a,b,_ in o],open('lift.json','w'))
for x in sorted(o)[:8]:print(x)
if len(sys.argv)>1 and sys.argv[1]=='d':
    import os
    old={k[0]:k[2] for k in json.load(open('duck.json'))} if os.path.exists('duck.json') else {}
    W=json.load(open('words.json'));ends={};p=[]
    for q in W:
        p.append(q)
        if q['text'].rstrip('"')[-1] in '.!?':ends[round(p[0]['start'],1)]=(p[0]['start'],p[-1]['end']);p=[]
    json.dump([(b,ends[b][1],round(min(16,max(0,5.6-a)+old.get(b,0)),1)) for a,b,_ in o],open('duck.json','w'))
