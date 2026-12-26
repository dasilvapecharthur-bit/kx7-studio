# captions (2-5 words, white, thin outline, under the action) + tiny shake on the big hits + encode
import sys,json,math,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H,F=1080,1920,30;WD=json.load(open('words.json'));SHOTS=json.load(open('cues.json'))['s']
ch=[];ph=[];cur=[]
for i,q in enumerate(WD):
    if cur and q['start']-cur[-1]['end']>.45:ph.append(cur);cur=[]
    cur.append(q)
    if q['text'].rstrip('"')[-1] in '.!?,' and q['text'] not in('No,','no,'):ph.append(cur);cur=[]
WEAK={'little','fake','whole','the','a','my','one','to','of','his','he','and','who','I','had','not','were','was'}
MAN={'We thought we were guarding a monster.':[2,3,2],'from the far side of the sky,':[4,3],'No, no, little one.':[4]}
# hand-made line breaks (word by word, longest first)
SPL=[['In my town'],['three knocks'],['it\'s a neighbor.'],['If you hear four.'],['on its long, long legs.'],['Four... means run.'],['when you\'re about to taste','something delicious.'],['something with','very long arms'],['Is your floor warm?']]
def norm(s):return ''.join(c for c in s.lower() if c.isalnum() or c==' ')
_all=[q for p in ph for q in p]
done=set()
for sp in SPL:
    ws=norm(' '.join(sp)).split()
    for k in range(len(_all)-len(ws)+1):
        if [norm(q['text']) for q in _all[k:k+len(ws)]]==ws:
            o=k
            for part in sp:
                n=len(part.split());x=_all[o:o+n];ch.append((part,x[0]['start'],x[-1]['end']));done|={id(q) for q in x};o+=n
ph=[[q for q in p if id(q) not in done] for p in ph];ph=[p for p in ph if p]
for p in ph:
    m=MAN.get(' '.join(q['text'] for q in p))
    if m:
        i=0
        for k in m:x=p[i:i+k];i+=k;ch.append((' '.join(q['text'] for q in x).rstrip(','),x[0]['start'],x[-1]['end']))
        continue
    L=lambda x:sum(len(q['text'])+1 for q in x)-1;n=len(p);best=[(0,[])]+[None]*n
    for e in range(1,n+1):
        for st in range(e):
            x=p[st:e];l=L(x)
            if l>27 and e-st>1:continue
            k=best[st][0]+1+((24-l)/24)**2*.9+(.6 if e<n and x[-1]['text'] in WEAK else 0)+(.7 if e-st==1 and n>1 else 0)
            if best[e] is None or k<best[e][0]:best[e]=(k,best[st][1]+[x])
    for x in best[n][1]:ch.append((' '.join(q['text'].strip('"').rstrip(',') for q in x),x[0]['start'],x[-1]['end']))
ch.sort(key=lambda c:c[1])
_c={}
def img(t,sz=66):
    if t in _c:return _c[t]
    f=ImageFont.truetype('cap.ttf',sz);b=f.getbbox(t);p=30;im=Image.new('RGBA',(b[2]-b[0]+2*p,int(sz*1.3)+2*p));x,y=p-b[0],p+sz;sh=Image.new('RGBA',im.size);ImageDraw.Draw(sh).text((x,y+5),t,font=f,fill=(0,0,0,190),anchor='ls',stroke_width=6,stroke_fill=(0,0,0,170));im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(7)));ImageDraw.Draw(im).text((x,y),t,font=f,fill=(255,255,255),anchor='ls',stroke_width=3,stroke_fill=(18,14,30))
    if im.width>960:im=im.resize((960,int(im.height*960/im.width)),Image.LANCZOS)
    a=np.array(im).astype(np.float32);_c[t]=(a[...,:3][...,::-1],a[...,3:]/255);return _c[t]
_x=np.arange(256)/255.;_l=np.clip(_x**.86*1.02+.03*np.sin(np.pi*_x)*0,0,1);LUT=(np.minimum(_l,.97+.0*_l+.03*(_l>.97)*0+0.03*_l)*255).round().clip(0,255).astype(np.uint8)
def pop(b):
    b=cv2.LUT(b,LUT);g=cv2.cvtColor(cv2.cvtColor(b,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR);return cv2.addWeighted(b,1.07,g,-.07,0)
def frame(i,cap=True):
    t=i/F;b=cv2.imread(f'fr/{i:05d}.jpg');g=cv2.GaussianBlur(b,(0,0),1.0);q=cv2.resize(cv2.GaussianBlur(cv2.resize(b,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),9),(W,H),interpolation=cv2.INTER_LINEAR);b=cv2.addWeighted(cv2.addWeighted(b,1.42,g,-.42,0),1.14,q,-.14,0)
    b=pop(b)
    if cap:
        for j,(tx,s,e) in enumerate(ch):
            nx=ch[j+1][1] if j+1<len(ch) else 999
            if s-.04<=t<min(nx-.04,e+.40):
                c,a=img(tx);k=min(1,(t-s+.04)/.10);z=.90+.10*(1-(1-k)**2)
                if z<.999:c=cv2.resize(c,None,fx=z,fy=z);a=cv2.resize(a,None,fx=z,fy=z)[...,None]
                y0=int(H*.765-c.shape[0]/2);x0=int(W/2-c.shape[1]/2);r=b[y0:y0+c.shape[0],x0:x0+c.shape[1]];r[:]=np.clip(r*(1-a)+c*a,0,255).astype(np.uint8);break
    return b
if __name__=='__main__':
    if sys.argv[1]=='list':print(len(ch));print(' | '.join(x[0] for x in ch))
    elif sys.argv[1]=='sheet':
        L=[int(x) for x in sys.argv[3:]];n=8;R=[]
        for q in range(0,len(L),n):r=[cv2.resize(frame(i),(270,480),interpolation=cv2.INTER_AREA) for i in L[q:q+n]];r+=[r[0]*0]*(n-len(r));R.append(np.hstack(r))
        cv2.imwrite(sys.argv[2],np.vstack(R),[1,88])
    else:
        a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {F} -i - -c:v libx264 -preset fast -crf 18 -maxrate 11500k -bufsize 23M -profile:v high -g 60 -pix_fmt yuv420p -vf scale=out_color_matrix=bt709 -colorspace bt709 -color_primaries bt709 -color_trc bt709 {o}',shell=True,stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(frame(i).tobytes())
        p.stdin.close();sys.exit(p.wait())
