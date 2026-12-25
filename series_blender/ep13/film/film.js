// timeline, light, actors, camera
import*as W from'./world13.js';export*from'./world13.js';import{Hero,gait,nz}from'./hero.js';import{heroes}from'./cast13.js';import*as MC from'./moc.js';export{gait,nz,MC};
const{V,U,G,CK,CT,mood,draw,sun,rim,cy,key,SNW,CITY,SET,PUF,PRP,newShot,ss,lerp,cl,rnd,GL,T,hemi,House,Knock,BOWL,CUP,STEP,CHUNK,PLNK,noFire}=W;const{sin,cos,PI,abs,min,max,floor,hypot,atan2,sqrt}=Math;
export const M=MC.M,play=MC.play;
await MC.need('22_12 01_09 02_04 02_06 09_01 13_10 13_14 13_26 13_39 16_01 16_03 16_08 18_05 19_05 22_02 22_03 23_02 23_03 28_11 28_14 28_19 49_02 54_10 56_02 75_20 76_11 77_01 77_09 77_29 79_68 79_69 79_70 79_72 79_73 81_05 81_06 81_07 81_08 82_02 82_05 82_06 82_10 85_07 90_16 90_17 90_18 91_18 91_32 91_59 104_13 104_41 104_53 111_03 111_21 111_36 111_37 113_15 118_01 120_08 120_22 127_05 127_19 127_23 127_25 133_01 134_01 137_08 137_12 139_09 139_29 141_16 142_16 143_04 143_34 143_41 91_25 74_01 88_02 90_28 143_18 80_30 139_10 13_04 22_04 104_03 102_05'.split(' ').filter(n=>n!='102_05'));
export const H=await heroes();export const ALL=Object.values(H);export const HO=new House(0),HA=new House(1),HB=new House(2),WH=[1,2,0,1,2,0,1].map(v=>new House(v)),K=new Knock();export const HOU=[HO,HA,HB,...WH];
const LN=await(await fetch('lines.json')).json();
export const S=[];let AT=0;export const cues={say:[],fx:[]};
export const s=(n,d,o)=>{const e={n,d,a:AT,...o};for(const[i,q]of o.say??[])cues.say.push([i,+(AT+q).toFixed(3)]);for(const[i,q,g=1,x]of o.fx??[])cues.fx.push([i,+(AT+q).toFixed(3),g,x]);if(o.wo)cues.fx.push(['whip',+(AT+d-.24).toFixed(3),.9]);S.push(e);AT=+(AT+d).toFixed(4);return e};
export const total=()=>AT;let NOW=0;
export const lips=who=>t=>{const T0=NOW.a+t;for(const[i,a]of cues.say){if(i[0]!=who)continue;const L=LN[i],x=T0-a;if(x<0||x>L.d)continue;const k=x*48,e=L.e[floor(k)]??0,e2=L.e[floor(k)+1]??0;return{op:cl(lerp(e,e2,k%1)**.8*.9),wd:1,rd:.2}}return null};
export const talk=(who,t)=>lips(who)(t)?.op??0;
export const lit=(p,w=6,far=90,o={})=>{const c=V(...p),q=sun.shadow.camera;Object.assign(q,{left:-w,right:w,top:w*1.3,bottom:-w,far:far*2,near:1});q.updateProjectionMatrix();sun.target.position.copy(c);sun.position.copy(c).addScaledVector(W.SUN,far);sun.target.updateMatrixWorld();sun.shadow.normalBias=.03*max(1,w/8);const r=o.rim??[4,5,3],y=o.cy??[-5,4,2],k=o.key??[-3.5,-7,3];rim.position.copy(V(p[0]+r[0],p[1]+r[1],p[2]+r[2]));cy.position.copy(V(p[0]+y[0],p[1]+y[1],p[2]+y[2]));key.position.copy(V(p[0]+k[0],p[1]+k[1],p[2]+k[2]))};
export const dist=(a,b)=>hypot(a[0]-b[0],a[1]-b[1],a[2]-b[2]);
const hand=(t,a=1)=>[a*.05*nz(t*.8,61)+a*.02*nz(t*2.3,64),a*.05*nz(t*.7,62),a*.045*nz(t*.9,63)+a*.02*nz(t*2.6,65)];
export const shake=(t,a)=>[a*nz(t*13,71),a*.6*nz(t*11,72),a*nz(t*14,73)];
export const add=(a,b)=>a.map((v,i)=>v+b[i]),mix=(a,b,k)=>a.map((v,i)=>lerp(v,b[i],k));
export const curve=(P,k)=>{const c=new T.CatmullRomCurve3(P.map(p=>new T.Vector3(...p)),false,'centripetal'),q=c.getPointAt(cl(k));return[q.x,q.y,q.z]};
export const eio=(x,p=2)=>x<.5?.5*(2*x)**p:1-.5*(2-2*x)**p,eo=(x,p=3)=>1-(1-cl(x))**p,ei=(x,p=3)=>cl(x)**p,bump=(q,t0,d=.3)=>{const x=(q-t0)/d;return x<0||x>1?0:sin(PI*x**.5)},ring=(q,t0,f=3,z=5)=>q<t0?0:sin((q-t0)*f*2*PI)*Math.exp(-(q-t0)*z);
export const w2=v=>[v.x,-v.z,v.y],yawTo=(dx,dy)=>atan2(dx,-dy);
// ---- light
export const night=(o={})=>{mood(1,{az:-122,el:46,rim:70,cy:34,key:52,rimc:'#8ad0ff',cyc:'#ffa050',keyc:'#ffc890',hemi:.95,sun:1.05,env:.85,fog:.9,...o});const f=1+.02*nz(CK.value*7,5);U.lo.value=(o.lo??1)*f;U.moon.value.set(...(o.moon??[-.12,.62,-.78]),1);G.ex.value=o.ex??1.5;SNW.o.visible=o.snow!==0;SNW.u.k.value=o.snow??.9;hemi.groundColor.set('#6a4a34').lerp(new T.Color('#1c2a4a'),1-(o.lo??1));U.fp.value.set(0,0,0,1)};
export const dawn=(o={})=>{mood(.35,{az:-60,el:16,dawn:1,rim:80,cy:40,key:36,fog:.7,...o});U.lo.value=.25;U.moon.value.set(-.12,.62,-.78,0);G.ex.value=o.ex??1.25;SNW.o.visible=false};
export const room=(o={})=>{mood(1,{az:-20,el:38,rim:90,cy:60,key:105,rimc:'#ffb070',cyc:'#8ad0e8',keyc:'#ffe8cc',hemi:1.35,sun:.25,env:.7,...o});U.lo.value=o.lo??1;CITY.room='ra';SNW.o.visible=!!o.snow;G.ex.value=o.ex??1.5;hemi.groundColor.set('#6a4a3a');U.moon.value.w=0;U.br.value.set(o.br??0,o.bump??0,...(o.bp??[500,0]));U.wet.value=o.wet??0;U.fg.value=o.fg??0;
 W.LAMP.at([499,1.2+(o.lsw??0)*.3,8.6+(o.br??0)*1.7],[(o.lsw??0)*.2,(o.lsw??0)*.35,0]);W.LAMP.b.visible=(o.lo??1)>.3;STEP.set(k=>[490.0+(o.st?.8*sin(k*.9-o.st*5):0),-.6+k*1.02,.55+k*.78+(o.st?.35*sin(k*1.1-o.st*6):0),1,0,0,o.st?.25*sin(k*.9-o.st*5):0],11);
 if(!o.noleaf)W.LEAF.at([497.95,-9.85,0],[0,0,-(o.leaf??0)*1.6+(o.rat?.02*nz(CK.value*30,3)*o.rat:0)]);const c=o.shut??0;[[491.4,0],[495.0,PI],[505.0,0],[508.6,PI]].forEach(([x,r],i)=>W.SHUT[i].at([x,-9.9,6.8],[0,0,r+(i%2?1:-1)*(1-c)*1.9]));
 W.pics(o.br??0);if(o.dish!==0){const J=k=>max(0,(o.jump??0))*(.5+.8*rnd(k,3)),TX=499,TY=1.2;BOWL.set(k=>[TX-2.8+k*1.4,TY+(k%2?.95:-.95),3.68+J(k),1,.5*J(k)*(rnd(k)-.5),.5*J(k)*(rnd(k,1)-.5),0,['#e8dcc4','#c8605a','#5a9a9a'][k%3]],5);CUP.set(k=>[TX-2.2+k*1.5,TY+(k%2?-.8:.9),3.68+J(k+9)*1.3,1,.6*J(k+4),0,k,['#e0a83a','#e8dcc4','#5a7ab0'][k%3]],4)}};
// ---- grandmother, asleep in her rocking chair, whatever happens
const SIT=play(['113_15',3.35,9,{v:.03}],{at:[0,0,0],sc:.88});
export const gran=(p,yaw,a,t,o={})=>{W.ROCK.at(p,[a,o.roll??0,yaw],.62);const f=SIT(t),y=MC.yaw0('113_15',3.35);const m={...f,p:[0,0,f.p[2]]};const sn=.5+.5*sin(t*2.6);F2(H.nan,'nan',q=>({mc:m,x:p[0]+sin(yaw)*.02,y:p[1],z:p[2],ry:yaw,tip:a,dz:0,hd:[.38+.05*sn,.12,.18],f:{up:0,op:.10+.30*sn**2,rd:.8,sm:.1,...(o.f??{})},L:{b:[-.75,-1.25,3.35],k:.85},R:{b:[.75,-1.25,3.25],k:.85},noblink:1,...(o.p??{})}),t)};
// ---- snow, chunks, planks, dust
export const burst=(p,q,o={})=>{if(q<0||q>(o.T??1.6)){return}const n=o.n??50,v=o.v??7;CHUNK.set(i=>{const a=rnd(i,1)*6.283,u=(.4+.6*rnd(i,2)),up=(o.up??1)*(3+7*rnd(i,3)),x=p[0]+cos(a)*u*v*q*(o.sx??1)+(o.dx??0)*q*u,y=p[1]+sin(a)*u*v*q*(o.sy??1)+(o.dy??0)*q*u;let z=p[2]+up*q-12*q*q;const s=(o.s??.32)*(.3+rnd(i,4)*.9);if(z<(o.fl??0)+s*.3)z=(o.fl??0)+s*.2;return[x,y,z,s*(q>(o.T??1.6)-.3?((o.T??1.6)-q)/.3:1),i+q*5*(z>.3),i*2+q*4*(z>.3),i]},n);PUF.set(26,i=>{const a=rnd(i,5)*6.283,u=.3+.7*rnd(i,6),k=eo(q/(o.T??1.6));return[p[0]+cos(a)*u*v*.75*k*(o.sx??1)+(o.dx??0)*q*.6,p[1]+sin(a)*u*v*.75*k*(o.sy??1)+(o.dy??0)*q*.6,p[2]+.4+1.6*k*rnd(i,7),(o.ps??1.2)*(.6+1.3*k),.42*(1-q/(o.T??1.6))*(o.pa??1),a+q]},new T.Color('#dcecff'),new T.Color('#5a7a98'))};
export const steam=(L,t,c='#ffe0d0',c2='#a86a58')=>PUF.set(L.length*9,k=>{const[p,r,h,a]=L[floor(k/9)],i=k%9,q=((t*.55+i/9+rnd(k)*.3)%1);return[p[0]+r*(rnd(k,1)-.5)*2+.3*sin(t*1.5+k),p[1]+r*(rnd(k,2)-.5)*2,p[2]+h*q,.35+.8*q,a*sin(PI*q),k+t*.3]},new T.Color(c),new T.Color(c2));
export const smoke=(L,t)=>PUF.set(L.length*8,k=>{const[p,h=9,a=.3,s=1]=L[floor(k/8)],i=k%8,q=((t*.22+i/8)%1);return[p[0]+3*q*s+.4*sin(q*7+k),p[1]+.6*sin(q*5+k*2),p[2]+h*q,(.5+2.1*q)*s,a*sin(PI*q**.6),k+t*.2]},new T.Color('#cfe0f0'),new T.Color('#4a6080'));
export const base=()=>{for(const h of ALL){h.show(false);h.p.h.visible=true}for(const h of HOU)h.show(false);K.show(false);for(const p of PRP)p.hide();W.WARD.open(0);for(const m of[BOWL,CUP,STEP,CHUNK,PLNK])m.w.visible=false;noFire();PUF.o.visible=false;for(const g of GL)g.visible=false;CITY.room='';CITY.hide=0;CITY.no=null;CITY.nolan=0;SET.sea.visible=false;W.SKY.visible=true;U.dk.value=1;Object.assign(G.tint.value,new T.Color('#fff'));G.sat.value=1.04;G.vig.value=.30;G.bs.value=.30;G.wh.value=0;G.bk.value=0;G.gr.value=0;G.gp=null;U.al.value.w=0;U.al2.value.w=0;U.sq4.value.w=0;U.wet.value=0;U.fg.value=0;U.br.value.set(0,0,500,0)};
export const F2=(h,k,P,t,o={})=>{h.show(true);h.run(NOW.n+k,P,t,0,o);return h};
export const KN=(P,t,o)=>K.run(NOW.n,P,t,o);
// the creature with its head at a given place
export const KH=(f,o,tgt,W_=[1,1,1])=>{K.pose(f,o);const h=K.hw();f.p=[f.p[0]+(tgt[0]-h[0])*W_[0],f.p[1]+(tgt[1]-h[1])*W_[1],f.p[2]];f.gz=(f.gz??0)+(tgt[2]-h[2])*W_[2];return[f,o]};
// the three houses of the square, at rest
export const row=(o={},a={},b={})=>{if(o)HO.set({x:0,y:46,yaw:0,...o});if(a)HA.set({x:-17.5,y:43.5,yaw:.36,...a});if(b)HB.set({x:18,y:43,yaw:-.36,...b})};
export function renderAt(t){let e=S[0];for(const q of S)if(t>=q.a-1e-6)e=q;NOW=e;const n=window.FAST?1:e.sub??1;for(let i=0;i<n;i++){W.ACC.i=i;one(max(e.a,t+(i-(n-1)/2)/96),e,n)}}
function one(t,e,n){const u0=t-e.a,u=cl(u0/e.d);CK.value=t;CT.value=t;newShot(S.indexOf(e));base();
 const camf=x=>{const q=x-e.a,c={lens:35,...e.cam(q,cl(q/e.d))},h=c.hand??1,sc=c.hs??1,o=hand(x,h*sc);{const wh=(e.wo?e.wo*cl((q-(e.d-.15))/.15)**2.4:0)+(e.wi?e.wi*(1-cl(q/.20))**2.6:0);if(wh){const dx=c.q[0]-c.p[0],dy=c.q[1]-c.p[1],C=cos(wh),Z=sin(wh);c.q=[c.p[0]+dx*C-dy*Z,c.p[1]+dx*Z+dy*C,c.q[2]];c.foc=c.f?dist(c.p,c.f):c.foc;c.mb=.9}}if(c.shk){const z=shake(x,c.shk);for(let i=0;i<3;i++)o[i]+=z[i]}c.p=add(c.p,o);c.q=add(c.q,o.map((v,i)=>v*.4+(i?0:.02*h*nz(x*.9,77))));c.foc=c.f?dist(c.p,c.f):c.foc??dist(c.p,c.q);return c};
 const c=camf(t);W.eye.p=c.p;e.set(u0,u,c);
 {const C=U.cr.value;let k=0;for(const h of ALL)if(h.g.visible&&k<14&&h.pos){const m=h.q_?.raw?.m;C[k++].set(h.pos[0],h.pos[2],-h.pos[1],(m&&m.p[2]<.6?1.9:1.35)*h.sc)}while(k<14)C[k++].set(0,-999,0,1)}
 draw(camf,t,1/30*(e.sh??.62)*1.8/n)}
import{drawFace}from'./face.js';export const redraw=(h,t)=>{drawFace(h.cx2,h.FN,h.look,h.F,t);h.ft.needsUpdate=true};
