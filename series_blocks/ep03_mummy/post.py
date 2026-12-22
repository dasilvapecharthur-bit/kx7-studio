import sys,json,math,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H,F,N=1080,1920,24,1800;FT='cap.ttf'
WD=json.load(open('words.json'));cl=lambda s:s.strip('.,!?":').replace('...','')
HOT={'forbidden','lamps','candles','phones','light','old','hill','wakes','mummy','ten','houses','face','eye','burning','everything','shines','match','gone','bandages','presents','me','dark','hand','asleep','first','shook','roof','giant','brother','power','all','every','hey','here','straight','jumped','arms','moon','big','bright','blinked','baby','no','one'}
RED={'forbidden','mummy','eye','burning','gone','giant','blinked','baby','wakes','shook'}
ch=[];i=0
while i<len(WD):
    c=[WD[i]];w=cl(WD[i]['text'])
    if i+1<len(WD):
        n=cl(WD[i+1]['text'])
        if WD[i]['text'][-1] not in '.,!?' and len(w)+len(n)<=8 and WD[i+1]['end']-WD[i]['start']<.55 and not({w.lower(),n.lower()}&HOT): c.append(WD[i+1])
    ch.append((' '.join(cl(x['text']) for x in c),c[0]['start'],c[-1]['end'],c));i+=len(c)
_c={}
def img(t,sz,col):
    k=(t,sz,col)
    if k in _c:return _c[k]
    f=ImageFont.truetype(FT,sz);b=f.getbbox(t);p=int(sz*.4);im=Image.new('RGBA',(b[2]-b[0]+2*p,int(sz*1.3)+2*p));x,y=p-b[0],p+sz;st=int(sz*.135);sh=Image.new('RGBA',im.size);ImageDraw.Draw(sh).text((x,y+sz*.07),t,font=f,fill=(0,0,0,150),anchor='ls',stroke_width=st,stroke_fill=(0,0,0,150));im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(sz*.07)));d=ImageDraw.Draw(im);d.text((x,y),t,font=f,fill=(12,14,10),anchor='ls',stroke_width=st,stroke_fill=(12,14,10));g=Image.new('L',im.size);ImageDraw.Draw(g).text((x,y),t,font=f,fill=255,anchor='ls');a=np.array(col,float);kx=np.clip((np.arange(im.size[1])-(y-sz*.72))/(sz*.72),0,1)[:,None,None];gr=(a+(255-a)*.45)*(1-kx)+a*.95*kx;im.paste(Image.fromarray((gr*np.ones((1,im.size[0],1))).astype(np.uint8)),(0,0),g);_c[k]=im;return im
def bk(x,s=2.4):x=max(0,min(1,x))-1;return 1+(s+1)*x**3+s*x*x
HIT={2.62:.7,6.1:.9,10.62:.6,12.35:.6,17.52:.7,22.95:.5,40.77:1.6,41.75:.9,43.4:1.1,48.42:1.0,53.95:.6,65.96:1.3,66.5:1.0,71.0:1.0}
FL={6.1:(200,235,255,.4),17.52:(255,150,40,.3),48.42:(200,235,255,.6),66.5:(255,150,40,.4)}
def frame(i):
    t=i/F;a=cv2.imread(f'fr2/{i:05d}.jpg');a=cv2.imread(f'fr/{i:05d}.jpg') if a is None else a;dx=dy=0;z=1.
    for h,q in HIT.items():
        if 0<=t-h<.6:e=math.exp(-(t-h)*8)*q;dx+=16*e*math.sin(t*97);dy+=20*e*math.cos(t*81);z+=.045*e
    if z>1.0005:M=np.float32([[z,0,W/2*(1-z)+dx],[0,z,H/2*(1-z)+dy]]);a=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    b=a.astype(np.float32);b=np.clip(b+.28*(b-cv2.GaussianBlur(b,(0,0),1.1)),0,255)
    for h,(r,g,bl,q) in FL.items():
        if 0<=t-h<.28:k=q*(1-(t-h)/.28)**2;b=b*(1-k)+np.array([bl,g,r],np.float32)*k
    pil=Image.fromarray(b.astype(np.uint8)[...,::-1])
    for j,(tx,s,e,c) in enumerate(ch):
        nx=ch[j+1][1] if j+1<len(ch) else 99
        if s-.03<=t<min(nx-.03,e+.38):
            w=tx.lower();col=(255,58,48) if w in RED else (240,255,56);sz=146 if w in HOT else 118
            if w=='missing':sz=190
            im=img(tx.upper() if w in('missing','absent') else tx,sz,col);k=.62+.38*bk((t-s+.03)/.13);rot=(1-min(1,(t-s+.03)/.14))*(5 if j%2 else -5)
            if im.width*k>1010:k=1010/im.width
            q=im.resize((int(im.width*k),int(im.height*k)),Image.BICUBIC)
            if abs(rot)>.2:q=q.rotate(rot,Image.BICUBIC,expand=True)
            pil.paste(q,(int(W/2-q.width/2),int(H*.735-q.height/2)),q);break
    return pil
if __name__=='__main__':
    if sys.argv[1]=='peek':
        L=[int(float(x)*F) for x in sys.argv[2].split(',')];o=Image.new('RGB',(330*len(L),587));[o.paste(frame(i).resize((330,587)),(330*k,0)) for k,i in enumerate(L)];o.save('m.jpg')
    else:
        a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {F} -i - -c:v libx264 -preset slow -crf 15 -maxrate 24M -bufsize 48M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 {o}',shell=True,stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(frame(i).tobytes())
        p.stdin.close();sys.exit(p.wait())
