import re
w=open('/home/claude/kx7-studio/series_blender/ep09/film/world9.js').read()
a=w.index("// bread :");b=w.index("{const g=SET.vf?.geometry");w=w[:a]+w[b:]
w=w.replace("import{LOOKS,drawMask}from'./mask.js'","import{LOOKS,drawMask}from'./looks.js'").replace("./kit9.js","./kit10.js").replace("||'s9'","||'s10'")
a=w.index("const LDT=(");b=w.index("// ---- paper lanterns");w=w[:a]+w[b:]
a=w.index("// ---- a mask as an object");b=w.index("const PF=await");w=w[:a]+open('props10.js').read()+w[b:]
w=w.replace("// the square inside the stump, the great mask, the clock, the crowd, the masks one can hold","// the frozen harbour : clock, lanterns, letters, bread, ball, the crowd").replace("// clock hands and wooden lids of the great mask","// clock hands")
w=w.replace("PRE.push(()=>{m.visible=cp.visible=!CITY.room})","PRE.push(()=>{m.visible=cp.visible=!CITY.room;m.count=cp.count=floor(n*(CITY.lan??.55))})")
w=w.replace("import*as K from","import{RoundedBoxGeometry as RBG}from'three/addons/geometries/RoundedBoxGeometry.js';import*as K from",1)
open('world10.js','w').write(w)
k=open('/home/claude/kx7-studio/series_blender/ep09/film/kit9.js').read()
k=k.replace(" if(m>.5&&m<1.5){"," if(m>12.5){float s=sin(t*1.1+ph);al=ar=.04*s;sy=.50;hd=.03*sin(t*.8+ph);hz2=.10*sin(t*.5+ph*4.);bn=.015*s;dz=0.;}\n else if(m>.5&&m<1.5){",1);open('kit10.js','w').write(k)
h=open('/home/claude/kx7-studio/series_blender/ep09/film/hero.js').read().replace("from'./mask.js'","from'./looks.js'");open('hero.js','w').write(h)
e=open('/home/claude/kx7-studio/series_blender/ep09/film/eng.js').read()
a=e.index("float fl_=0.;if(N.y>.5&&abs(wp.y)<.2)");b=e.index("if(sn>.01&&sw_<.5&&g<.6)")
e=e[:a]+"""float fl_=0.;if(N.y>.5&&abs(wp.y)<.2&&length(wp.xz)<54.){fl_=1.;float r=length(wp.xz);float tr=v3(wp*1.15)*.5+v3(wp*3.1+4.)*.32+v3(wp*8.3)*.18*nr;q*=.80+.36*tr;
 vec2 fp_=wp.xz*1.35;vec2 fi=floor(fp_);vec2 fo=vec2(hh(vec3(fi,1.)),hh(vec3(fi,2.)))*.5+.25;vec2 fd=fract(fp_)-fo;float fa=6.28*hh(vec3(fi,3.));fd=vec2(cos(fa)*fd.x+sin(fa)*fd.y,-sin(fa)*fd.x+cos(fa)*fd.y);float fs=1.-smoothstep(.10,.17,length(fd*vec2(1.7,.85)));q*=1.-.30*fs*nr*step(.35,hh(vec3(fi,4.)));
 float ic=v3(wp*.105+vec3(3.,0.,8.))*.72+v3(wp*.42)*.20+v3(wp*1.7)*.08;ic+=.16*(1.-smoothstep(4.,15.,r))-.30*smoothstep(27.,36.,r);float im=smoothstep(.57,.63,ic);if(im>.001){vec2 u=wp.xz+1.6*vec2(v3(wp*.35),v3(wp*.35+9.));float c1=abs(v3(vec3(u*.42,1.))-.5),c2=abs(v3(vec3(u*1.25,5.))-.5);float w1=fwidth(c1)+.004,w2=fwidth(c2)+.006;float ck=(1.-smoothstep(w1,w1*2.5+.004,c1))*.9+(1.-smoothstep(w2,w2*2.2,c2))*.45*nr;float L=dot(c_,vec3(.33));vec3 ice=vec3(.075,.17,.235)*(.25+1.7*L)+vec3(.05,.12,.16)*v3(wp*.8)*L*2.;ice+=vec3(.55,.75,.88)*ck*(.05+L*.42);vec3 M_=normalize(N+.035*vec3(v3(wp*2.)-.5,0.,v3(wp*2.+9.)-.5));vec3 R2=reflect(-v,M_);float F2=.05+.7*pow(1.-max(dot(M_,v),0.),4.);ice+=skyc(R2)*F2*1.2+c_*vec3(1.1,.85,.6)*F2*1.3;ice*=.80;q=mix(q,ice,im);}}
"""+e[b:]
a=e.index("if(fl_>.5){float r=length(wp.xz);w*=");b=e.index("if(mlt.w>.01)");e=e[:a]+"if(fl_>.5)w=0.;"+e[b:]
e=e.replace("U={lo:{value:1},","U={lo:{value:1},dy:{value:0},").replace("uniform float nt,rd,lo;varying","uniform float nt,rd,lo,dy;varying").replace("c=mix(bk*vec3(1.5,1.6,1.75),bn*1.75,lo);","c=mix(bk*vec3(1.5,1.6,1.75),bn*1.75,lo);c=mix(c,bk*vec3(6.2,4.7,3.5)+bn*.45*lo,dy);")
e=e.replace("uniform float nt,rd;uniform vec3 sun;","uniform float nt,rd,dy;uniform vec3 sun;").replace("return mix(q,r,rd);}","q=mix(q,r,rd);vec3 y=mix(vec3(1.22,.95,.74),vec3(.62,.80,1.02),smoothstep(0.,.20,h));y=mix(y,vec3(.20,.44,.86),smoothstep(.16,.75,h));y+=vec3(1.,.80,.5)*(.35*pow(sd,8.)+.8*pow(sd,90.));return mix(q,y,dy*(1.-rd));}")
e=e.replace("bk*vec3(6.2,4.7,3.5)+bn*.45*lo","bk*vec3(8.0,6.1,4.6)+bn*.45*lo+vec3(.030,.026,.030)")
open('eng.js','w').write(e)
f=open('/home/claude/kx7-studio/series_blender/ep09/film/face.js').read()
f=f.replace("x.lineCap='round';x.lineJoin='round';","x.lineCap='round';x.lineJoin='round';if(L.dark){dark(x,L,f,t);x.setTransform(1,0,0,1,0,0);return}",1)
f+="""
// the postman : no face, only a shadow where two small lights look back
function dark(x,L,f,t){const g=x.createRadialGradient(50,46,8,50,46,62);g.addColorStop(0,'rgba(6,6,14,1)');g.addColorStop(1,'rgba(6,6,14,0)');x.fillStyle=g;x.fillRect(0,0,100,100);const fl=.90+.10*sin(t*3.1)+.05*sin(t*7.7),k=f.glow??1;for(const s of[-1,1]){const X=50+s*17+f.gx*6,Y=48-f.gy*5,up=cl(f.up,0,1.3),r=5.2*(.8+.2*up);const h=x.createRadialGradient(X,Y,0,X,Y,19);h.addColorStop(0,`rgba(255,196,110,${.62*fl*cl(up*1.4)*k})`);h.addColorStop(.35,`rgba(255,150,60,${.20*fl*cl(up*1.4)*k})`);h.addColorStop(1,'rgba(255,130,40,0)');x.fillStyle=h;x.fillRect(X-22,Y-22,44,44);x.fillStyle='#ffe9b8';x.save();x.translate(X,Y);x.rotate(s*f.bt*.42);x.beginPath();if(up<.06){x.fillRect(-r,-.5,2*r,1)}else{x.ellipse(0,0,r,r*1.22*min(1,up),0,0,7);x.fill()}if(f.lo>.05){x.globalCompositeOperation='source-atop';x.fillStyle='#07070f';x.beginPath();x.ellipse(0,r*(2.15-1.1*f.lo),r*1.7,r*1.3,0,0,7);x.fill()}x.restore();
 if(f.tear>.3)for(let q=0;q<2;q++){const p=((t*.34+q*.5+(s>0?.21:0))%1),y=Y+r+2+p*30,a=min(1,(f.tear-.3)*2)*(1-p*.4);const c=x.createRadialGradient(X,y,0,X,y,4.6);c.addColorStop(0,`rgba(255,236,190,${a})`);c.addColorStop(.35,`rgba(255,190,100,${.55*a})`);c.addColorStop(1,'rgba(255,160,60,0)');x.fillStyle=c;x.fillRect(X-5,y-5,10,10)}}}
"""
open('face.js','w').write(f)
