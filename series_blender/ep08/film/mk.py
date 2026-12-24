s=open('/home/claude/e7/fast7.js').read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,a[:80]
    s=s.replace(a,b)
r("const SUN=","export const SUN=")
i=s.index("vec3 nsk(vec3 d)");j=s.index("`;",i)
s=s[:i]+"""uniform vec3 sun;vec3 nsk(vec3 d){float h=max(d.y,0.);vec3 q=mix(vec3(.10,.25,.42),vec3(.030,.085,.24),smoothstep(0.,.30,h));return mix(q,vec3(.008,.020,.080),smoothstep(.2,.85,h));}
vec3 skyc(vec3 d){float h=max(d.y,0.);float sd=max(dot(normalize(d),sun),0.);vec3 q=mix(vec3(1.26,.47,.15),vec3(.92,.38,.32),smoothstep(0.,.14,h));q=mix(q,vec3(.34,.32,.58),smoothstep(.10,.34,h));q=mix(q,vec3(.085,.20,.42),smoothstep(.28,.85,h));q+=vec3(1.,.55,.20)*(.55*pow(sd,6.)+.9*pow(sd,60.)+12.*smoothstep(.99955,.99985,sd));q=mix(q,nsk(d),nt);
vec3 r=mix(vec3(1.35,.52,.22),vec3(.95,.33,.42),smoothstep(0.,.15,h));r=mix(r,vec3(.34,.30,.74),smoothstep(.12,.40,h));r=mix(r,vec3(.07,.17,.52),smoothstep(.34,.95,h));r+=vec3(1.,.66,.40)*(.55*pow(sd,6.)+1.2*pow(sd,90.)+14.*smoothstep(.99955,.99985,sd));return mix(q,r,rd);}"""+s[j:]
s=s.replace("varying vec3 c,wp,n;varying float g;uniform vec3 hz,sun,alc;","varying vec3 c,wp,n;varying float g;uniform vec3 hz,alc,fpc;")
s=s.replace("varying vec3 n,w;uniform vec3 sun;","varying vec3 n,w;")
s=s.replace("fp:{value:new T.Vector4(0,0,0,0)}","fp:{value:new T.Vector4(0,0,0,0)},fpc:{value:new T.Color(.12,1.1,1.5)},bul:{value:new T.Vector4(0,0,100,0)},tm:{value:0},cly:{value:-96},cla:{value:new T.Color()},clb:{value:new T.Color()},moon:{value:new T.Vector4(0,1,0,0)}")
# stars + moon only at night, no red sky
i=s.index("if(rd>.01){float f=0.,a=1.;");j=s.index("gl_FragColor=vec4(c,1.);}`}));sky.frustumCulled")
s=s[:i]+"{float m=dot(d,normalize(moon.xyz));c=mix(c,vec3(2.6,2.7,2.5)*(.86+.14*h1(floor(d*90.))),moon.w*smoothstep(.99935,.99950,m)*nt);c+=moon.w*nt*vec3(.30,.45,.60)*pow(max(m,0.),260.);}"+s[j:]
r("varying vec3 p;uniform sampler2D neb;uniform float rot;","varying vec3 p;uniform sampler2D neb;uniform float rot;uniform vec4 moon;")
r("c=mix(c,nsk(d)*.55+g,nt*(1.-rd)","c=mix(c,nsk(d)*.75+g*vec3(.55,.80,.95),nt*(1.-rd)")
# set shader : model matrix, dawn tint, coloured light
r("c=mix(c,c*vec3(1.22,.72,.74)+vec3(.13,.02,.07)*lm*1.2,rd);","c=mix(c,c*vec3(1.12,.90,.98)+vec3(.05,.02,.05)*lm,rd);")
r("vec4 w=vec4(position,1.);n=normal;","vec4 w=modelMatrix*vec4(position,1.);n=mat3(modelMatrix)*normal;")
r("vec3(1.6,.55,.12)*fp.w","fpc*fp.w")
r("vec3(.62,.60,.95)*(dot(c_,vec3(.4))+.10)*mix(2.0,1.5,nt)","vec3(.80,.90,1.02)*(dot(c_,vec3(.42))+.06)*mix(1.8,1.9,nt)")
# old sprite clouds, floor : gone
i=s.index("// ---- fluffy clouds");j=s.index("// ---- hero\n");s=s[:i]+s[j:]
r("sortC();","PRE.forEach(f=>f(t));");r("cmesh.visible=!CITY.hide&&!CITY.room;","");r("export function draw(","export const PRE=[];export function draw(")
s=s[:s.index("// haze floor far below")]
r("(!CITY.hide&&k!='ra'&&k!='rb')","(!CITY.hide&&k!='ra')")
# mood
i=s.index("const HZ=[");j=s.index("const FT={};const geo={};")
s=s[:i]+"""const HZ=[C('#e08a5c'),C('#24506c'),C('#d9807e')],dirv=(a,e)=>{a*=Math.PI/180;e*=Math.PI/180;return V(Math.cos(a)*Math.cos(e),Math.sin(a)*Math.cos(e),Math.sin(e))};export const LT={az:-150,el:14};
// n : 0 sunset 1 night, dawn : 1 pink morning
export function mood(n,o={}){U.nt.value=n;const rd=o.dawn??0;U.rd.value=rd;SUN.copy(dirv(o.az??LT.az,o.el??LT.el)).normalize();U.hz.value.lerpColors(HZ[0],HZ[1],n).lerp(HZ[2],rd);U.hd.value=lerp(.00052,.0010,n)*(o.fog??1);
U.cla.value.set('#6a4c78').lerp(C('#123049'),n).lerp(C('#5a4a92'),rd);U.clb.value.set('#ffbe7c').lerp(C('#5a94b0'),n).lerp(C('#ffc8ac'),rd).multiplyScalar(o.cl??1.15);
sun.color.set('#ffb070').lerp(C('#8fc4ee'),n).lerp(C('#ffb898'),rd);sun.intensity=lerp(lerp(5.0,1.5,n),4.2,rd)*(o.sun??1);hemi.color.set('#b0a8d8').lerp(C('#4c86b8'),n).lerp(C('#c0b0e8'),rd);hemi.groundColor.set('#b87a58').lerp(C('#1c3a52'),n).lerp(C('#c08a80'),rd);hemi.intensity=lerp(1.75,1.05,n)*(o.hemi??1);rim.intensity=(o.rim??lerp(95,90,n));cy.intensity=(o.cy??lerp(40,80,n));key.intensity=(o.key??lerp(48,34,n));rim.color.set(o.rimc??(n>.5?'#7ad0ff':'#ffb060'));cy.color.set(o.cyc??(n>.5?'#3a8ad0':'#7ab0e8'));key.color.set(o.keyc??(n>.5?'#ffd0a0':'#ffe2cc'));scene.environmentIntensity=lerp(.5,.20,n)*(o.env??1)}
"""+s[j:]
s=s.replace("a('#ffb060',-14,2,-4,7);a('#ff5aa0',14,4,-3,6);a('#4fe0e8',12,1,8,4);","a('#ffb060',-14,2,-4,7);a('#ffd8b0',14,4,-3,5);a('#6ac0e8',12,1,8,4);")
# god rays in the last pass
r("uniform float ex,sat,vig,bs,wh,bk,time;uniform vec3 tint;","uniform float ex,sat,vig,bs,wh,bk,time,gr;uniform vec3 tint,gc;uniform vec2 gs;")
r("c*=ex*tint;c=agx(c);","if(gr>.001){vec3 a=vec3(0.);vec2 q=u,dv=(gs-u)/22.;float w=1.,j=fract(52.98*fract(dot(gl_FragCoord.xy,vec2(.0671,.00584))));q+=dv*j;for(int i=0;i<22;i++){a+=texture2D(g,clamp(q,0.,1.)).rgb*w;w*=.93;q+=dv;}c+=a/22.*gr*gc;}c*=ex*tint;c=agx(c);")
r("tint:{value:new T.Color('#ffffff')}}","tint:{value:new T.Color('#ffffff')},gr:{value:0},gc:{value:new T.Color('#ffd8a8')},gs:{value:new T.Vector2(.5,.8)}}")
# clouds, snow
s+="""
// ---- the sea of clouds : a billowing sheet, sculpted by round puffs
export const CLG=`float ch(vec2 p){p=fract(p*vec2(.1031,.1130));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x*7.13);}
float puff(vec2 x){vec2 i=floor(x),f=fract(x);float m=0.;for(int a=-1;a<2;a++)for(int b=-1;b<2;b++){vec2 g=vec2(float(a),float(b));float r=.50+.42*ch(i+g+17.);vec2 o=g+vec2(ch(i+g),ch(i+g+7.7))-f;float d=dot(o,o)/(r*r);float v=sqrt(max(0.,1.-d))*r,hq_=max(.16-abs(m-v),0.)/.16;m=max(m,v)+hq_*hq_*.04;}return m;}
uniform float tm,cly;uniform vec4 bul;
float seaL(vec2 p){float t=tm*.9;vec2 q=p+vec2(t*1.6,t*.5);float h=puff(q/88.)*34.+puff(q/37.+3.)*13.*(1.);float r=length(p-bul.xy)/bul.z;h+=bul.w*exp(-r*r)+max(0.,bul.w)*.22*sin(r*7.-tm*2.2)*exp(-r*1.1)*smoothstep(.4,1.2,r);return h;}
float sea(vec2 p){float t=tm*.9;vec2 q=p+vec2(t*1.6,t*.5);float w=puff(q/88.),h=w*34.+puff(q/37.+3.)*13.+puff(q/15.+vec2(t*.02,9.))*5.2;float r=length(p-bul.xy)/bul.z;h+=bul.w*exp(-r*r);return h;}`;
{const g=new T.BufferGeometry(),p=[],ix=[],A=200,B=150;for(let j=0;j<=B;j++){const r=3*(Math.pow(1.0475,j)-1)/.0475*.9;for(let i=0;i<=A;i++){const a=i/A*Math.PI*2;p.push(r*Math.cos(a),0,r*Math.sin(a))}}for(let j=0;j<B;j++)for(let i=0;i<A;i++){const a=j*(A+1)+i,b=a+A+1;ix.push(a,a+1,b,a+1,b+1,b)}g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setIndex(ix);
const m=new T.ShaderMaterial({uniforms:U,side:2,vertexShader:CLG+`varying vec3 w;void main(){vec3 p=position+vec3(cameraPosition.x,0.,cameraPosition.z);float f=1.-smoothstep(900.,1900.,length(position.xz));p.y=cly+sea(p.xz)*mix(.45,1.,f);w=p;gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);}`,fragmentShader:skyF+CLG+`varying vec3 w;uniform vec3 hz,cla,clb,fpc;uniform vec4 fp;uniform float hd,dk;
float fine(vec2 p){float t=tm*.9;vec2 q=p+vec2(t*1.6,t*.5);return puff(q/6.3+vec2(4.,t*.05))*1.5+puff(q/2.7+vec2(t*.09,1.))*.42;}
void main(){vec3 v=cameraPosition-w;float D=length(v);v/=D;float e=max(.6,D*.004);float h0=sea(w.xz),hx=sea(w.xz+vec2(e,0.)),hz_=sea(w.xz+vec2(0.,e));float k=1.-smoothstep(60.,420.,D);vec2 fg=vec2(0.);if(k>.01){float a=fine(w.xz);fg=vec2(fine(w.xz+vec2(e,0.))-a,fine(w.xz+vec2(0.,e))-a)*k;}vec3 N=normalize(vec3(-(hx-h0)-fg.x,e,-(hz_-h0)-fg.y));
float hh_=clamp((h0-bul.w*exp(-dot(w.xz-bul.xy,w.xz-bul.xy)/(bul.z*bul.z)))/44.,0.,1.);float l=clamp(dot(N,sun)*.62+.40,0.,1.);l=l*l*(3.-2.*l);float ao=mix(.42,1.,smoothstep(.05,.75,hh_));vec3 c=mix(cla,clb,l*ao);c*=mix(.72,1.08,ao);
float bk_=pow(max(dot(-v,sun),0.),5.);c+=clb*bk_*.55*smoothstep(.3,.9,hh_);c+=clb*.12*pow(1.-max(dot(N,v),0.),3.);
if(fp.w>.001){vec3 L=fp.xyz-w;float d2=dot(L,L);c+=fpc*fp.w*(.35+.65*max(dot(N,normalize(L)),0.))*.55/(1.+d2*.0006);}c*=dk;
float f=1.-exp(-max(D-150.,0.)*hd*1.5);vec3 sk=skyc(normalize(vec3(-v.x,.02,-v.z)));sk=min(sk,hz*1.7+.12);c=mix(c,mix(hz,sk,.75)*.95*dk,f);gl_FragColor=vec4(c,1.);}`});m.uniforms=U;const o=new T.Mesh(g,m);o.frustumCulled=false;o.name='sea';scene.add(o);SET.sea=o}
// ---- snow
export const SNW=(()=>{const n=5200,g=new T.InstancedBufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute([-1,-1,0,1,-1,0,1,1,0,-1,1,0],3));g.setIndex([0,1,2,0,2,3]);const a=new Float32Array(n*4);let q=9;for(let i=0;i<n*4;i++){q=(q*16807)%2147483647;a[i]=q/2147483647}g.setAttribute('sd',new T.InstancedBufferAttribute(a,4));g.instanceCount=n;const u={tm:U.tm,box:{value:new T.Vector3(60,40,60)},wd:{value:new T.Vector3(1.5,-3.2,.6)},col:{value:new T.Color('#cfe6f4')},k:{value:1},of:{value:new T.Vector3()}};const m=new T.ShaderMaterial({transparent:true,depthWrite:false,uniforms:u,vertexShader:`attribute vec4 sd;uniform float tm;uniform vec3 box,wd,of;varying vec2 q;varying float al;void main(){q=position.xy;vec3 p=sd.xyz*box+wd*tm*(.7+.6*sd.w)+vec3(sin(tm*1.1+sd.w*40.),0.,cos(tm*.9+sd.x*40.))*.55;vec3 c=cameraPosition+of;p=mod(p-c+box*.5,box)-box*.5+c;vec4 w=viewMatrix*vec4(p,1.);float s=.030+.045*sd.w*sd.w;al=smoothstep(.4,2.2,-w.z)*(1.-smoothstep(box.x*.35,box.x*.5,length(p-c)));w.xy+=position.xy*s;gl_Position=projectionMatrix*w;}`,fragmentShader:'varying vec2 q;varying float al;uniform vec3 col;uniform float k;void main(){float r=dot(q,q);if(r>1.)discard;gl_FragColor=vec4(col,al*k*(1.-r*r));}'});const o=new T.Mesh(g,m);o.frustumCulled=false;o.renderOrder=7;o.visible=false;scene.add(o);return{o,u}})();
PRE.push(t=>{U.tm.value=t});
// where the sun or a lamp is on the screen, for the rays
export function rays(k,p,c='#ffd8a8'){G.gr.value=k;G.gc.value.set(c);G.gp=p}
PRE.push(()=>{if(G.gr.value>0){const p=G.gp?V(...G.gp):cam.position.clone().addScaledVector(SUN,900);p.project(cam);if(p.z>1||!isFinite(p.x))G.gr.value=0;else G.gs.value.set(p.x*.5+.5,p.y*.5+.5)}});
"""
open('eng.js','w').write(s)
s=open('eng.js').read()
r("this.mt={};if(j.v10)for(","this.mt={};if(o.canvas){}else if(j.v10)for(")
open('eng.js','w').write(s)

s=open('eng.js').read();r("h=.0018*n3q(o*46.);","h=.0007*n3q(o*46.);");open('eng.js','w').write(s)
s=open('eng.js').read();r("const skyF=`","export let SKYF;const skyF=`");r("export const U={hz:","SKYF=skyF;export const U={hz:");open('eng.js','w').write(s)

s=open('eng.js').read();r("g*vec3(.55,.80,.95)","mix(vec3(dot(g,vec3(.4)))*vec3(.30,.72,1.0),g,.18)");open('eng.js','w').write(s)

s=open('eng.js').read();r("sky.frustumCulled=false;scene.add(sky);","sky.frustumCulled=false;scene.add(sky);export const SKY=sky;scene.background=null;");open('eng.js','w').write(s)

s=open('eng.js').read()
r("export const W=1080,H=1920,","const PW=+(new URLSearchParams(location.search).get('w')||1080);export const W=PW,H=PW*16/9,")
s=s.replace("vec2(1080.,1920.)","vec2(textureSize(t,0))")
open('eng.js','w').write(s)

s=open('eng.js').read()
r("G.time.value=t;pass(fin,null)}","G.time.value=t;if(ACC.i==0)pass(fin,null);else{pass(fin,rF);avg.uniforms.o.value=1/(ACC.i+1);R.autoClear=false;pass(avg,null);R.autoClear=true}}")
r("const c0=cam.clone()","export const ACC={i:0};const rF=new T.WebGLRenderTarget(W,H,{depthBuffer:false}),avg=M('uniform sampler2D t;uniform float o;void main(){gl_FragColor=vec4(texture2D(t,u).rgb,o);}',{t:{value:rF.texture},o:{value:.5}});avg.transparent=true;const c0=cam.clone()")
open('eng.js','w').write(s)

s=open('eng.js').read();s=s.replace('float w=smoothstep(.55,.85,N.y+(a-.5)*.5)*sn;','float w=smoothstep(.55,.85,N.y+(wp.y>44.&&length(wp.xz)<14.?max(-.08,(a-.5)*.5):(a-.5)*.5))*sn;');open('eng.js','w').write(s)

s=open('eng.js').read();s=s.replace('mlt:{value:new T.Vector4()}','mlt:{value:new T.Vector4(0,0,0,0)}');open('eng.js','w').write(s)
