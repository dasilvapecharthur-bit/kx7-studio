import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=2560,1440
city=Image.open('/tmp/banner_city.png').convert('RGBA').resize((W,H))
# darken a bit so text pops
arr=np.array(city).astype(np.float32); arr[...,:3]*=.82; city=Image.fromarray(arr.astype(np.uint8))
MONT='/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
def F(sz,w=800):
    f=ImageFont.truetype(MONT,sz)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f
CY=(94,226,255)
# safe area 1546x423 centred
sx0,sy0=(W-1546)//2,(H-423)//2; sx1,sy1=sx0+1546,sy0+423
lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
# holo panel
px0,py0,px1,py1=sx0+40,sy0+30,sx1-40,sy1-30
d.rounded_rectangle((px0,py0,px1,py1),36,fill=(7,14,32,215))
glow=Image.new('RGBA',(W,H),(0,0,0,0)); g=ImageDraw.Draw(glow)
g.rounded_rectangle((px0,py0,px1,py1),36,outline=CY+(255,),width=14)
glow=glow.filter(ImageFilter.GaussianBlur(22))
out=Image.alpha_composite(city,glow); out=Image.alpha_composite(out,lay)
d=ImageDraw.Draw(out)
d.rounded_rectangle((px0,py0,px1,py1),36,outline=CY+(255,),width=5)
# header row
d.ellipse((px0+40,py0+34,px0+62,py0+56),fill=CY+(255,))
d.text((px0+80,py0+45),'NEW EPISODES EVERY DAY',font=F(34,700),fill=(170,244,255,255),anchor='lm')
pill='14:00  •  01:00'; f=F(30,800); tw=d.textlength(pill,font=f)
d.rounded_rectangle((px1-60-tw-40,py0+22,px1-60,py0+68),23,outline=(255,206,64,255),width=3)
d.text((px1-60-tw/2-20,py0+45),pill,font=f,fill=(255,206,64,255),anchor='mm')
# title with glow
cx=W//2; ty=(py0+py1)//2+12
t=Image.new('RGBA',(W,H),(0,0,0,0)); td=ImageDraw.Draw(t)
td.text((cx,ty),'ORIGIN STORY',font=F(150,900),fill=(255,255,255,255),anchor='mm')
tg=t.filter(ImageFilter.GaussianBlur(18)); ta=np.array(tg); ta[...,:3]=CY; ta[...,3]=(ta[...,3]*.75).astype(np.uint8)
out=Image.alpha_composite(out,Image.fromarray(ta)); out=Image.alpha_composite(out,t)
d=ImageDraw.Draw(out)
d.text((cx,py1-52),'How was it created?  The true, funny stories behind everything.',font=F(36,600),fill=(200,222,255,255),anchor='mm')
out.convert('RGB').save('/mnt/user-data/outputs/banniere_youtube_origin_story.png',optimize=True)
# preview with safe area outline
pv=out.copy(); pd=ImageDraw.Draw(pv); pd.rectangle((sx0,sy0,sx1,sy1),outline=(255,0,0,255),width=4)
pv.convert('RGB').resize((1280,720)).save('/tmp/banner_preview.png')
