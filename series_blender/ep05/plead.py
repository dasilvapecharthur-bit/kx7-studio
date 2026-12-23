import sys;sys.argv=['x'];src=open('/home/claude/bl/exph.py').read();exec(src[:src.index("KW=dict(hair")])
from PIL import Image,ImageDraw
P='/home/claude/fast/face_plead.png';face2(P,eye='wide',mouth='none',brow=-1.35,hair='#7a3418');im=Image.open(P).resize((2048,2048),Image.LANCZOS);d=ImageDraw.Draw(im);u=20.48
# square, angry mouth : teeth top and bottom
Q=[(44,65),(50,63.4),(56,65),(61,73),(63.5,82),(58,80.2),(50,79),(42,80.2),(36.5,82),(39,73)];q=[(x*u,y*u) for x,y in Q];mk=Image.new('L',im.size,0);ImageDraw.Draw(mk).polygon(q,fill=255);ly=Image.new('RGBA',im.size,(46,12,16,255));e=ImageDraw.Draw(ly);e.ellipse((42*u,74*u,58*u,90*u),fill=(210,80,86,255));e.rectangle((0,60*u,2048,67.6*u),fill=(250,247,240,255));e.rectangle((0,88*u,2048,90*u),fill=(250,247,240,255));im.paste(ly,(0,0),mk);ImageDraw.Draw(im).line(q+[q[0],q[1]],fill=(26,16,18,255),width=30,joint='curve');im.resize((1024,1024),Image.LANCZOS).save(P)
