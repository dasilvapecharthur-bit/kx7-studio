// timeline, light, actors, camera
import*as W from'./world12.js';export*from'./world12.js';import{Hero,gait,nz}from'./hero.js';import{heroes,GS}from'./cast12.js';import*as MC from'./moc.js';export{gait,nz,MC};
const{V,U,G,CK,CT,mood,draw,sun,rim,cy,key,SNW,CITY,SET,PUF,PRP,newShot,ss,lerp,cl,rnd,GL,T,hemi,L_,string,field,SL,OCE,BOAT,TACK,HR,HL,HG,GEYE,SHA,CONF}=W;const{sin,cos,PI,abs,min,max,floor,hypot,atan2,sqrt}=Math;
export const M=MC.M,play=MC.play;
await MC.need((await(await fetch('clips.txt')).text()).split(/\s+/).filter(Boolean));
export const H=await heroes();export const ALL=Object.values(H);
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
const under=(o,day)=>{U.uw.value=1;U.uwd.value=day;U.cau.value=o.cau??(day?1.0:.55);U.moon.value.set(...(o.moon??[.10,.72,-.55]),0);SNW.o.visible=false;U.hz.value.set(o.hz??(day?'#a8d0a0':'#1a4e58'));U.hd.value=(o.fog??(day?.0042:.0052));U.fp.value.set(0,0,0,1);G.ex.value=o.ex??(day?1.15:1.5)};
export const night=(o={})=>{mood(1,{az:-122,el:52,rim:75,cy:34,key:56,rimc:'#7af0e0',cyc:'#ff9a5a',keyc:'#ffd8a8',hemi:1.15,sun:1.15,env:.85,...o});sun.color.set('#9af0e4');hemi.color.set('#5ab8b8');hemi.groundColor.set('#5a4a34');U.lo.value=(o.lo??1)*(1+.02*nz(CK.value*7,5));under(o,0);if(o.shaft!==0)SHA.set(o.shaft??1,o.sc??[0,40])};
export const day=(o={})=>{mood(0,{az:-130,el:44,rim:60,cy:30,key:46,rimc:'#fff0b0',cyc:'#8ae0c0',keyc:'#fff0d0',hemi:1.25,sun:.85,env:.9,...o});sun.color.set('#ffe8b0');hemi.color.set('#c8f0d8');hemi.groundColor.set('#a8a060');U.lo.value=o.lo??0;under(o,1);SHA.set(o.shaft??1.6,[0,40],95,'#ffe8a0')};
// above : sunset on a sea
export const above=(o={})=>{CITY.hide=1;W.POND.o.visible=false;mood(0,{az:o.az??58,el:o.el??13,rim:0,cy:0,key:0,hemi:o.hemi??1.45,sun:o.sun??1.25,env:1.15,...o});U.uw.value=0;U.cau.value=0;U.hz.value.set('#e8a070');G.ex.value=o.ex??1.12;SNW.o.visible=false;OCE.o.visible=o.sea!==0;U.moon.value.w=0;U.lo.value=0;U.fp.value.set(0,0,0,0)};
// lights for giants : p in the world, k intensity
export const gl=(L,p,c,k=1)=>{L.position.copy(V(...p));L.color.set(c);L.intensity=k*10000};
export const glit=(p,w=120,far=500)=>{lit(p,w,far);rim.intensity=cy.intensity=key.intensity=0};
// ---- the boat rocks ; places inside it
export const BP=[0,0];export const rock=t=>({z:SL+W.seaH(BP[0],BP[1],t)*.45-4,r:[.018*sin(t*.8),.030*sin(t*.62+1),0]});
export const boat=(t,o={})=>{const r=rock(t);BOAT.at([BP[0],BP[1],r.z],r.r);OCE.m.uniforms.bt.value.set(BP[0],BP[1],0,1);if(o.tack!==0){const p=BOAT.pt([-1.15,-1.2,-.2]);TACK.at(p,[r.r[0],r.r[1],.35],GS*.55);const L=[['clock2',-1.36,-.1],['mbox2',-.7,.3],['cake2',-.02,-.2],['bike',.66,.3]];L.forEach(([k,x,y],i)=>{const q=TACK.pt([x,y,1.0]);W.L_[k].at(q,[.5,.3*i,.4*i],GS*.55*.24)})}return r};
// a giant on a bench : hips at the bench, feet on the floor
export const giant=(h,k,clip,p,yaw,P,q,o={})=>{const f=play(clip,{at:[p[0],p[1],0],yaw,sc:h.sc,go:0});F2(h,k,t=>{const r=rock(NOW.a+t),m=f(t),z=r.z+(p[2]??0),T_=NOW.a+t,sd=k=='S'?0:7,am=o.am??2.1;const g={x:p[0]+sin(r.r[1])*60,y:p[1],z,...P(t,m)};const w1=sin(T_*2.1+sd),w2=nz(T_*1.1,sd+3),w3=nz(T_*1.7,sd+5);g.x+=1.8*w2*am;g.z+=.9*sin(T_*2.6+sd)*am;g.lean=(g.lean??[0,0,0]).map((v,i)=>v+[.035*w3,.05*w2,.06*w1][i]*am);g.hd=(g.hd??[0,0,0]).map((v,i)=>v+[.05*w3,.07*w1,.05*w2][i]*am);return M(m,g)},q);return h};
export const talkF=(who,t,f)=>({f,say:lips(who)});
export const burst=(p,q,o={})=>{if(q<0||q>(o.T??1.2))return;const n=o.n??30,v=o.v??5;CONF.set(i=>{const a=rnd(i,1)*6.283,u=(.4+.6*rnd(i,2)),up=(o.up??1)*(2+6*rnd(i,3)),x=p[0]+cos(a)*u*v*q,y=p[1]+sin(a)*u*v*q;let z=p[2]+up*q-9*q*q;const s=(o.s??.16)*(.3+rnd(i,4)*.9);if(z<(o.fl??0)+s*.3)z=(o.fl??0)+s*.2;return[x,y,z,[s,s,s*.25],i+q*7,i*2+q*5,i,(o.cs??['#5a9a4a','#7aa850','#f8d8e8','#4a8a4a'])[i%(o.cs??[1,1,1,1]).length]]},n)};
export const dust=(p,q,o={})=>{if(q<0||q>(o.T??1.2))return;PUF.set(o.n??22,i=>{const a=rnd(i,5)*6.283,u=.3+.7*rnd(i,6),k=eo(q/(o.T??1.2));return[p[0]+cos(a)*u*(o.v??3)*k,p[1]+sin(a)*u*(o.v??3)*k,p[2]+.3+1.4*k*rnd(i,7),(o.s??.8)*(.6+1.3*k),(o.a??.35)*(1-q/(o.T??1.2)),a+q]},new T.Color(o.c??'#cfe8d0'),new T.Color(o.c2??'#4a7a70'))};
export const deepbg=c=>{W.SKY.visible=false;W.scene.background=new T.Color().setRGB(.020,.13,.18)};
export const base=()=>{W.scene.background=null;for(const h of ALL){h.show(false);h.p.h.visible=true}W.hideAll();for(const g of GL)g.visible=false;CITY.room='';CITY.hide=0;CITY.no=/^h/;CITY.nolan=0;SET.sea.visible=false;W.SKY.visible=true;U.dk.value=1;Object.assign(G.tint.value,new T.Color('#fff'));G.sat.value=1.06;G.vig.value=.28;G.bs.value=.32;G.wh.value=0;G.bk.value=0;G.gr.value=0;G.gp=null;U.al.value.w=0;U.al2.value.w=0;U.sq4.value.w=0;U.wet.value=0;U.fg.value=0;U.br.value.set(0,0,500,0);W.clock(NOW.a??0)};
export const F2=(h,k,P,t,o={})=>{h.show(true);h.run(NOW.n+k,P,t,0,o);return h};
export function renderAt(t){let e=S[0];for(const q of S)if(t>=q.a-1e-6)e=q;NOW=e;const n=window.FAST?1:e.sub??1;for(let i=0;i<n;i++){W.ACC.i=i;one(max(e.a,t+(i-(n-1)/2)/96),e,n)}}
function one(t,e,n){const u0=t-e.a,u=cl(u0/e.d);CK.value=t;CT.value=t;newShot(S.indexOf(e));base();W.TOWN.rotation.y=e.turn??0;
 const camf=x=>{const q=x-e.a,c={lens:35,...e.cam(q,cl(q/e.d))},h=c.hand??1,sc=c.hs??1,o=hand(x,h*sc);{const wh=(e.wo?e.wo*cl((q-(e.d-.15))/.15)**2.4:0)+(e.wi?e.wi*(1-cl(q/.20))**2.6:0);if(wh){const dx=c.q[0]-c.p[0],dy=c.q[1]-c.p[1],C=cos(wh),Z=sin(wh);c.q=[c.p[0]+dx*C-dy*Z,c.p[1]+dx*Z+dy*C,c.q[2]];c.foc=c.f?dist(c.p,c.f):c.foc;c.mb=.9}}if(c.shk){const z=shake(x,c.shk);for(let i=0;i<3;i++)o[i]+=z[i]}c.p=add(c.p,o);c.q=add(c.q,o.map((v,i)=>v*.4+(i?0:.02*h*nz(x*.9,77))));c.foc=c.f?dist(c.p,c.f):c.foc??dist(c.p,c.q);return c};
 const c=camf(t);W.eye.p=c.p;e.set(u0,u,c);
 {const C=U.cr.value;let k=0;for(const h of ALL)if(h.g.visible&&k<14&&h.pos){const m=h.q_?.raw?.m;C[k++].set(h.pos[0],h.pos[2],-h.pos[1],(m&&m.p[2]<.6?1.9:1.35)*h.sc)}while(k<14)C[k++].set(0,-999,0,1)}
 draw(camf,t,1/30*(e.sh??.62)*1.8/n)}
import{drawFace}from'./face.js';export const redraw=(h,t)=>{drawFace(h.cx2,h.FN,h.look,h.F,t);h.ft.needsUpdate=true};
