s=open('../e9/eng.js').read()
i=s.index("const setM=new T.ShaderMaterial");j=s.index("export const SET={};")
new=r'''const setM=new T.ShaderMaterial({uniforms:U,side:2,vertexShader:`attribute vec3 bk,bn;attribute float gl;uniform float nt,rd,lo;uniform vec4 br;varying vec3 c,wp,n,op;varying float g;
#ifdef RIG
uniform float rlo;uniform vec4 rb;
#endif
void main(){float L_=lo;vec3 p=position;
#ifdef RIG
L_=rlo;p.x*=1.+rb.x*sin(clamp(p.y/13.,0.,1.)*3.14159);p.z*=1.+rb.x*sin(clamp(p.y/13.,0.,1.)*3.14159);p.y*=1.+rb.y;p.x+=rb.z*p.y*p.y*.01;p.z+=rb.w*p.y*p.y*.01;
#endif
c=mix(bk*vec3(1.35,1.55,1.85),bn*1.75,L_);
#ifdef RIG
c*=mix(vec3(1.2),vec3(1.25,1.12,1.02),L_);
#endif
g=gl;vec4 w=modelMatrix*vec4(p,1.);op=p;n=mat3(modelMatrix)*normal;
if(w.x>350.&&w.x<700.){vec3 q=vec3(w.x-500.,w.y,w.z);float h=clamp(q.y/12.6,0.,1.),b=br.x;w.y+=b*1.7*smoothstep(.30,1.,h);float s=sin(h*3.14159*.8+.2);w.x+=q.x*.062*b*s;w.z+=q.z*.045*b*s;w.y+=br.y*exp(-dot(q.xz-br.zw,q.xz-br.zw)*.03)*(1.-h)*.6;}
wp=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}`,fragmentShader:'#include <packing>\n'+skyF+SHF+`varying vec3 c,wp,n,op;varying float g;uniform vec3 hz,alc,fpc;uniform float hd,dk,tm,wet,fg,pf;uniform vec4 fp,sq4;uniform vec4 hero[3],al,al2,cr[14],moon;uniform vec3 alc2;uniform float lo;
float hh(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}float v3(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(hh(i),hh(i+vec3(1,0,0)),f.x),mix(hh(i+vec3(0,1,0)),hh(i+vec3(1,1,0)),f.x),f.y),mix(mix(hh(i+vec3(0,0,1)),hh(i+vec3(1,0,1)),f.x),mix(hh(i+vec3(0,1,1)),hh(i+vec3(1,1,1)),f.x),f.y),f.z);}
float eli(vec2 p,vec2 r){return length(p/r)-1.;}
float whale(vec2 q){float b=eli(q,vec2(44.,11.5-.10*q.x));float t=eli((q-vec2(-46.,3.))*mat2(.95,-.3,.3,.95),vec2(18.,3.2));float f1=eli((q-vec2(-62.,9.))*mat2(.6,-.8,.8,.6),vec2(10.,2.8)),f2=eli((q-vec2(-62.,-2.))*mat2(.6,.8,-.8,.6),vec2(9.,2.6));float n1=eli((q-vec2(8.,-12.))*mat2(.72,.69,-.69,.72),vec2(12.,3.2));return min(min(min(b,t),min(f1,f2)),n1);}

#ifdef RIG
uniform vec2 rc;
#endif
void main(){
#ifdef RIG
if(op.y<rc.x||op.y>rc.y)discard;
#endif
vec3 v=cameraPosition-wp;float D=length(v);v/=D;vec3 N=normalize(n);if(dot(N,v)<0.)N=-N;bool rm=wp.x>350.&&wp.x<700.;float k=1.-smoothstep(20.,70.,D),nr=1.-smoothstep(12.,60.,D);vec3 sp=wp;
#ifdef RIG
sp=op;rm=false;
#endif
float a=v3(sp*1.7),b=v3(sp*9.);vec3 q=c*(1.+k*((a-.5)*.22+(b-.5)*.12));
float wd_=step(.137,g)*step(g,.177),sw_=step(.19,g)*step(g,.24),st_=step(.08,g)*step(g,.12),bk_=step(.255,g)*step(g,.295),ice=step(.45,g)*step(g,.49);if(rm&&sw_>.5)sw_=0.;
if(ice>.5){float T1=v3(vec3(wp.x*.10+2.*v3(wp*.045),wp.y*.02,wp.z*.10)),T2=v3(vec3(wp.x*.42,wp.y*.055,wp.z*.42)+T1*2.),T3=v3(wp*1.3);
 float h=clamp(wp.y/124.,0.,1.);vec3 deep=vec3(.010,.055,.095),mid=vec3(.030,.185,.255),hi=vec3(.20,.56,.66);vec3 base=mix(deep,mid,smoothstep(.05,.62,h+.25*(T1-.5)));base=mix(base,hi,smoothstep(.62,1.05,h+.35*(T2-.5)));
 float crk=1.-smoothstep(.0,.045,abs(v3(wp*.13+vec3(3.,0.,7.)*1.)-.5+.05*(T3-.5)));base+=crk*vec3(.05,.13,.15)*(.35+.65*T2);
 float fr=smoothstep(.55,.9,T2);base=mix(base,vec3(.36,.55,.62)*(.35+.65*h),fr*.35);
 vec2 wq=vec2(atan(wp.x,-wp.z)*96.+128.,wp.y-60.);float wh=1.-smoothstep(-.10,.20,whale(wq));base*=1.-.80*wh;{float e=length(wq-vec2(33.,0.5));base+=vec3(1.,.62,.22)*(smoothstep(1.5,.6,e)*1.3+.10*exp(-e*e*.03))*fp.w;}
 vec3 nn=normalize(N+.35*vec3(T2-.5,.4*(T1-.5),T3-.5));float lit=dot(c,vec3(.33));vec3 M=normalize(moon.xyz);float tr=pow(max(dot(-v,M),0.),7.);
 q=base*(.55+2.3*lit)+c*vec3(.22,.20,.17)*(.4+.6*T2);q+=vec3(.16,.62,.72)*tr*(.40+.9*h)*(1.-.7*wh)*(.6+.6*T2)*moon.w;q+=vec3(1.7,2.0,2.0)*pow(max(dot(-v,M),0.),420.)*moon.w*(.5+T2);
 vec3 r=reflect(-v,nn);float F=.04+.75*pow(1.-max(dot(nn,v),0.),4.);q+=skyc(vec3(r.x,abs(r.y),r.z))*F*1.3+vec3(.8,.95,1.)*pow(max(dot(r,sun),0.),40.)*.55;
 float sn1=smoothstep(.55,.82,N.y+(T1-.5)*.6);q=mix(q,vec3(.62,.80,.95)*(lit*1.5+.05),sn1*step(.0,n.y));}
else if(wd_>.5||bk_>.5||st_>.5){bool up_=abs(N.y)>.6;vec3 No=N;
#ifdef RIG
No=normalize(cross(dFdx(op),dFdy(op)));up_=abs(No.y)>.6;
#endif
 vec3 tg=up_?vec3(1.,0.,0.):normalize(vec3(-No.z,0.,No.x)+1e-4);float hx_=dot(sp,tg),vy=up_?sp.z:sp.y;float hgt_=0.,tn=1.;
 if(wd_>.5){float w1=v3(vec3(hx_*5.5+1.3*v3(vec3(hx_*.8,vy*.35,3.)),vy*.42,dot(sp,No)*.7)),w2=v3(vec3(hx_*19.,vy*.9,2.)),w3=v3(vec3(hx_*52.,vy*2.6,7.));tn=.76+.30*w1+.20*w2*nr+.14*w3*nr;hgt_=.045*w1+.026*w2+.009*w3;}
 else{float s1=v3(sp*1.6),s2=v3(sp*6.5);tn=.78+.30*s1+.20*s2*nr;hgt_=.05*s1+.03*s2;}
 q*=max(tn,.12);vec3 dx=dFdx(wp),dy=dFdy(wp);float hx=dFdx(hgt_),hy=dFdy(hgt_);vec3 r1_=cross(dy,N),r2_=cross(N,dx);float dt=dot(dx,r1_);vec3 M=normalize(abs(dt)*N-sign(dt)*(hx*r1_+hy*r2_)*1.1*(1.-smoothstep(40.,160.,D)));float dl=dot(M-N,normalize(vec3(-.45,.75,.55)));q*=clamp(1.+1.1*dl,.35,1.9);N=normalize(mix(N,M,.5));}
if(sw_>.5){float s1=v3(sp*.55),s2=v3(sp*2.3),s3=v3(sp*9.);bool gd=false;
#ifndef RIG
gd=abs(wp.y)<.5&&N.y>.7&&length(wp.xz)<66.;
#endif
 q=c*(.92+.13*s1+.08*s2+.05*s3*nr)*vec3(.95,.98,1.06);
 if(gd){float r=length(wp.xz);float pt=smoothstep(.50,.60,v3(wp*.13+2.)*.6+v3(wp*.45)*.3+.10*v3(wp*2.)-.18*smoothstep(30.,46.,r)+.03);vec3 n2=normalize(N+.10*vec3(v3(wp*2.)-.5,0.,v3(wp*2.+9.)-.5));vec3 r_=reflect(-v,n2);float F=.06+.9*pow(1.-max(dot(n2,v),0.),4.);float ck=1.-smoothstep(0.,.03,abs(v3(wp*.35+5.)-.5));vec3 ic=c*vec3(.10,.24,.31)+vec3(.006,.030,.045)+ck*c*.30+skyc(vec3(r_.x,abs(r_.y)+.02,r_.z))*F*.9+c*vec3(1.,.8,.55)*F*1.1;q=mix(q,ic,pt*.92);
  float tr_=smoothstep(.62,.75,v3(vec3(wp.x*2.2,0.,wp.z*.9)));q*=1.-.10*tr_*(1.-pt);}
 float sp_=step(.9935,hh(floor(sp*30.)))*nr;q+=sp_*dot(c,vec3(.55));q+=vec3(.010,.022,.045)*(.6+.4*N.y);}
if(g>.05&&g<.08&&k>.0){q*=.95+.10*v3(sp*22.);}
if(g>.3&&ice<.5){vec3 r=reflect(-v,N);float F=.05+.95*pow(1.-max(dot(N,v),0.),5.);float occ=rm?.25:.18+.82*smoothstep(.0,.6,r.y);q+=(skyc(r)*.55*occ+.02)*mix(F,max(F,.35),step(.6,g))*g;}
if(rm&&wet>.01){float up=N.y;float run=v3(vec3(wp.x*2.6+wp.z*2.6,wp.y*.35+tm*.55,1.)),dr=smoothstep(.62,.74,run)*step(abs(up),.5);vec3 r=reflect(-v,normalize(N+.35*vec3(run-.5,0.,run-.5)));float sp1=pow(max(dot(r,normalize(vec3(.2,.75,.35))),0.),18.);q=mix(q,q*vec3(.80,.62,.60),.55*wet);q+=wet*(dr*.35+.16)*(c*1.3+.02)*(.4+2.4*sp1)*vec3(1.,.82,.76)*step(.05,abs(g-8./255.));}
if(rm&&g>.02&&g<.04&&wp.y<0.)q=vec3(1.9,.40,.09)*(.18+fg)*(1.+.25*sin(tm*2.+wp.x));
if(rm&&fg>.01&&N.y>.5&&wp.y<.4){q+=vec3(.55,.10,.02)*fg*(.12+.25*v3(vec3(wp.x*.4,tm*.4,wp.z*.4)));}
if(g>.025&&g<.04&&!rm){q=c*1.0;}
for(int i=0;i<3;i++){vec4 h=hero[i];if(h.y<-900.)continue;vec3 o=wp-h.xyz;if(N.y>.5&&abs(o.y)<.6*h.w){float r=length(o.xz)/h.w;q*=1.-.62*exp(-r*r*1.6);}}
q*=mix(1.,mix(.5,.62,nt),(1.-SHD(wp,N))*smoothstep(-.05,.2,dot(N,sun)));
if(N.y>.5)for(int i=0;i<14;i++){vec4 h=cr[i];if(h.y<-900.)break;vec3 o=wp-h.xyz;if(abs(o.y)<1.6)q*=1.-.58*exp(-dot(o.xz,o.xz)/(h.w*h.w)*1.1);}
if(sq4.w>.001){vec2 e=abs(vec2(wp.x,-wp.z)-sq4.xy)-sq4.z;float d_=max(e.x,e.y);if(N.y>.6&&wp.y<.6){float m=1.-smoothstep(-.25,.10,d_+.25*(a-.5));vec3 gr=vec3(.30,.21,.15)*(dot(c,vec3(.4))+.03)*(.7+.6*v3(wp*2.))*(1.-.5*smoothstep(.55,.7,v3(wp*5.)));q=mix(q,gr*1.5,m*sq4.w);q*=1.-.45*sq4.w*exp(-d_*d_*3.);}}
vec3 ab=.10+c*.75;q+=ab*alc*al.w*(.25+.75*max(dot(N,normalize(al.xyz-wp)),0.))/(1.+dot(al.xyz-wp,al.xyz-wp)*.012);q+=ab*alc2*al2.w*(.25+.75*max(dot(N,normalize(al2.xyz-wp)),0.))/(1.+dot(al2.xyz-wp,al2.xyz-wp)*.012);
if(pf>.01){float L=dot(q,vec3(.3,.55,.15));q=mix(q,L*vec3(1.22,1.02,.80)*1.12,pf*.62);}q*=dk;
float f=rm?0.:1.-exp(-max(D-45.,0.)*hd);q=mix(q,hz*.95,f*.75);gl_FragColor=vec4(q,1.);}`});
export const rigM=()=>{const m=new T.ShaderMaterial({side:2,vertexShader:setM.vertexShader,fragmentShader:setM.fragmentShader});m.uniforms={...U,rlo:{value:1},rb:{value:new T.Vector4()},rc:{value:new T.Vector2(-99,99)}};m.defines={RIG:1};return m};export{setM};
'''
s=s[:i]+new+s[j:]
s=s.replace("pf:{value:0},","pf:{value:0},br:{value:new T.Vector4()},wet:{value:0},fg:{value:0},sq4:{value:new T.Vector4()},al2:{value:new T.Vector4(0,-99,0,0)},alc2:{value:new T.Color(1,.5,.2)},",1)
# loader : rig pieces go to their own table, not in the scene
s=s.replace("g.computeBoundingSphere();m=new T.Mesh(g,setM)}m.name=k;SET[k]=m;scene.add(m)}","if(k[0]=='h'){const X=1000+60*+k.slice(1);for(let q=0;q<nv;q++)pos[q*3]-=X;g.computeBoundingSphere();RIG[k]=g;continue}g.computeBoundingSphere();m=new T.Mesh(g,setM)}m.name=k;SET[k]=m;scene.add(m)}")
s=s.replace("export const SET={};","export const SET={},RIG={};")
s=s.replace("k==CITY.room:(!CITY.hide&&k!='ra')","k==CITY.room:(!CITY.hide&&k!='ra'&&k!='sea'&&!(CITY.no&&CITY.no.test(k)))").replace("CITY={h:()=>1,hide:0,room:''}","CITY={h:()=>1,hide:0,room:'',no:null}")
open('eng.js','w').write(s)
