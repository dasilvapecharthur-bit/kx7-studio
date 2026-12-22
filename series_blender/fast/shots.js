import{T,loadSet,Actor,act,draw,heroLight,ss,lerp,back,cl,G,U,V,cam}from'./fast.js';
await loadSet();const A=await new Actor().load('astro',['calm','blink','happy','smile','side','wide','angry','open','shout','o','teeth'],1);const{sin,cos,PI,exp}=Math;
export const D=9.0;const N={al:[-.10,.14,-.35],ar:[-.10,.14,-.35],h:[0,0,0],b:[0,0,0],ll:.05,lr:-.05,dz:0,sq:1};
const v3=(a,b,k)=>a.map((x,i)=>lerp(x,b[i],k));
// siren : horn centre and axis in Blender coordinates (post at 2.9,-3.2 rot -.25 ; right horn .75)
const ry=-.25,loc=(x,y,z)=>[2.9+x*cos(ry)-y*sin(ry),-3.2+x*sin(ry)+y*cos(ry),z];const H0=loc(.25,-.1,7.1),a_=.75+ry,Hd=[sin(a_),-cos(a_),0],ad=(p,q,k)=>p.map((x,i)=>x+q[i]*k);const T0=[3,105,96];
const K=[[0,{...N,h:[.05,0,-.15]},'calm'],[1.25,{...N,h:[.02,0,-.05]},'blink',.08],[1.36,N,'smile',.12],
 [1.92,{...N,h:[.03,0,.10],sq:.97},'blink',.10],[2.02,{...N,h:[-.04,.04,.72],b:[0,0,.12]},'side',.20],
 [2.42,{...N,al:[-.35,.5,-1.0],ar:[-1.35,.35,-1.55],h:[-.16,.02,.66],b:[-.12,0,.18],sq:1.04,ll:.16,lr:-.10},'shout',.24]];
const run=(t,sp=13)=>{const q=t*sp,s=sin(q);return{al:[-s*1.05-.1,.10,-1.25],ar:[s*1.05-.1,.10,-1.25],ll:s*1.0,lr:-s*1.0,h:[-.10+.05*cos(2*q),0,-.05*s],b:[.24+.04*cos(2*q),0,.12*s],dz:.16*Math.abs(cos(q)),sq:1+.03*cos(2*q)}};
const SH=[
 // 1 dive from the clouds, land on his face, overshoot
 [0,t=>{const f=Math.min(1,t/1.30),u=1-(1-f)**2.7,o=t>1.3?.22*exp(-(t-1.3)*9)*sin((t-1.3)*26):0;return{p:[lerp(17,-.75,ss(u)),lerp(-88,-10.4,u)-o,lerp(42,5.0,u**.88)+o*.4],q:[lerp(0,-.55,u),lerp(20,-2.6,u),lerp(20,4.55,u)],lens:lerp(20,36,ss(u,.4,1)),foc:lerp(80,7.7,u),ap:lerp(.3,1,u),roll:.20*sin(u*PI),mb:.8}}],
 // 2 whip to the siren, into the horn
 [2.80,t=>{const w=cl(t/.52),a=ss(w,0,.45),b=cl((w-.42)/.58)**1.8,P0=[-.75,-10.4,5.0],P1=ad(H0,Hd,4.6),P2=ad(H0,Hd,-1.0),p=w<.42?v3(P0,P1,a):v3(v3(P0,P1,a),P2,b);return{p,q:v3([-.5,-2.6,4.6],ad(H0,Hd,-3),a),lens:lerp(36,24,a),foc:4,ap:.6,roll:-.55*sin(a*PI),mb:1}}],
 // 3 out of the great siren, on top of the tower
 [3.32,t=>{const u=1-(1-cl(t/1.5))**2.6;return{p:[T0[0]-9*u*u,T0[1]+1.5-15*u,T0[2]+9*u**3],q:[T0[0]-9*u*u-.4*u,T0[1]-15*u-8,T0[2]+9*u**3-1-6.2*ss(u,.2,1)],lens:21,foc:80,ap:.3,roll:.14*(1-u),mb:.9}}],
 // 4 free fall between the containers
 [4.72,t=>{const u=cl(t/.95)**2.1;return{p:[lerp(-2,-3.2,u),lerp(44,21,u),lerp(62,1.0,u)],q:[lerp(0,.4,u),lerp(20,-6,u),lerp(0,5.2,ss(u,.45,1))],lens:20,foc:26,ap:.5,roll:lerp(1.1,0,ss(u)),mb:1}}],
 // 5 he runs towards us, very low camera, then he jumps over it
 [5.67,t=>({p:[-3.2+.9*t+.05*sin(t*40)*exp(-t*3),21+.3*t,.9+.06*sin(t*31)],q:[-.2,4+2*t,4.1],lens:27,foc:lerp(20,6,cl(t/1.3)),ap:.9,mb:.7,roll:.05})],
 // 6 close, skid, look up
 [6.62,t=>{const o=.3*exp(-t*8)*sin(t*24);return{p:[1.6-.35*t,7.4+.15*t,5.6+o*.3],q:[-.35,14.2,4.75+o*.2],lens:44+3*t,foc:7.0,ap:1.15,mb:.6,roll:-.04}}],
 // 7 what he sees : straight up the street, sky darkens
 [7.85,t=>({p:[0,14-1*t,3+1.5*t],q:[0,24,30],lens:19,foc:40,ap:.3,mb:.7,roll:.12*t})]];
export function renderAt(t){let i=SH.length-1;while(i&&SH[i][0]>t+1e-6)i--;const s0=SH[i][0],l=t-s0;let pf;
 if(i<3){A.at(-.4,-2.6,0,.10);pf=act(t,K)}else if(i<5){const y=Math.max(9,-16+ (t-4.72)*0);A.at(-.4,1+(t-5.2)*13.5,0,PI);pf=[run(t),'open']}
 else if(i==5){A.at(-.4,14.2,0,.22);pf=act(l,[[0,{...N,al:[-.6,.9,-.6],ar:[-.5,.9,-.7],b:[.25,0,.1],h:[-.2,0,.1],ll:.5,lr:-.4,sq:.93},'teeth'],[.10,{...N,al:[-.2,.35,-.7],ar:[-.2,.35,-.7],b:[.06,0,.04],h:[-.05,0,.02]},'wide',.25],[.55,{...N,al:[-.15,.25,-.6],ar:[-.15,.25,-.6],h:[-.42,0,.05],b:[-.10,0,0],sq:1.02},'o',.30]])}
 else{A.at(0,-60,0,0);pf=[N,'calm']}
 A.pose(pf[0]).ex(pf[1]);heroLight(A);const on=t>1.85&&Math.floor((t-1.85)*4.5)%2==0;U.al.value.set(...V(2.6,-4.4,8.4).toArray(),on?7:0);
 G.bk.value=0;G.wh.value=0;G.sat.value=1;if(i==1)G.bk.value=ss(l,.44,.51);if(i==2)G.bk.value=1-ss(l,.02,.12);draw(q=>SH[i][1](Math.max(0,q-s0)),t)}
