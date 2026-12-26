# drawn faces of the square people, one picture per frame : eyes, lids, brows, mouth shapes with teeth and tongue, blush, tears
import cairo,math,numpy as np
from math import sin,cos,pi
S=768
def h2(c,a=1.):c=c.lstrip('#');return tuple(int(c[i:i+2],16)/255 for i in(0,2,4))+(a,)
def mixc(a,b,k):a,b=h2(a),h2(b);return tuple(x+(y-x)*k for x,y in zip(a[:3],b[:3]))+(1,)
D=dict(op=1.,lo=0.,px=0.,py=0.,pu=1.,br=0.,ti=0.,sq=0.,jaw=0.,wd=1.,sm=0.,ro=0.,te=1.,tear=0.,bl=.35,wr=0.,brL=0.,brR=0.,sk=0.) # neutral
class Face:
    """look : skin, iris, brow, lash ; ew eh eye half sizes, dx half distance, ey height, bw brow width/thickness, age, freck, mou width"""
    def __init__(s,skin,iris='#5a3a20',brow='#3a2416',ew=.108,eh=.125,dx=.235,ey=.475,bt=.030,bl_='#e0604a',age=0,frk=0,mw=.10,my=.785,lash=0,lip=None,glass=None,mark=None):s.__dict__.update(locals())
    def draw(s,**k):
        q=dict(D);q.update(k);su=cairo.ImageSurface(cairo.FORMAT_ARGB32,S,S);c=cairo.Context(su);c.scale(S,S);c.set_antialias(cairo.ANTIALIAS_BEST);c.set_source_rgba(*h2(s.skin));c.paint();c.set_line_cap(1);c.set_line_join(1);ink='#1c100e'
        def rg(x,y,r,col,a):
            g=cairo.RadialGradient(x,y,0,x,y,r);z=h2(col);g.add_color_stop_rgba(0,*z[:3],a);g.add_color_stop_rgba(.55,*z[:3],a*.55);g.add_color_stop_rgba(1,*z[:3],0);c.set_source(g);c.arc(x,y,r,0,7);c.fill()
        for e in(-1,1):rg(.5+e*.325,.655,.13,s.bl_,.55*q['bl']+.10)
        rg(.5,.60,.07,s.bl_,.12)
        dk=mixc(s.skin,'#5a1c10',.45)
        if s.frk:
            for i in range(s.frk):
                a=i*2.399;x=.5+(-1 if i%2 else 1)*(.17+.075*(i*.37%1)*2-.04);y=.60+.055*((i*.61)%1);c.set_source_rgba(*dk[:3],.55);c.arc(x,y,.0062+.002*(i%3),0,7);c.fill()
        for e in(-1,1):
            X=.5+e*s.dx;Y=s.ey;w,h=s.ew,s.eh;op=max(0,min(1.25,q['op']));up=Y-h*(1.0*op) if op>.05 else Y+h*.25;lo=Y+h*(.86-.55*q['lo'])
            if op<=.05:lo=Y+h*.3
            tl=.05*h
            def lid(u):# upper line
                return up+(1-(1-abs(u)**2.2))*0+(abs(u)**2.4)*(Y-up)*1.0+(.02*u*e if s.lash else 0)
            def low(u):return lo-(abs(u)**2.4)*(lo-Y)*1.0
            P=[-1+2*i/28 for i in range(29)];A=[(X+u*w,lid(u)) for u in P];B=[(X+u*w,low(u)) for u in P[::-1]]
            c.save();c.move_to(*A[0]);[c.line_to(*p) for p in A[1:]+B];c.close_path()
            if op>.05:
                c.set_source_rgba(.985,.98,.965,1);c.fill_preserve();c.clip();ix=X+q['px']*w*.46;iy=Y-.02+q['py']*h*.46+.012;r=h*.66;pr=r*.50*q['pu']
                g=cairo.LinearGradient(0,iy-r,0,iy+r);g.add_color_stop_rgba(0,*mixc(s.iris,'#000000',.55));g.add_color_stop_rgba(.55,*h2(s.iris));g.add_color_stop_rgba(1,*mixc(s.iris,'#fff2c8',.42));c.set_source(g);c.arc(ix,iy,r,0,7);c.fill();c.set_source_rgba(*mixc(s.iris,'#000000',.72));c.set_line_width(.007);c.arc(ix,iy,r-.003,0,7);c.stroke()
                c.set_source_rgba(.03,.02,.02,1);c.arc(ix,iy,pr,0,7);c.fill();c.set_source_rgba(1,1,1,.97);c.arc(ix-r*.34,iy-r*.40,r*.235,0,7);c.fill();c.set_source_rgba(1,1,1,.55);c.arc(ix+r*.36,iy+r*.38,r*.12,0,7);c.fill()
                g=cairo.LinearGradient(0,up,0,up+h*.75);g.add_color_stop_rgba(0,.18,.08,.10,.50);g.add_color_stop_rgba(1,.18,.08,.10,0);c.set_source(g);c.paint()
                if q['tear']:c.set_source_rgba(.78,.92,1,.75*min(1,q['tear']));c.rectangle(X-w,lo-h*.24*min(1,q['tear']),2*w,h);c.fill()
            c.restore()
            c.set_source_rgba(*h2(ink));c.set_line_width(.0185);c.move_to(*A[0]);[c.line_to(*p) for p in A[1:]];c.stroke()
            if op>.05:c.set_line_width(.0065);c.set_source_rgba(*h2(ink,.75));c.move_to(*B[0]);[c.line_to(*p) for p in B[1:]];c.stroke()
            if s.lash:
                c.set_source_rgba(*h2(ink));c.set_line_width(.012)
                for u,l in((.78,.040),(.98,.046)):x=X+e*u*w;y=lid(e*u);c.move_to(x,y);c.line_to(x+e*l*.8,y-l*.75);c.stroke()
            if op>.3:c.set_line_width(.0055);c.set_source_rgba(*dk[:3],.65);z=.030+.012*op;c.move_to(X-w*.72,lid(-.72)-z*.8);c.curve_to(X-w*.3,up-z*1.25,X+w*.3,up-z*1.25,X+w*.72,lid(.72)-z*.8);c.stroke()
            if q['lo']>.15 or s.age:c.set_line_width(.005);c.set_source_rgba(*dk[:3],.5);c.move_to(X-w*.6,lo+.028);c.curve_to(X-w*.2,lo+.040,X+w*.3,lo+.040,X+w*.65,lo+.022);c.stroke()
            # brow
            by=Y-h-.050-.050*q['br']-.05*(q['brL'] if e<0 else q['brR'])+.012*q['lo'];ti=q['ti'];sq=q['sq'];L=s.ew*1.18;c.set_source_rgba(*h2(s.brow));pt=[]
            for i in range(17):u=-1+2*i/16;x=X-e*.030*sq+u*L;inn=(1-u*e)/2;y=by-ti*.075*(inn-.35)+.030*sq*inn-.016*(1-u*u);pt.append((x,y,s.bt*(.55+.45*(1-abs(u)**3))*(.8+.35*inn)))
            c.move_to(pt[0][0],pt[0][1]);[c.line_to(x,y-t*.55) for x,y,t in pt];[c.line_to(x,y+t*.45) for x,y,t in pt[::-1]];c.close_path();c.fill_preserve();c.set_line_width(.008);c.stroke()
        if q['sq']>.3:c.set_line_width(.006);c.set_source_rgba(*dk[:3],.7*q['sq']);[(c.move_to(.5+e*.018,s.ey-.13),c.line_to(.5+e*.012,s.ey-.085),c.stroke()) for e in(-1,1)]
        if q['wr'] or s.age:
            c.set_line_width(.0055)
            for i in range(2 if not s.age else 3):a=max(q['wr'],.45*s.age);c.set_source_rgba(*dk[:3],.5*a);y=.10+.045*i;c.move_to(.30+.03*i,y);c.curve_to(.4,y-.014,.6,y-.014,.70-.03*i,y);c.stroke()
        c.set_line_width(.008);c.set_source_rgba(*dk[:3],.75);c.move_to(.478,.622);c.curve_to(.488,.640,.512,.640,.522,.622);c.stroke()
        # mouth
        X,Y=.5+.02*q['sk'],s.my;W=s.mw*q['wd']*(1-.50*q['ro']);J=q['jaw'];sm=q['sm'];cy=lambda u:-sm*.050*(abs(u)**1.7)+.012*sm
        P=[-1+2*i/28 for i in range(29)];top=[(X+u*W,Y+cy(u)-(1-u*u)*(.012+.030*J+.018*q['ro']*J)+.010*q['sk']*u) for u in P];bot=[(X+u*W,Y+cy(u)+(1-abs(u)**(2.4))*(.125*J)*(1+.25*q['ro'])+.010*q['sk']*u) for u in P[::-1]]
        if J>.05:
            c.save();c.move_to(*top[0]);[c.line_to(*p) for p in top[1:]+bot];c.close_path();c.set_source_rgba(.20,.035,.05,1);c.fill_preserve();c.clip();b=Y+.125*J
            c.set_source_rgba(.86,.36,.36,1);c.save();c.translate(X,b+.012);c.scale(W*.72,.055*min(1,J*1.6)+.006);c.arc(0,0,1,0,7);c.restore();c.fill()
            if q['te']>.05:c.set_source_rgba(.99,.985,.96,1);c.rectangle(X-W*.80,Y-.08,W*1.6,.08-.010+.030*q['te']*min(1,J*2.4)-sm*.010);c.fill()
            c.restore();c.set_source_rgba(*h2('#3a1410'));c.set_line_width(.010);c.move_to(*top[0]);[c.line_to(*p) for p in top[1:]+bot];c.close_path();c.stroke()
        else:
            c.set_source_rgba(*h2('#3a1410'));c.set_line_width(.0135);c.move_to(*[(X+u*W,Y+cy(u)*1.2+.010*q['sk']*u) for u in P][0]);[c.line_to(X+u*W,Y+cy(u)*1.2+.010*q['sk']*u) for u in P];c.stroke()
        if s.lip:c.set_source_rgba(*h2(s.lip,.9));c.set_line_width(.012);c.move_to(*top[4]);[c.line_to(*p) for p in top[4:25]];c.stroke()
        if abs(sm)>.35:c.set_line_width(.006);c.set_source_rgba(*dk[:3],.55*min(1,abs(sm)));[(c.arc(X+e*(W+.028),Y+cy(1)+.002,.022,*( (-.9,.9) if e>0 else (pi-.9,pi+.9))),c.stroke()) for e in(-1,1)]
        c.set_line_width(.006);c.set_source_rgba(*dk[:3],.35);yb=Y+.125*J+.045;c.move_to(X-.03,yb);c.curve_to(X-.01,yb+.008,X+.01,yb+.008,X+.03,yb);c.stroke()
        if q['tear']>1:
            t=q['tear']-1;x=.5+s.dx+.01;y0=s.ey+s.eh*.9;y=y0+.30*min(1,t);g=cairo.LinearGradient(0,y0,0,y);g.add_color_stop_rgba(0,.85,.95,1,.35);g.add_color_stop_rgba(1,.90,.97,1,.9);c.set_source(g);c.set_line_width(.018);c.move_to(x,y0);c.line_to(x,y);c.stroke();c.set_source_rgba(1,1,1,.95);c.arc(x-.003,y-.004,.005,0,7);c.fill()
        a=np.ndarray((S,S,4),np.uint8,su.get_data())[...,:3][...,::-1].copy();return a
VIS=dict(sil=(0,1,0),A=(.80,1.05,0),E=(.50,1.15,0),I=(.28,1.25,0),O=(.62,.85,.75),U=(.34,.75,1.),M=(0,.95,.1),F=(.13,1.,.1),L=(.38,1.05,0),S=(.17,1.15,0),R=(.30,.85,.55),W=(.20,.7,1.))
PH=dict(AA='A',AE='A',AH='E',AO='O',AW='A',AY='A',EH='E',ER='R',EY='E',IH='I',IY='I',OW='O',OY='O',UH='U',UW='U',B='M',M='M',P='M',F='F',V='F',L='L',N='S',T='S',D='S',S='S',Z='S',SH='U',CH='U',JH='U',ZH='U',TH='L',DH='L',K='E',G='E',NG='E',HH='E',Y='I',R='R',W='W')
if __name__=='__main__':
    import cv2
    f=Face('#e8a87c',iris='#7a4a1c',brow='#8a3c18',frk=14);R=[f.draw(),f.draw(sm=.8,op=1.05,br=.3),f.draw(op=1.2,br=1,jaw=.8,wd=1.1,pu=.7),f.draw(op=.8,ti=.9,br=.3,sm=-.5,tear=.8,px=-.3,py=-.4),f.draw(op=.7,ti=.8,sm=.6,jaw=.25,tear=1.7,lo=.3),f.draw(op=0,sm=.5)]
    g=Face('#c98a5e',iris='#3a6a5a',brow='#e8e4dc',age=1,lash=1);R+=[g.draw(),g.draw(jaw=.6,ro=.8,br=.6)]
    cv2.imwrite('fc.jpg',np.hstack([cv2.resize(r[...,::-1],(320,320),interpolation=cv2.INTER_AREA) for r in R]),[1,92])
