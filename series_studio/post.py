# frames -> film : 720x1280 render, upscaled to 1080x1920, glow, grade, captions
import sys,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H,F=1080,1920,30;D='/home/claude/lab/fin'
CH=[('It took me',.35,.73),('four days',.73,1.43),('to get home.',1.43,2.12),('The whole town',2.35,3.12),('was waiting.',3.12,3.76),('They asked me',3.95,4.45),('what was up there.',4.45,5.28),('They asked me',5.45,5.93),('if we were finished.',5.93,6.64),('Almost.',8.15,8.81),("We're almost",9.13,9.80),('there.',9.80,10.16)]
_c={}
def img(t,sz=92):
    if t not in _c:
        f=ImageFont.truetype('cap.ttf',sz);b=f.getbbox(t);p=34;im=Image.new('RGBA',(b[2]-b[0]+2*p,int(sz*1.3)+2*p));x,y=p-b[0],p+sz;s=Image.new('RGBA',im.size);ImageDraw.Draw(s).text((x,y+6),t,font=f,fill=(0,0,0,200),anchor='ls',stroke_width=9,stroke_fill=(0,0,0,190));im=Image.alpha_composite(im,s.filter(ImageFilter.GaussianBlur(9)));ImageDraw.Draw(im).text((x,y),t,font=f,fill=(255,255,255),anchor='ls',stroke_width=6,stroke_fill=(18,14,30))
        if im.width>980:im=im.resize((980,int(im.height*980/im.width)),Image.LANCZOS)
        a=np.array(im).astype(np.float32);_c[t]=(a[...,:3][...,::-1],a[...,3:]/255)
    return _c[t]
yy,xx=np.mgrid[0:H//8,0:W//8];vg=cv2.resize((1-.17*np.clip(((xx/(W/8)-.5)**2*1.5+(yy/(H/8)-.47)**2*1.7)*2.1,0,1)).astype(np.float32),(W,H))[...,None];VG=(vg*255).astype(np.uint8).repeat(3,2)
u=np.arange(256)/255.;L=np.zeros((1,256,3),np.uint8);cv=lambda g,l,h:np.clip((u**g)*(h-l)+l,0,1)
for i,(g,l,h) in enumerate(((.95,.012,1.03),(.955,.004,1.03),(.965,.002,1.025))):L[0,:,i]=(cv(g,l,h)*255+.5).astype(np.uint8)
def frame(i,cap=True,d=D):
    b=cv2.imread(f'{d}/{i:04d}.png');b=cv2.resize(b,(W,H),interpolation=cv2.INTER_LANCZOS4);g=cv2.GaussianBlur(b,(0,0),1.5);b=cv2.addWeighted(b,1.55,g,-.55,0)
    s=cv2.resize(b,(W//4,H//4),interpolation=cv2.INTER_AREA);h=cv2.subtract(s,(214,214,214,0));gl=cv2.addWeighted(cv2.GaussianBlur(h,(0,0),6),.55,cv2.GaussianBlur(h,(0,0),22),.65,0);b=cv2.add(b,cv2.resize(gl,(W,H)))
    b=cv2.multiply(cv2.LUT(b,L),VG,scale=1/255.)
    if cap:
        t=i/F
        for j,(tx,a0,e) in enumerate(CH):
            nx=CH[j+1][1] if j+1<len(CH) else 999
            if a0-.03<=t<min(nx-.03,e+.35):
                c,a=img(tx);k=min(1,(t-a0+.03)/.10);z=.88+.12*(1-(1-k)**2)
                if z<.999:c=cv2.resize(c,None,fx=z,fy=z);a=cv2.resize(a,None,fx=z,fy=z)[...,None]
                y0=int(H*.745-c.shape[0]/2);x0=int(W/2-c.shape[1]/2);r=b[y0:y0+c.shape[0],x0:x0+c.shape[1]];r[:]=np.clip(r*(1-a)+c*a,0,255).astype(np.uint8);break
    return b
if __name__=='__main__':
    if sys.argv[1]=='sheet':
        Q=[int(x) for x in sys.argv[3:]];n=6;R=[]
        for q in range(0,len(Q),n):r=[cv2.resize(frame(i),(360,640),interpolation=cv2.INTER_AREA) for i in Q[q:q+n]];r+=[r[0]*0]*(n-len(r));R.append(np.hstack(r))
        cv2.imwrite(sys.argv[2],np.vstack(R),[1,90])
    else:
        o=sys.argv[1];p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i','mix.wav','-c:v','libx264','-preset','slow','-crf','17','-profile:v','high','-g','60','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','256k','-t','13.6','-movflags','+faststart',o],stdin=subprocess.PIPE)
        for i in range(408):p.stdin.write(cv2.cvtColor(frame(i),cv2.COLOR_BGR2RGB).tobytes())
        p.stdin.close();sys.exit(p.wait())
