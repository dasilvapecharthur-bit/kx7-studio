import re, json, subprocess, numpy as np, math
import sys; sys.path.insert(0,'/home/claude/ep11'); from script import TXT
# tokens
toks=[]  # (word, shot or None, punct_after)
cur=None
for m in re.finditer(r"\[(s\d+)\]|([A-Za-z0-9'\-]+)([,.:?!\"]*)|(\"+)", TXT):
    if m.group(1): cur=m.group(1); continue
    if m.group(2):
        toks.append({'w':m.group(2),'shot':cur,'p':m.group(3).replace('"','')}); cur=None
words=toks
def wt(w):
    return max(len(re.sub(r"[^a-z]","",w.lower())),2)+1
# phrases: runs of words ending at punctuation
phr=[];s=0
for i,t in enumerate(words):
    if t['p'] or i==len(words)-1:
        phr.append((s,i+1)); s=i+1
pw=[sum(wt(words[j]['w']) for j in range(a,b)) for a,b in phr]
# speech intervals
out=subprocess.run("ffmpeg -i voice.wav -af silencedetect=noise=-33dB:d=0.09 -f null - 2>&1 | grep -E 'silence_(start|end)'",shell=True,capture_output=True,text=True).stdout
st=[float(x) for x in re.findall(r"silence_start: ([\d.]+)",out)]
en=[float(x) for x in re.findall(r"silence_end: ([\d.]+)",out)]
dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','voice.wav'],capture_output=True,text=True).stdout)
iv=[];t0=0.0
# first speech start
for a,b in zip(st,en):
    if a>t0+0.05: iv.append((t0,a))
    t0=b
if dur>t0+0.05: iv.append((t0,dur))
# trim leading silence if audio begins silent
print(len(iv),'intervals',len(phr),'phrases')
tot=sum(pw); sp=sum(b-a for a,b in iv)
rate=sp/tot # sec per weight
K=len(iv);P=len(phr)
INF=1e18
dp=np.full((K+1,P+1),INF);bk={}
dp[0][0]=0
for k in range(1,K+1):
    for p in range(1,P+1):
        for A in range(1,4):
            if k-A<0: break
            d=sum(iv[j][1]-iv[j][0] for j in range(k-A,k))
            w=0
            for q in range(p-1,max(p-6,-1),-1):
                w+=pw[q]
                if dp[k-A][q]<INF:
                    c=dp[k-A][q]+(math.log((d+.1)/(w*rate+.1)))**2+.15*(A-1)
                    if c<dp[k][p]: dp[k][p]=c;bk[(k,p)]=(k-A,q)
print('cost',dp[K][P])
k=K;p=P;asg=[]
while k>0:
    k0,q=bk[(k,p)];asg.append((k0,k,q,p));k,p=k0,q
asg.reverse()
tim=[None]*len(words)
for k0,k1,q,p in asg:
    segs=iv[k0:k1]; L=sum(b-a for a,b in segs)
    def mp(x):
        for a,b in segs:
            if x<=b-a+1e-9: return a+x
            x-=b-a
        return segs[-1][1]
    ws=[j for r in range(q,p) for j in range(phr[r][0],phr[r][1])]
    ww=[wt(words[j]['w']) for j in ws]; acc=0;T=sum(ww)
    for j,w in zip(ws,ww):
        tim[j]=(mp(L*acc/T),mp(L*(acc+w)/T));acc+=w
shots={}
for j,t in enumerate(words):
    if t['shot'] and tim[j]: shots[t['shot']]=tim[j][0]
json.dump({'words':[{'w':w['w'],'t0':tim[i][0] if tim[i] else None,'t1':tim[i][1] if tim[i] else None,'shot':w['shot']} for i,w in enumerate(words)],'shots':shots,'dur':dur},open('/home/claude/ep11/timing.json','w'))
prev=0
for s,t in sorted(shots.items(),key=lambda x:x[1]):
    pass
print({k:round(v,2) for k,v in shots.items()})
