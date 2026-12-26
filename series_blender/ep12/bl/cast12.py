# "The Hook" cast : small people who dress with what fell from above, and two giants
import sys
_AR=sys.argv[1:]
_c=open('/home/claude/bl/cast13.py').read();exec(_c[:_c.index("# ================= the family")]);_A=_AR
def overall(s,c,pin=1):
    A=s.m(c);W=.86*s.wt;TD=.50+.20*s.belly;y=s.cy-TD
    box((0,s.cy*.8-TD-.03,.98),(W*1.2,.10,.86),A,.05,par=s.b,seg=4);loft(s.b,A,[(.06,0,s.cy,W*1.03,TD*1.05),(.10,0,s.cy,W*1.09,TD*1.12),(.52,0,s.cy,W*1.09,TD*1.12),(.56,0,s.cy,W*1.03,TD*1.05)],72,7.)
    for e in(-1,1):strand([(e*W*.46,-TD-.10,1.36),(e*W*.52,-TD-.08,1.75),(e*W*.55,-.1,2.02),(e*W*.42,TD+.05,1.7),(e*W*.2,TD+.10,.9),(e*W*.1,TD+.08,.4)],[.11]*6,A,s.b,5,8,.35,(0,0,1))
    box((0,-TD-.10+s.cy*.8,.84),(W*.62,.05,.34),s.m(dk(c)),.04,par=s.b)
    if pin:cyl((-W*.46,-TD-.12,1.36),.12,.12,.07,s.m('#e8b84a','gold'),(pi/2,0,0),s.b,16,.02);cyl((W*.46,-TD-.12,1.36),.14,.14,.07,s.m('#d8352a'),(pi/2,0,0),s.b,16,.02);[cyl((W*.46+q*.045,-TD-.17,1.36),.022,.022,.02,s.m('#2a1a16'),(pi/2,0,0),s.b,8,0) for q in(-1,1)]
dk=lambda c,k=.78:'#%02x%02x%02x'%tuple(int(int(c[i:i+2],16)*k) for i in(1,3,5))
def wren(): # the boy who tells
    s=FK('#c98a62','#f0e6d0','#2f7a86','#7a4a2a',hd=(.70,.64,.66,2.9,.04),skirt=.34,sleeve='#f0e6d0',cuff='#d8603a',trim=None,belt=None,wt=.96);stripes(s,'#d8603a',2,1.62,.34,.13);C='#2a1a18';s.cap(C,1.07,.34);tufts(s,C,60,14,(.30,.55),.55,0,.15);fringe(s,C,9,.26,-.18,.16);overall(s,'#2f7a86');w,d,h=s.hd[:3];box((w*.70,-d*.95,Z(s,.86)),(.12,.16,.62),s.m('#e8c890','wood'),.03,(0,.5,0),s.h);return s
def _june(boot):
    s=FK('#f6cfae','#f0b41e','#e8e4e0' if not boot else '#e8e4e0','#d8302a' if boot else '#f0ece8',hd=(.74,.66,.64,2.9,.06),skirt=1.05,sleeve='#f0b41e',cuff='#d89a14',trim='#d89a14',belt=None,wt=1.0);C='#c8441c';s.cap(C,1.07,.34);w,d,h=s.hd[:3]
    for q in(-1,1):strand([(q*w*.86,.12,Z(s,.62)),(q*(w+.42),.10,Z(s,.92)),(q*(w+.78),.06,Z(s,.62)),(q*(w+.82),.0,Z(s,.10)),(q*(w+.66),-.02,Z(s,-.22))],[.20,.30,.32,.24,.04],s.m(C,'hair'),s.h,7,12,.85);tor((q*(w+.24),.11,Z(s,.80)),.20,.075,s.m('#2a9aa0'),(0,pi/2-.6*q,0),s.h)
    fringe(s,C,8,.20,.06,.15);toggles(s,'#6a3a24',3,1.5,.42);loft(s.b,s.m('#f0b41e'),[(1.70,0,.02,.84,.60),(1.74,0,.02,.95,.70),(2.0,0,.06,.92,.70),(2.06,0,.08,.74,.56)],60,5.);return s
def june():return _june(1)
def juneb():return _june(0)
def sol(): # the boy as tall as a mountain
    s=FK('#f0c09a','#f2ead8','#8a6a44','#5a3a24',hd=(.74,.68,.70,2.8,.03),skirt=.5,sleeve='#f2ead8',cuff='#2f4f8a',belt='#6a4428',wt=1.0);stripes(s,'#2f4f8a',5,1.62,.36,.14);C='#d89a3c';s.cap(C,1.06,.32);tufts(s,C,54,3,(.26,.5),.5,0,.15);fringe(s,C,9,.20,.14,.15);w,d,h=s.hd[:3];z=Z(s,.70)
    loft(s.h,s.m('#e0bc70'),[(z-.05,0,.04,w*2.0,d*2.05),(z+.0,0,.04,w*2.04,d*2.1),(z+.07,0,.04,w*1.5,d*1.55),(z+.12,0,.04,w*1.14,d*1.2),(z+.5,0,.05,w*1.08,d*1.14),(z+.74,0,.06,w*.92,d*.96),(z+.82,0,.06,w*.4,d*.4)],64,3.,lambda a,zz:.012*sin(a*30));loft(s.h,s.m('#d8482f'),[(z+.10,0,.04,w*1.19,d*1.25),(z+.12,0,.04,w*1.22,d*1.28),(z+.32,0,.05,w*1.18,d*1.24),(z+.34,0,.05,w*1.1,d*1.16)],60,3.)
    TD=.50
    for e in(-1,1):strand([(e*.50,-TD-.05,.15),(e*.48,-TD-.09,1.2),(e*.50,-.1,2.02),(e*.36,TD+.05,1.4),(e*.2,TD+.06,.2)],[.10]*5,s.m('#8a4a2a','leather'),s.b,6,8,.35,(0,0,1))
    return s
def grand(): # his grandfather
    s=FK('#dca284','#2a4a5a','#5a4a3a','#3a2a20',hd=(.78,.70,.74,2.9,-.02),wt=1.28,belly=.5,skirt=.6,sleeve='#2a4a5a',cuff='#1f3844',trim=None,belt=None);C='#f2eee4';s.cap(C,1.05,.30);beard(s,C,.85,1.05,15,2,1.15);stache(s,C,1.0,0);peaked(s,'#8a5a34','#6a4226',0,.36);loft(s.b,s.m('#1f3844'),[(1.72,0,-.02,.90,.66),(1.76,0,-.02,1.02,.76),(2.10,0,.0,.98,.74),(2.16,0,.02,.78,.60)],60,5.);[box((0,s.cy*.8-TDq(s)-.02,1.5-.34*i),(1.1,.05,.09),s.m('#3a6072'),.03,par=s.b) for i in range(4)];return s
TDq=lambda s:.50+.20*s.belly
# ---- the town
def v_thim(): # round lady, a thimble for a hat, an apron of stamps
    s=FK('#8a5a3c','#d8603a','#4a3a40','#3a2a24',hd=(.76,.68,.68,3,0),wt=1.3,belly=.6,skirt=1.95,sleeve='#d8603a',cuff='#f4e4c8',trim='#f4e4c8',belt=None);C='#1c100e';s.cap(C,1.07,.34);curls(s,C,50,4);w,d,h=s.hd[:3];z=Z(s,.80);M=s.m('#b8c0c4','metal');loft(s.h,M,[(z-.02,0,.04,w*1.22,d*1.28),(z+.03,0,.04,w*1.26,d*1.32),(z+.10,0,.04,w*1.10,d*1.16),(z+.80,0,.05,w*.92,d*.98),(z+.98,0,.05,w*.72,d*.78),(z+1.04,0,.05,w*.3,d*.3)],56,2.4,lambda a,zz:-.014*(sin(a*18)>.55)*(sin(zz*40)>0));apron(s,'#f0e4c8',1.);under(s);return s
def v_cork(): # thin man, cork on the head, long moustache
    s=FK('#f0c4a0','#4a6a3a','#3a3a30','#5a3a24',hd=(.62,.60,.80,2.4,.02),wt=.88,neck=.22,skirt=1.3,sleeve='#4a6a3a',cuff='#e8c84a',trim='#e8c84a',belt='#8a5a2a');C='#8a5a2a';s.cap(C,1.05,.3);stache(s,C,1.0,1);w,d,h=s.hd[:3];z=Z(s,.84);loft(s.h,s.m('#d8a870','wood'),[(z,0,.05,w*.92,d*.96),(z+.04,0,.05,w*1.0,d*1.04),(z+.80,0,.05,w*1.16,d*1.2),(z+.84,0,.05,w*1.08,d*1.1)],48,2.4);buttons(s,'#e8c84a',4);under(s);return s
def v_peg(): # girl with clothes pegs in the hair
    s=FK('#5a3624','#8a4ab0','#5a3624','#f0c040',hd=(.70,.64,.66,2.8,.04),wt=.92,skirt=1.3,sleeve='#8a4ab0',cuff='#f8d8f0',trim='#f8d8f0',belt='#f0c040');C='#120a08';s.cap(C,1.06,.33);w,d,h=s.hd[:3]
    for i in range(6):a=-.9+i*.36;strand([(sin(a)*w*.7,.05,Z(s,.95)),(sin(a)*(w+.35),.05,Z(s,1.35)+.25*cos(a)),(sin(a)*(w+.6),.0,Z(s,1.55)+.45*cos(a))],[.17,.16,.05],s.m(C,'hair'),s.h,5,10,.9);box((sin(a)*(w+.32),.05,Z(s,1.30)+.23*cos(a)),(.10,.16,.34),s.m(['#e8c890','#d8482f','#2a9a9a'][i%3],'wood'),.03,(0,a,0),s.h)
    fringe(s,C,6,.10,0,.12);under(s);return s
def v_sol(): # tin soldier, a fork as a spear on his back
    s=FK('#d8946a','#b8302a','#f0ece0','#1c1a20',hd=(.70,.64,.74,2.8,0),wt=1.12,skirt=.7,sleeve='#b8302a',cuff='#f0c840',trim='#f0c840',belt='#f0ece0');C='#3a2418';s.cap(C,1.04,.28);stache(s,C,.7,0);w,d,h=s.hd[:3];z=Z(s,.70);hatbox(s,'#1c1a24',1.15,1.02,.70,'#f0c840',0,.10);cyl((0,-d*1.12,z+.75),.2,.2,.06,s.m('#f0c840','gold'),(pi/2,0,0),s.h,20,.02);sph((0,-.1,z+1.4),(.2,.2,.34),s.m('#d8302a'),par=s.h);buttons(s,'#f0c840',4,.24);M=s.m('#b0b8bc','metal');strand([(.75,.80,-.9),(.62,.80,1.2),(.5,.80,3.2)],[.08,.09,.11],M,s.b,4,8,.7);box((.47,.80,3.55),(.62,.10,.5),M,.05,(0,-.06,0),s.b);[box((.47+(i-1.5)*.17,.80,4.2),(.09,.09,1.0),M,.03,(0,-.06,0),s.b) for i in range(4)];return s
def v_wool(): # old woman under a ball of wool
    s=FK('#e8b898','#3a6a8a','#3a3a48','#5a3a34',hd=(.68,.64,.64,2.6,0),wt=1.06,belly=.4,skirt=1.95,sleeve='#3a6a8a',cuff='#f0e8dc',trim='#f0e8dc',belt=None);C='#dcd8d4';s.cap(C,1.07,.34);w,d,h=s.hd[:3];c=(0,.08,Z(s,1.0)+.42);sph(c,(.70,.66,.60),s.m('#e87a9a'),par=s.h);[tor(c,.69,.05,s.m(['#f09ab4','#d8608a'][i%2]),(i*.5,i*.9,0),s.h) for i in range(8)];[strand([(q*.9,.3,Z(s,1.0)+1.3),(-q*.5,-.1,Z(s,1.0)-.1)],[.05,.05],s.m('#e8c890','wood'),s.h,3,8) for q in(-1,1)];fringe(s,C,6,.10,.1,.12);shawl(s,'#e8b84a','#fff0d0');glasses(s);under(s);return s
CH=[(f.__name__,f) for f in(wren,june,juneb,sol,grand,v_thim,v_cork,v_peg,v_sol,v_wool)]
if __name__=='__main__':
    import time
    for n,f in CH:
        if _A and n not in _A:continue
        t0=time.time();reset();KW={};r=f();hd=r.hd;exp_hero(dic(r),n);js=json.load(open(f'{OUT}/{n}.json'));js['hd']=list(hd)+[r.zc];js['v10']=1;js['mo']=r.mo;js['skin']=r.skin;json.dump(js,open(f'{OUT}/{n}.json','w'));print(n,round(time.time()-t0,1),flush=True)
