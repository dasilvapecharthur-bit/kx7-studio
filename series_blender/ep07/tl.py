import json,wave,numpy as np
SR=48000;w=wave.open('voice.wav');x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
W=json.load(open('/home/claude/kx7-studio/relais/town/2026-12-25-animals/words.json'))['words'];S=[];c=[]
for i,q in enumerate(W):
    c.append(i)
    if q['text'][-1] in '.!?':S.append(c);c=[]
e=np.sqrt(np.convolve(x*x,np.ones(480)/480,'same'));th=.012
# gap after each sentence
GAP=[0.24, 0.12, 0.35, 0.4, 0.55, 0.2, 0.2, 0.4, 0.32, 0.2, 0.55, 0.4, 0.65, 0.6, 0.55, 0.22, 0.7, 0.3, 0.08, 0.08, 0.4, 0.24, 0.7, 0.35, 0.95, 0.55, 0.7, 0.28, 0.5, 0.5, 0.35, 0.95, 0.5, 0.25, 0.7, 0.45, 0.15, 0.1, 0.1, 0.42, 0.6, 0.28, 0.3, 0.6, 0.55, 1.5, 0.35, 0.6, 0.28, 0.55, 0.6, 1.1, 0.5, 1.1, 0.9, 0.3, 0.8, 0.8, 0.3, 0.25, 0.7, 0.45, 0.4, 0.75, 0.7, 0.7]
print(len(S),len(GAP));o=[];M=[];n=0;p=0
for k,s in enumerate(S[:-1]):
    a=int(W[s[-1]]['start']*SR);b=int(W[S[k+1][0]]['start']*SR);j0=min(len(x)-1,b+int(.06*SR));act=np.where(e[a:j0]>th)[0]
    # last silent stretch before the next word
    seg=e[a:b+int(.05*SR)]<th;best=(0,b-a,b-a);i=0
    while i<len(seg):
        if seg[i]:
            j=i
            while j<len(seg) and seg[j]:j+=1
            if j-i>best[0]:best=(j-i,i,j)
            i=j
        i+=1
    A=a+best[1];B=a+best[2];q=int(.05*SR);A2=min(A+q,(A+B)//2);B2=max(B-q,(A+B)//2);o.append(x[p:A2]);n+=A2-p;t0=n;z=max(0,int((GAP[k]-.1)*SR));o.append(np.zeros(z,np.float32));n+=z;M.append((A2/SR,B2/SR,t0/SR,n/SR));p=B2
o+=[x[p:],np.zeros(int(4.2*SR),np.float32)];y=np.concatenate(o)
for i in range(1): pass
def f(t):
    s=0.;t0=0.
    for a,b,na,nb in M:
        if t<a:break
        if t<b:return na if t<(a+b)/2 else nb
        s=nb;t0=b
    return s+t-t0
R=[];last={s[-1] for s in S}
for i,q in enumerate(W):
    s=f(q['start']+.0);
    if i-1 in last:s=max(s,[m[3] for m in M if m[1]<=q['start']+.2][-1])
    e_=f(min(q['end'],q['start']+.75));R.append(dict(text=q['text'],start=round(s,3),end=round(max(s+.1,min(e_,s+.8)),3)))
for a,b in zip(R,R[1:]):a['end']=min(a['end'],b['start'])
json.dump(R,open('words.json','w'));w=wave.open('voice_tl.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(y,-.99,.99)*32767).astype(np.int16).tobytes());w.close();print('total',round(len(y)/SR,2))
for s in S:print(f"{R[s[0]]['start']:.2f} {R[s[-1]]['end']:.2f} "+' '.join(R[i]['text']+('@%.1f'%R[i]['start'] if 0<j else '') for j,i in enumerate(s)))
