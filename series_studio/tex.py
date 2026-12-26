# material library : tileable maps (albedo variation, normal, roughness) made by maths, free
import numpy as np,cv2
from numpy.fft import fft2,ifft2
N=1024;rg=np.random.default_rng(3);yy,xx=np.mgrid[0:N,0:N]/N
def fb(beta=2.,lo=2,hi=512,ax=1.,ay=1.,seed=0):
    r=np.random.default_rng(seed);f=np.fft.fftfreq(N)*N;fx,fy=np.meshgrid(f,f);k=np.sqrt((fx*ax)**2+(fy*ay)**2);k[0,0]=1;a=np.where((k>=lo)&(k<=hi),k**(-beta/1.),0)
    z=np.real(ifft2(fft2(r.normal(size=(N,N)))*a));return (z-z.mean())/z.std()
def nor(h,s):
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*s;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*s;n=np.dstack([-dx,dy,np.ones_like(h)]);n/=np.linalg.norm(n,axis=2,keepdims=True);return n
def save(n,alb,h,s,ro=None):
    alb=np.clip(alb,0,1.);A=(np.clip(alb,0,1)*255).astype(np.uint8);A=A if A.ndim==3 else np.dstack([A]*3);r=np.clip(ro if ro is not None else np.full((N,N),.7),0,1)
    cv2.imwrite(f'tex/{n}_a.png',A[...,::-1]);m=nor(h,s)*.5+.5;cv2.imwrite(f'tex/{n}_n.png',(m[...,::-1]*255).round().astype(np.uint8));cv2.imwrite(f'tex/{n}_r.png',(r*255).astype(np.uint8))
def vor(P,jit=.8,seed=1,met=2.):
    r=np.random.default_rng(seed);nx,ny=P;pts=[];
    for j in range(ny):
        for i in range(nx):pts.append(((i+.5+(j%2)*.5+(r.random()-.5)*jit)/nx,(j+.5+(r.random()-.5)*jit)/ny))
    d1=np.full((N,N),9.);d2=np.full((N,N),9.);ID=np.zeros((N,N),int)
    for k,(px,py) in enumerate(pts):
        dx=np.abs(xx-px%1);dx=np.minimum(dx,1-dx)*nx;dy=np.abs(yy-py%1);dy=np.minimum(dy,1-dy)*ny;d=(dx**met+dy**met)**(1/met)
        m=d<d1;d2=np.where(m,d1,np.minimum(d2,d));d1=np.where(m,d,d1);ID=np.where(m,k,ID)
    return d1,d2-d1,ID,len(pts)
sm=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def main():
    n1,n2,n3=fb(1.4,2,300,seed=1),fb(1.0,20,400,seed=2),fb(1.6,1,40,seed=5)
    # weave
    f=64;u,v=xx*f,yy*f;a=(np.floor(u)+np.floor(v))%2;w=np.where(a>0,np.abs(np.sin(np.pi*u)),np.abs(np.sin(np.pi*v)));w=w**.6
    save('weave',.80+.16*w+.03*n2+.03*n3,w+.10*n2,1.6,.82+.05*n2)
    # knit : V stitches
    f=18;u,v=xx*f,yy*f*1.0;fu=u%1;s=np.abs(fu-.5)*2;t=(v*1.5+ (1-s)*.75)%1;h=np.sqrt(np.clip(1-((t-.5)*2)**2,0,1))*(1-sm(np.abs(s-.5)*2,.75,1.));save('knit',.55+.42*h+.03*n2,h*1.+.08*n2,2.6,.9+0*h)
    # leather, skin, hair, metal
    d1,e,i,_=vor((60,60),.9,4);h=sm(e,0,.35);save('leather',.82+.12*h+.05*n3,h*.5+.05*n2,1.2,.45+.1*n1)
    save('skin',.95+.025*n3+.012*n2,.12*n2+.08*n1,.5,.50+.05*n1)
    h=fb(1.1,4,400,1.,.045,seed=8);save('hair',.80+.13*h,h*.5,1.5,.55+.08*h)
    # limestone wall : big cut blocks, worn edges
    R=[];H=np.zeros((N,N));C=np.zeros((N,N));rows=6;r=np.random.default_rng(9)
    for j in range(rows):
        cuts=np.sort((np.arange(4)+r.uniform(-.22,.22,4)+(j%2)*.5)/4%1)
        xo=xx-cuts[0];xo%=1;c=(cuts-cuts[0])%1;c=np.append(c,1.);k=np.searchsorted(c,xo,side='right')-1;k=np.clip(k,0,3);l=c[k];w=c[k+1]-l
        ex=np.minimum(xo-l,l+w-xo);fy=(yy*rows)%1;ey=np.minimum(fy,1-fy)/rows;m=(np.floor(yy*rows)==j);e=np.minimum(ex,ey)+.0022*n2*.6+.0012*n1;hh=sm(e,.001,.012);tone=r.uniform(-1,1,4)[k];H=np.where(m,hh,H);C=np.where(m,tone,C)
    pit=np.clip(fb(.9,30,300,seed=12)-1.6,0,1);h=H+.10*n1+.05*n2-.35*pit;save('stone',.80+.055*C+.05*n1+.02*n2-.28*(1-H)-.12*pit,h,3.2,.82+.05*n1)
    cr=np.abs(fb(1.8,3,200,seed=21));cr=1-sm(cr,0,.03);save('plaster',.86+.045*n3+.035*n1-.10*cr,.16*n1+.10*n2-.3*cr,2.6,.88+0*n1)
    # paving
    d1,e,i,k=vor((9,9),.75,31,3.);T=np.random.default_rng(2).uniform(-1,1,k)[i];h=sm(e+.03*n2,.02,.20);save('pave',.72+.10*T+.05*n1-.34*(1-h),h+.10*n1+.04*n2,5.5,.62+.14*n1+.1*(1-h))
    # wood
    p=5;fu=(xx*p)%1;pl=np.floor(xx*p).astype(int);off=np.random.default_rng(6).uniform(0,1,p)[pl];g=fb(1.2,3,400,.04,1.,seed=33).T*0+fb(1.2,3,400,1.,.04,seed=33).T;g2=np.sin(2*np.pi*(xx*14+.6*fb(1.8,1,12,1,.15,seed=34).T+off*9));e=np.minimum(fu,1-fu)/p;gap=sm(e,.001,.006);save('wood',(.74+.08*g+.07*g2+.10*(off-.5))*(.35+.65*gap),gap+.08*g+.05*g2,2.6,.6+.08*g)
    # tiles (roof, floor) , sand , leaf , plain metal wear
    f=8;u,v=xx*f,yy*f;ro=np.floor(v);uu=(u+(ro%2)*.5)%1;vv=v%1;h=np.sqrt(np.clip(1-((uu-.5)*1.9)**2,0,1))*(.45+.55*vv);T=np.random.default_rng(8).uniform(-1,1,(f,f))[ro.astype(int)%f,np.floor(u+(ro%2)*.5).astype(int)%f];save('tile',.70+.14*T+.06*n1-.4*(1-sm(h,.0,.35)),h+.05*n1,7.,.75+.08*n1)
    h=np.sin(2*np.pi*(yy*16+.5*fb(1.9,1,14,seed=41)));save('sand',.90+.03*h+.03*n2,.5*h+.1*n2,1.5,.95+0*h)
    save('metal',.86+.08*n1,.08*n2+.05*n1,1.,.34+.13*n1)
main()
