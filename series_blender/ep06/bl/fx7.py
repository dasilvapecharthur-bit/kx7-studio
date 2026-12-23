s=open('/home/claude/bl/chars6.py').read();i=s.index("if __name__=='__main__':");exec(s[:i])
from PIL import Image,ImageDraw
from math import cos,sin,pi
def mouth(P,Q,teeth,tong,kw,brow):
    face2(P,eye='wide',mouth='none',brow=brow,**kw);im=Image.open(P).resize((2048,2048),Image.LANCZOS);u=20.48
    q=[(x*u,y*u) for x,y in Q];mk=Image.new('L',im.size,0);ImageDraw.Draw(mk).polygon(q,fill=255);ly=Image.new('RGBA',im.size,(46,12,16,255));e=ImageDraw.Draw(ly);e.ellipse([v*u for v in tong],fill=(210,80,86,255))
    if teeth:e.rectangle((0,50*u,2048,teeth*u),fill=(250,247,240,255))
    im.paste(ly,(0,0),mk);ImageDraw.Draw(im).line(q+[q[0],q[1]],fill=(26,16,18,255),width=30,joint='curve');im.resize((1024,1024),Image.LANCZOS).save(P)
for n,f,kw in CH:
    if not kw:continue
    O=f'/home/claude/fast/face_{n}_'
    mouth(O+'wide.png',[(50+4.6*cos(2*pi*k/60),71+6.2*sin(2*pi*k/60)) for k in range(60)],0,(46,73,54,82),kw,-1.0)
    sup=lambda a,e:(abs(a)**e)*(1 if a>0 else -1)
    mouth(O+'scream.png',[(50+(10.5+2.5*sin(2*pi*k/80))*sup(cos(2*pi*k/80),.75),75+11.5*sup(sin(2*pi*k/80),.8)) for k in range(80)],67.6,(42,79,58,96),kw,-1.3)
