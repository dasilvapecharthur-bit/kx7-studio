# captions (2-5 words, white, thin outline, under the action) + tiny shake on the big hits + encode
import sys,json,math,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H,F=1080,1920,24;WD=json.load(open('words.json'));SHOTS=json.load(open('shots.json')) if 1 else []
ch=[];c=[]
def flush():
    global c
    if c:ch.append((' '.join(x['text'].strip('"') for x in c),c[0]['start'],c[-1]['end']));c=[]
for i,q in enumerate(WD):
    if c and (sum(len(x['text'])+1 for x in c)+len(q['text'])>21 or len(c)>=4 or q['start']-c[-1]['end']>.45):flush()
    c.append(q)
    if q['text'].rstrip('"')[-1] in '.!?,':flush()
flush()
# lonely one-word leftovers join their neighbour
i=1
while i<len(ch):
    a,b=ch[i-1],ch[i]
    if a[0][-1] not in '.!?,' and len(b[0].split())==1 and len(a[0])+len(b[0])<24:ch[i-1]=(a[0]+' '+b[0],a[1],b[2]);ch.pop(i)
    else:i+=1
_c={}
def img(t,sz=80):
    if t in _c:return _c[t]
    f=ImageFont.truetype('cap.ttf',sz);b=f.getbbox(t);p=30;im=Image.new('RGBA',(b[2]-b[0]+2*p,int(sz*1.3)+2*p));x,y=p-b[0],p+sz;sh=Image.new('RGBA',im.size);ImageDraw.Draw(sh).text((x,y+5),t,font=f,fill=(0,0,0,190),anchor='ls',stroke_width=8,stroke_fill=(0,0,0,190));im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(7)));ImageDraw.Draw(im).text((x,y),t,font=f,fill=(255,255,255),anchor='ls',stroke_width=5,stroke_fill=(18,12,26))
    if im.width>960:im=im.resize((960,int(im.height*960/im.width)),Image.LANCZOS)
    a=np.array(im).astype(np.float32);_c[t]=(a[...,:3][...,::-1],a[...,3:]/255);return _c[t]
def frame(i,cap=True):
    t=i/F;b=cv2.imread(f'fr/{i:05d}.jpg');g=cv2.GaussianBlur(b,(0,0),1.1);b=cv2.addWeighted(b,1.25,g,-.25,0)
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
