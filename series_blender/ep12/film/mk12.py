# eng.js of ep13 -> under water : sway, caustics, watery sky, warm day
import re
s=open('/home/claude/kx7-studio/series_blender/ep13/film/eng.js').read()
def sub(a,b,n=1):
    global s
    assert a in s,a[:90];s=s.replace(a,b,n)
CAU='''float cnet(vec2 q){vec2 p=mod(q*6.2831853,6.2831853)-250.;vec2 i=p;float c=1.;for(int n=0;n<4;n++){float t=tm*.55*(1.-(3.5/float(n+1)));i=p+vec2(cos(t-i.x)+sin(t+i.y),sin(t-i.y)+cos(t+i.x));c+=1./length(vec2(p.x/(sin(i.x+t)/.005),p.y/(cos(i.y+t)/.005)));}c/=4.;c=1.17-pow(c,1.4);return pow(abs(c),8.);}'''
sub("export let SKYF;const skyF=`uniform float nt,rd;","export let SKYF;export const CAU=`"+CAU+"`;const skyF=`uniform float nt,rd;")
sub("pf:{value:0},","pf:{value:0},cau:{value:0},uw:{value:0},uwd:{value:0},hul:{value:new T.Vector4(0,0,1,0)},dyt:{value:new T.Color(1.15,1.12,1.05)},")
sub("uniform float nt,rd,lo;uniform vec4 br;","uniform float nt,rd,lo,tm;uniform vec4 br;uniform vec3 dyt;")
sub("c=mix(bk*vec3(1.35,1.55,1.85),bn*1.75,L_);","c=mix(bk*dyt,bn*1.75,L_);")
sub("c*=mix(vec3(1.2),vec3(1.25,1.12,1.02),L_);","")
sub("wp=w.xyz;gl_Position","""if(gl>.45&&gl<.49&&w.x<350.){float r=length(w.xz);float gh=11.*smoothstep(58.,70.,r)+13.*smoothstep(84.,100.,r)+20.*smoothstep(125.,215.,r);float h=max(0.,w.y-gh);float am=.17*pow(h,.85),ph=tm*1.15+w.x*.10+w.z*.08+h*.09;w.x+=am*sin(ph)+am*.35*sin(ph*2.3+1.);w.z+=am*.6*cos(ph*.83);}
wp=w.xyz;gl_Position""")
# kelp instead of ice
i=s.index("if(ice>.5){float T1");j=s.index("else if(wd_>.5||bk_>.5");s=s[:i]+"if(ice>.5){float T2=v3(wp*vec3(1.1,.5,1.1));q=c*(.80+.45*T2);q+=c*vec3(.9,1.15,.7)*.55*pow(max(dot(-v,sun),0.),2.);}\n"+s[j:]
sub("gd=abs(wp.y)<.5&&N.y>.7&&length(wp.xz)<66.;","")
sub("*vec3(.95,.98,1.06);",";{float rp=.5+.5*sin(wp.x*.9+3.*v3(wp*.11)*6.+wp.z*.35);q*=1.+.16*(rp-.5)*smoothstep(58.,72.,length(wp.xz))*nr;}")
sub("float sp_=step(.9935,hh(floor(sp*30.)))*nr;q+=sp_*dot(c,vec3(.55));q+=vec3(.010,.022,.045)*(.6+.4*N.y);","")
sub("uniform vec4 fp,sq4;","uniform float cau;uniform vec4 fp,sq4;"+CAU)
sub("float f=rm?0.:1.-exp(-max(D-45.,0.)*hd);q=mix(q,hz*.95,f*.75);","if(cau>.001&&wp.x<350.){float cn=cnet((wp.xz+wp.y*vec2(.35,.22))*.028)*(.25+.75*max(N.y,0.));q+=(c*1.5+.03)*vec3(.55,1.05,1.)*cn*cau*2.2;}float f=rm?0.:1.-exp(-max(D-45.,0.)*hd);q=mix(q,hz*.95,f*.85);")
# sky
sub("uniform vec4 moon;float h1(vec3 p)","uniform vec4 moon,hul;uniform float uw,uwd,tm;"+CAU+"float h1(vec3 p)")
sub("gl_FragColor=vec4(c,1.);}`}));sky.frustumCulled","""if(uw>.01){float h=max(d.y,0.);vec3 n0=mix(vec3(.050,.175,.215),vec3(.018,.085,.165),smoothstep(0.,.35,h));n0=mix(n0,vec3(.030,.120,.210),smoothstep(.5,1.,h));vec3 d0=mix(vec3(.95,.92,.62),vec3(.42,.80,.70),smoothstep(0.,.30,h));d0=mix(d0,vec3(.62,1.,.92),smoothstep(.35,1.,h));vec3 q=mix(n0,d0,uwd);vec2 p=d.xz/(h+.28);float ne=cnet(p*.33)+.6*cnet(p*.75+3.);q+=mix(vec3(.10,.34,.38),vec3(1.1,1.1,.85),uwd)*ne*smoothstep(.12,.75,h);vec3 M=normalize(moon.xyz);float m=dot(normalize(d+.007*vec3(sin(d.z*23.+tm*1.7)+sin(d.x*41.-tm),0.,cos(d.x*19.+tm*1.3)+sin(d.z*37.+tm*1.9))),M);q+=mix(vec3(.55,.95,.95),vec3(1.8,1.6,1.),uwd)*(smoothstep(.9915,.9965,m)*.8+.30*pow(max(m,0.),30.));if(hul.w>.001&&d.y>.05){vec2 b=d.xz/d.y+.012*vec2(sin(d.z*30.+tm*2.),cos(d.x*26.+tm*1.7));b=(b-hul.xy)/hul.z;float yy=b.y/1.;float wd=.40*pow(max(1.-abs(yy)*abs(yy)*abs(yy),0.),.6);float a=smoothstep(.05,-.05,abs(b.x)-wd)*step(abs(yy),1.);float oar=smoothstep(.035,.0,abs(b.y+.12-.35*abs(b.x)))*step(.36,abs(b.x))*step(abs(b.x),1.05);a=max(a,oar);q=mix(q,vec3(.006,.030,.045),a*hul.w);q+=vec3(.5,.9,.85)*hul.w*.35*smoothstep(.09,.0,abs(abs(b.x)-wd-.03))*step(abs(yy),1.);}if(uwd<.5){vec3 e=normalize(d+.010*vec3(sin(d.y*30.+tm),0.,cos(d.x*30.+tm*1.2)));q+=star(e,60.,.975)*.55;}c=mix(c,q,uw);}gl_FragColor=vec4(c,1.);}`}));sky.frustumCulled""")
# caustics on people and things
sub("const hm=new T.MeshStandardMaterial({vertexColors:true,roughness:.8});hm.onBeforeCompile=s=>{","const hm=new T.MeshStandardMaterial({vertexColors:true,roughness:.8});hm.onBeforeCompile=s=>{s.uniforms.cau=U.cau;s.uniforms.tm=U.tm;s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\\nvarying vec3 vWP;').replace('#include <project_vertex>','#include <project_vertex>\\nvWP=(modelMatrix*vec4(transformed,1.)).xyz;');s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\\nvarying vec3 vWP;uniform float cau,tm;'+CAU).replace('#include <opaque_fragment>','if(cau>.001){vec3 wn=normalize((vec4(normal,0.)*viewMatrix).xyz);outgoingLight+=diffuseColor.rgb*vec3(.55,1.05,1.)*cnet((vWP.xz+vWP.y*vec2(.35,.22))*.028)*cau*(.18+.82*max(wn.y,0.))*1.1;}\\n#include <opaque_fragment>');")
sub("HZ=[C('#e08a5c'),C('#22365e'),C('#d9807e')]","HZ=[C('#e08a5c'),C('#1c5058'),C('#b8d8a0')]")
sub(".replace('#include <roughnessmap_fragment>'",".replace('#include <metalnessmap_fragment>','float metalnessFactor=(vR>.24&&vR<.28)?.72:0.;').replace('#include <roughnessmap_fragment>'")
open('eng.js','w').write(s)
