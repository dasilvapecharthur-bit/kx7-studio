import json,sys,subprocess,numpy as np,wave
SR=48000;TP=1.05;GAP=.36;KEEP=.16
J=json.load(open(sys.argv[1])); T=J['transcripts'][0]; W=[w for w in T['words'] if w.get('type','word')=='word']
rd=lambda f:np.frombuffer(subprocess.run(f'ffmpeg -v error -i {f} -ac 1 -ar 48000 -f f32le -',shell=True,capture_output=True).stdout,np.float32)
def wr(f,b):
    with wave.open(f,'wb') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(b,-1,1)*32767).astype(np.int16).tobytes())
def tight(f):
    a=rd(f);h=480;e=np.sqrt(np.convolve(a**2,np.ones(h)/h,'same'))[::h];q=e<.01;keep=np.ones(len(a),bool);i=0
    while i<len(q):
        if q[i]:
            j=i
            while j<len(q) and q[j]:j+=1
            if (j-i)*.01>GAP: keep[int((i*.01+KEEP)*SR):int((j*.01-KEEP)*SR)]=False
            i=j
        else:i+=1
    lead=np.argmax(np.abs(a)>.01);keep[:max(0,lead-1440)]=False;cum=np.cumsum(keep)/SR/TP;wr('t.wav',a[keep]);subprocess.run(f'ffmpeg -v error -y -i t.wav -af atempo={TP} t2.wav',shell=True,check=True);return rd('t2.wav'),lambda t:float(cum[min(len(cum)-1,int(t*SR))])
v,f=tight('v.mp3');x,g=tight('w.mp3')
ws=[dict(text=w['text'],start=f(w['start']),end=f(w['end'])) for w in W if not w['text'].startswith('[')]
k=[i for i,w in enumerate(ws) if w['text'].lower().startswith('and') and i>5 and ws[i+1]['text'].lower().startswith("that")][0]; at=ws[k]['start']-.06; pre=.55; ins=len(x)/SR+pre+.7
x=x*(np.sqrt(np.mean(v[np.abs(v)>.02]**2))/np.sqrt(np.mean(x[np.abs(x)>.02]**2)))
i=int(at*SR); out=np.concatenate([v[:i],np.zeros(int(pre*SR)),x,np.zeros(int(.7*SR)),v[i:]])
nw=[dict(text=w['text'],start=g(w['start'])+at+pre,end=g(w['end'])+at+pre) for w in json.load(open('w.json')) if not w['text'].startswith('[')]
ws=ws[:k]+nw+[dict(w,start=w['start']+ins,end=w['end']+ins) for w in ws[k:]]
wr('voice.wav',out);json.dump(ws,open('words.json','w'));print('dur',len(out)/SR,len(ws));print(' '.join(f"{w['text']}|{w['start']:.2f}" for w in ws),ws[-1]['end'])
