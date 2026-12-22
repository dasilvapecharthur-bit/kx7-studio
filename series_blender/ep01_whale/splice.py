import numpy as np, subprocess, json, wave
SR=48000; TP=1.1; GAP=.34; KEEP=.15; AT=49.16; D=6.0; ST=49.33
rd=lambda f:np.frombuffer(subprocess.run(f'ffmpeg -v error -i {f} -ac 1 -ar 48000 -f f32le -',shell=True,capture_output=True).stdout,np.float32)
def wr(f,b):
    with wave.open(f,'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(b,-1,1)*32767).astype(np.int16).tobytes())
a=rd('extra_raw.mp3'); hop=480; e=np.sqrt(np.convolve(a**2,np.ones(hop)/hop,'same'))[::hop]; q=e<.01; keep=np.ones(len(a),bool); i=0
while i<len(q):
    if q[i]:
        j=i
        while j<len(q) and q[j]: j+=1
        if (j-i)*.01>GAP: keep[int((i*.01+KEEP)*SR):int((j*.01-KEEP)*SR)]=False
        i=j
    else: i+=1
lead=np.argmax(np.abs(a)>.01); keep[:max(0,lead-1440)]=False; cum=np.cumsum(keep)/SR; wr('ex_t.wav',a[keep]); subprocess.run(f'ffmpeg -v error -y -i ex_t.wav -af atempo={TP} ex.wav',shell=True,check=True); x=rd('ex.wav')
W=[("I",.08,.24),("waved",.32,.56),("back!",.64,1.24),("I",1.44,1.52),("even",1.64,1.76),("tried",1.84,2),("to",2.08,2.16),("jump",2.24,2.4),("to",2.48,2.56),("her",2.64,2.72),("town.",2.96,3.48),("But",3.96,4),("my",4.12,4.24),("rope...",4.32,4.96),("was",5.04,5.28),("too",5.4,5.52),("short.",5.6,6.16)]
f=lambda t:float(cum[min(len(cum)-1,int(t*SR))])/TP+ST
new=[dict(text=w,type='word',start=f(s),end=f(z)) for w,s,z in W]
v=rd('../whale_v1bak/voice.wav').copy(); k=int(AT*SR); mid=np.zeros(int(D*SR),np.float32); g=np.sqrt(np.mean(v[int(46.8*SR):k][np.abs(v[int(46.8*SR):k])>.02]**2))/np.sqrt(np.mean(x[np.abs(x)>.02]**2)); o=int((ST-AT)*SR); n=min(len(x),len(mid)-o); mid[o:o+n]=x[:n]*g; print('len',len(x)/SR,'gain',g,'end',ST+len(x)/SR)
wr('voice.wav',np.concatenate([v[:k],mid,v[k:]]))
ws=json.load(open('../whale_v1bak/words_t.json')); A=[w for w in ws if w['start']<AT]; Z=[dict(w,start=w['start']+D,end=w['end']+D) for w in ws if w['start']>=AT]; json.dump(A+new+Z,open('words_t.json','w')); [print(w['text'],round(w['start'],2),round(w['end'],2)) for w in new]
