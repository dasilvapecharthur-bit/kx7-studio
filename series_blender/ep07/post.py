# captions (2-5 words, white, thin outline, under the action) + tiny shake on the big hits + encode
import sys,json,math,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H,F=1080,1920,24;WD=json.load(open('words.json'));SHOTS=json.load(open('shots.json')) if 1 else []
ch=[];ph=[];cur=[]
for i,q in enumerate(WD):
    if cur and q['start']-cur[-1]['end']>.45:ph.append(cur);cur=[]
    cur.append(q)
    if q['text'].rstrip('"')[-1] in '.!?,':ph.append(cur);cur=[]
WEAK={'little','fake','whole','the','a','my','one','to','of','his','he','and','who','I','had','not','were','was'}
for p in ph:
    L=lambda x:sum(len(q['text'])+1 for q in x)-1;n=len(p);best=[(0,[])]+[None]*n
    for e in range(1,n+1):
        for st in range(e):
            x=p[st:e];l=L(x)
            if l>25 and e-st>1:continue
            k=best[st][0]+1+((22-l)/22)**2*.9+(.6 if e<n and x[-1]['text'] in WEAK else 0)+(.7 if e-st==1 and n>1 else 0)
            if best[e] is None or k<best[e][0]:best[e]=(k,best[st][1]+[x])
    for x in best[n][1]:ch.append((' '.join(q['text'].strip('"') for q in x),x[0]['start'],x[-1]['end']))
_c={}
def img(t,sz=80):
    if t in _c:return _c[t]
    f=ImageFont.truetype('cap.ttf',sz);b=f.getbbox(t);p=30;im=Image.new('RGBA',(b[2]-b[0]+2*p,int(sz*1.3)+2*p));x,y=p-b[0],p+sz;sh=Image.new('RGBA',im.size);ImageDraw.Draw(sh).text((x,y+5),t,font=f,fill=(0,0,0,190),anchor='ls',stroke_width=8,stroke_fill=(0,0,0,190));im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(7)));ImageDraw.Draw(im).text((x,y),t,font=f,fill=(255,255,255),anchor='ls',stroke_width=5,stroke_fill=(18,12,26))
    if im.width>960:im=im.resize((960,int(im.height*960/im.width)),Image.LANCZOS)
    a=np.array(im).astype(np.float32);_c[t]=(a[...,:3][...,::-1],a[...,3:]/255);return _c[t]
def frame(i,cap=True):
    t=i/F;b=cv2.imread(f'fr/{i:05d}.jpg');g=cv2.GaussianBlur(b,(0,0),1.0);q=cv2.resize(cv2.GaussianBlur(cv2.resize(b,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),9),(W,H),interpolation=cv2.INTER_LINEAR);b=cv2.addWeighted(cv2.addWeighted(b,1.55,g,-.55,0),1.14,q,-.14,0)
    v=0
    for a_,b_,k_ in((.98,1.86,.22),(18.68,19.74,.2),(48.62,49.68,.25),(94.14,96.94,.2)):
        if a_<=t<b_:v=k_
    if v>0:
        x=b.astype(np.float32);m=x.mean(2,keepdims=True);x=m+(x-m)*(1+.55*v);x=(x-108)*(1+.28*v)+112;b=np.clip(x,0,255).astype(np.uint8)
    if cap:
        for j,(tx,s,e) in enumerate(ch):
            nx=ch[j+1][1] if j+1<len(ch) else 999
            if s-.04<=t<min(nx-.04,e+.40):
                c,a=img(tx);k=min(1,(t-s+.04)/.10);z=.90+.10*(1-(1-k)**2)
                if z<.999:c=cv2.resize(c,None,fx=z,fy=z);a=cv2.resize(a,None,fx=z,fy=z)[...,None]
                y0=int(H*.775-c.shape[0]/2);x0=int(W/2-c.shape[1]/2);r=b[y0:y0+c.shape[0],x0:x0+c.shape[1]];r[:]=np.clip(r*(1-a)+c*a,0,255).astype(np.uint8);break
    return b
if __name__=='__main__':
    if sys.argv[1]=='list':print(len(ch));print(' | '.join(x[0] for x in ch))
    elif sys.argv[1]=='sheet':
        L=[int(x) for x in sys.argv[3:]];n=8;R=[]
        for q in range(0,len(L),n):r=[cv2.resize(frame(i),(270,480),interpolation=cv2.INTER_AREA) for i in L[q:q+n]];r+=[r[0]*0]*(n-len(r));R.append(np.hstack(r))
        cv2.imwrite(sys.argv[2],np.vstack(R),[1,88])
    else:
        a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {F} -i - -c:v libx264 -preset medium -crf 17 -maxrate 20M -bufsize 40M -g 48 -pix_fmt yuv420p -vf scale=out_color_matrix=bt709 -colorspace bt709 -color_primaries bt709 -color_trc bt709 {o}',shell=True,stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(frame(i).tobytes())
        p.stdin.close();sys.exit(p.wait())
