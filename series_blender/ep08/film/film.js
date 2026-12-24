// timeline, light, sound cues, lips
import*as W from'./world8.js';export*from'./world8.js';import{Hero,gait,keys,flow,mixP,nz,REST}from'./hero.js';import{heroes}from'./cast8.js';export{gait,keys,flow,mixP,nz};
const{V,U,G,CK,CT,mood,draw,sun,rim,cy,key,SNW,CITY,SET,TI,T2,TOWN2,BELL,ROPE,HB,HB2,PUF,CRO,BOAT,SAIL,birds,boats,mills,rays,SUN,newShot,ss,lerp,cl,rnd,GL,T,hemi}=W;const{sin,cos,PI,abs,min,max,floor,hypot}=Math;
export const B=46;export const H=await heroes();export const{nell,amos,ilo}=H;
const LN=await(await fetch('lines.json')).json();
export const S=[];let AT=0;export const cues={say:[],fx:[]};
// s(name, seconds, {set(t,u), cam(t,u), say:[[id,offset]], fx:[[name,offset,gain,extra]]})
export const s=(n,d,o)=>{const e={n,d,a:AT,...o};for(const[i,q]of o.say??[])cues.say.push([i,+(AT+q).toFixed(3)]);for(const[i,q,g=1,x]of o.fx??[])cues.fx.push([i,+(AT+q).toFixed(3),g,x]);S.push(e);AT=+(AT+d).toFixed(4);return e};
export const total=()=>AT;
// ---- mouth from the real voice
const VOW={a:[1.05,0],e:[1.2,0],i:[1.25,0],o:[.8,.8],u:[.75,.9],w:[.7,1],y:[1.1,0],m:[1,.1],b:[1,.1],p:[1,.1],f:[1.1,0]};let NOW=0;
export const lips=who=>t=>{const T0=NOW.a+t;for(const[i,a]of cues.say){if(i[0]!=who)continue;const L=LN[i],x=T0-a;if(x<0||x>L.d)continue;const k=x*48,e=L.e[floor(k)]??0,e2=L.e[floor(k)+1]??0,v=lerp(e,e2,k%1);const w=L.w.find(q=>x>=q[1]-.03&&x<=q[2]+.03);let wd=1,rd=0,clo=1;if(w){const c=w[0].replace(/[^a-z]/gi,'').toLowerCase(),f=(x-w[1])/max(.05,w[2]-w[1])*c.length,q=VOW[c[cl(floor(f),0,c.length-1)]];if(q){wd=q[0];rd=q[1]}if('mbp'.includes(c[cl(floor(f),0,c.length-1)]))clo=.25}return{op:cl(v**.8*.95*clo),wd,rd}}return null};
export const speaking=(id,t)=>{const c=cues.say.find(q=>q[0]==id);return c&&NOW.a+t>=c[1]-.1&&NOW.a+t<=c[1]+LN[id].d};
// ---- light
export const lit=(p,w=6,far=90,o={})=>{const c=V(...p),q=sun.shadow.camera;Object.assign(q,{left:-w,right:w,top:w*1.3,bottom:-w,far:far*2,near:1});q.updateProjectionMatrix();sun.target.position.copy(c);sun.position.copy(c).addScaledVector(SUN,far);sun.target.updateMatrixWorld();sun.shadow.normalBias=.03*max(1,w/8);const r=o.rim??[4,5,3],y=o.cy??[-5,4,2],k=o.key??[-3.5,-7,3];rim.position.copy(V(p[0]+r[0],p[1]+r[1],p[2]+r[2]));cy.position.copy(V(p[0]+y[0],p[1]+y[1],p[2]+y[2]));key.position.copy(V(p[0]+k[0],p[1]+k[1],p[2]+k[2]))};
export const dist=(a,b)=>hypot(a[0]-b[0],a[1]-b[1],a[2]-b[2]);
export const hand=(t,a=1,f=1)=>[a*.05*nz(t*.8*f,61)+a*.02*nz(t*2.3*f,64),a*.05*nz(t*.7*f,62),a*.045*nz(t*.9*f,63)+a*.02*nz(t*2.6*f,65)];
export const shake=(t,a)=>[a*nz(t*13,71),a*.6*nz(t*11,72),a*nz(t*14,73)];
export const add=(a,b)=>a.map((v,i)=>v+b[i]),mix=(a,b,k)=>a.map((v,i)=>lerp(v,b[i],k));
export const curve=(P,k)=>{const c=new T.CatmullRomCurve3(P.map(p=>new T.Vector3(...p)),false,'centripetal'),q=c.getPointAt(cl(k));return[q.x,q.y,q.z]};
export const eio=(x,p=2)=>x<.5?.5*(2*x)**p:1-.5*(2-2*x)**p,eo=(x,p=3)=>1-(1-cl(x))**p,ei=(x,p=3)=>cl(x)**p;
export const cut=(...c)=>c;
// ---- the bell and the one who rings
export const RX=2.75,RY=-2.55;export const swing=(t,A=.50,per=3.3,ph=.25)=>-A*cos(2*PI*(t-ph)/per);
export const ropeH=a=>B+4.55-1.95*a;
export const pull=(t,a,o={})=>{const h=ropeH(a)+(o.dh??0),k=cl((B+5.6-h)/2.25),q=o.s??1;return{x:o.x??RX+.44,y:o.y??-3.70-.30*k,z:B,yaw:o.yaw??PI,L:{w:[RX-.13,RY-.05,h+.30],k:.9},R:{w:[RX+.13,RY-.05,h-.22],k:.9},hz:-.10-.62*k*k,hy:.05+.02*k,sy:-.05,h1:-.10,sx:-.10+.52*k,h0:-.34+.30*k,st:.06*sin(t),fL:{b:[-.50,-.30,0],yaw:-.25},fR:{b:[.50,.38,0],yaw:.3},sq:1+.05*(.5-k),eL:.5,eR:.5,f:{up:.75,lo:.22,sm:.15,bL:-.1,bR:-.1,sq:.4*k,op:.0,...o.f}}};
// ---- one frame
export const ALL=[nell,amos,ilo];const camV=new T.Vector3();
import{hideP}from'./props8.js';export const base=()=>{hideP();for(const h of ALL)h.show(false);TI.show(false);T2.show(false);TOWN2.visible=false;SNW.o.visible=false;PUF.o.visible=false;ROPE.m.visible=false;HB.visible=HB2.visible=false;BOAT.w.visible=false;SAIL.w.visible=false;CRO.begin();birds(0);for(const g of GL)g.visible=false;CITY.room='';CITY.hide=0;SET.sea.visible=true;W.SKY.visible=true;U.bul.value.set(0,0,100,0);U.cly.value=-96;U.fp.value.set(0,0,0,0);U.sn.value=0;U.dk.value=1;U.moon.value.set(-.5,.42,.72,0);Object.assign(G.tint.value,new T.Color('#fff'));G.ex.value=1.05;G.sat.value=1;G.vig.value=.26;G.bs.value=.35;G.wh.value=0;G.bk.value=0;G.gr.value=0;G.gp=null;SNW.u.k.value=1;BELL.piv.visible=true;U.al.value.w=0;W.LT.az=-150;W.LT.el=14;scale1()};
const scale1=()=>{for(const h of ALL)h.wt_=1};
export const F2=(h,k,P,t,o={})=>{h.show(true);h.run(NOW.n+k,P,t,0,o);if(h===amos&&P(t).hz<-1.6&&P(t).px<-1)h.ch[0].m.visible=false;return h};
export function town(t,o={}){boats(t,o.boats??[[-150,-215,-36,.35,3.2,3],[175,-200,-30,2.7,3.2,3],[70,-300,-44,.15,2.8,4],[-240,-120,-40,1.2,3,3],[230,60,-38,-1.9,3,3]]);mills(t);if(o.people!==0){const n=o.people??120,md=o.mode;CRO.set(k=>{const a=rnd(k)*2*PI,r=k<n*.6?13+rnd(k,1)*13:29+rnd(k,1)*15,m=md?md(k):k%3?0:2,z=W.HT(r);let x=r*cos(a),y=r*sin(a);if(o.clear&&o.clear(x,y))return;if(m==2||m==3){const v=m==2?.055:.16,A=a+(k%2?1:-1)*v*t*20/r;x=r*cos(A);y=r*sin(A);return[x,y,z,A+(k%2?1:-1)*PI/2+PI/2,1,m]}return[x,y,z,o.face?Math.atan2(o.face[0]-x,-(o.face[1]-y)):rnd(k,2)*6.28,1,m]},n,o.ex??'calm',o.near??40)}}
export function renderAt(t){let e=S[0];for(const q of S)if(t>=q.a-1e-6)e=q;NOW=e;const n=window.FAST?1:e.sub??1;for(let i=0;i<n;i++){W.ACC.i=i;one(max(e.a,t+(i-(n-1)/2)/96),e,n)}}
function one(t,e,n){const u0=t-e.a,u=cl(u0/e.d);CK.value=t;CT.value=t;newShot(S.indexOf(e));base();
 const camf=x=>{const q=x-e.a,c={lens:35,...e.cam(q,cl(q/e.d))},h=c.hand??1,sc=c.hs??1,o=hand(x,h*sc);if(c.shk){const z=shake(x,c.shk);for(let i=0;i<3;i++)o[i]+=z[i]}c.p=add(c.p,o);c.q=add(c.q,o.map((v,i)=>v*.4+(i?0:.02*h*nz(x*.9,77))));c.foc=c.f?dist(c.p,c.f):c.foc??dist(c.p,c.q);return c};
 const c=camf(t);W.eye.p=c.p;SET.sea.visible=true;e.set(u0,u,c);if(c.f===undefined&&e.fo){const q=e.fo();c.f=q}CRO.end();if(CITY.room)SET.sea.visible=false;draw(camf,t,1/24*(e.sh??.55)*1.8/n)}
export const w2=v=>[v.x,-v.z,v.y];
