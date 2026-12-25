// timeline, winter light, crowd, lips
import*as W from'./world10.js';export*from'./world10.js';import{Hero,gait,keys,flow,mixP,nz,REST}from'./hero.js';import{heroes}from'./cast10.js';export{gait,keys,flow,mixP,nz};
const{V,U,G,CK,CT,mood,draw,sun,rim,cy,key,SNW,CITY,SET,PUF,CRO,newShot,ss,lerp,cl,rnd,GL,T,hemi,clock}=W;const{sin,cos,PI,abs,min,max,floor,hypot,atan2,sqrt}=Math;
export const H=await heroes();export const ALL=Object.values(H);
const LN=await(await fetch('lines.json')).json();
export const S=[];let AT=0;export const cues={say:[],fx:[]};
export const s=(n,d,o)=>{const e={n,d,a:AT,...o};for(const[i,q]of o.say??[])cues.say.push([i,+(AT+q).toFixed(3)]);for(const[i,q,g=1,x]of o.fx??[])cues.fx.push([i,+(AT+q).toFixed(3),g,x]);if(o.wo)cues.fx.push(['whip',+(AT+d-.26).toFixed(3),.9]);S.push(e);AT=+(AT+d).toFixed(4);return e};
export const total=()=>AT;
const VOW={a:[1.05,0],e:[1.2,0],i:[1.25,0],o:[.8,.8],u:[.75,.9],w:[.7,1],y:[1.1,0],m:[1,.1],b:[1,.1],p:[1,.1],f:[1.1,0]};let NOW=0;
export const lips=who=>t=>{const T0=NOW.a+t;for(const[i,a]of cues.say){if(i[0]!=who)continue;const L=LN[i],x=T0-a;if(x<0||x>L.d)continue;const k=x*48,e=L.e[floor(k)]??0,e2=L.e[floor(k)+1]??0,v=lerp(e,e2,k%1);return{op:cl(v**.8*.9),wd:1,rd:.2}}return null};
export const talk=(who,t)=>{const m=lips(who)(t);return m?m.op:0};
export const lit=(p,w=6,far=90,o={})=>{const c=V(...p),q=sun.shadow.camera;Object.assign(q,{left:-w,right:w,top:w*1.3,bottom:-w,far:far*2,near:1});q.updateProjectionMatrix();sun.target.position.copy(c);sun.position.copy(c).addScaledVector(W.SUN,far);sun.target.updateMatrixWorld();sun.shadow.normalBias=.03*max(1,w/8);const r=o.rim??[4,5,3],y=o.cy??[-5,4,2],k=o.key??[-3.5,-7,3];rim.position.copy(V(p[0]+r[0],p[1]+r[1],p[2]+r[2]));cy.position.copy(V(p[0]+y[0],p[1]+y[1],p[2]+y[2]));key.position.copy(V(p[0]+k[0],p[1]+k[1],p[2]+k[2]))};
export const dist=(a,b)=>hypot(a[0]-b[0],a[1]-b[1],a[2]-b[2]);
export const hand=(t,a=1,f=1)=>[a*.05*nz(t*.8*f,61)+a*.02*nz(t*2.3*f,64),a*.05*nz(t*.7*f,62),a*.045*nz(t*.9*f,63)+a*.02*nz(t*2.6*f,65)];
export const shake=(t,a)=>[a*nz(t*13,71),a*.6*nz(t*11,72),a*nz(t*14,73)];
export const add=(a,b)=>a.map((v,i)=>v+b[i]),mix=(a,b,k)=>a.map((v,i)=>lerp(v,b[i],k));
export const curve=(P,k)=>{const c=new T.CatmullRomCurve3(P.map(p=>new T.Vector3(...p)),false,'centripetal'),q=c.getPointAt(cl(k));return[q.x,q.y,q.z]};
export const eio=(x,p=2)=>x<.5?.5*(2*x)**p:1-.5*(2-2*x)**p,eo=(x,p=3)=>1-(1-cl(x))**p,ei=(x,p=3)=>cl(x)**p;
export const w2=v=>[v.x,-v.z,v.y];export const yawTo=(dx,dy)=>atan2(dx,-dy);
// ---- winter night. lo : lanterns 1 .. 0
export const nite=(o={})=>{mood(1,{az:-118,el:46,rim:70,cy:30,key:46,rimc:'#8ab4ff',cyc:'#ff9a4a',keyc:'#ffb878',hemi:.8,sun:.9,env:.8,fog:o.fog??1.15,...o});const f=1+.025*nz(CK.value*7,5)+.02*nz(CK.value*17,6);U.lo.value=(o.lo??1)*f;U.sn.value=1;U.moon.value.set(-.35,.5,.6,1);G.ex.value=o.ex??1.5;SNW.o.visible=o.snow!==0;SNW.u.k.value=o.snow??.9;hemi.groundColor.set('#6a3a1c').lerp(new T.Color('#1c2a4a'),1-(o.lo??1))};
export const fireL=(o={})=>{nite({snow:0,sun:.05,rim:150,cy:60,key:44,rimc:'#ff7a2c',cyc:'#ffa04a',keyc:'#ffc080',hemi:.55,ex:1.35,...o});CITY.room='ra';U.sn.value=0;hemi.groundColor.set('#5a2a14')};
// golden winter day, and pink dawn (dw 1)
export const dayL=(o={})=>{const dw=o.dawn??0;mood(o.n??0,{az:-118,el:o.el??40,rim:o.rim??60,cy:o.cy??20,key:o.key??26,rimc:'#ffd8a0',cyc:'#8ac0f0',keyc:'#ffe6cc',hemi:o.hemi??1.15,sun:o.sun??.95,env:1,fog:o.fog??1.3,dawn:dw});U.dy.value=o.dy??lerp(1,.62,dw);if(!dw)U.hz.value.set('#d8c4c0').lerp(new T.Color('#e08a5c'),1-U.dy.value);U.lo.value=o.lo??.5;U.sn.value=1;U.moon.value.w=0;G.ex.value=o.ex??lerp(1.50,1.34,dw);SNW.o.visible=o.snow!==0;SNW.u.k.value=o.snow??.5;hemi.groundColor.set('#a8a0b8')};
// ---- crowd places : circles around the middle of the cut wood
const SL=[];for(let i=0;i<9;i++){const r=3+2.65*i,n=floor(2*PI*r/2.75);for(let k=0;k<n;k++){const j=SL.length,a=2*PI*k/n+i*.7+(rnd(j,8)-.5)*.10;SL.push([(r+(rnd(j,9)-.5)*.5)*cos(a),(r+(rnd(j,9)-.5)*.5)*sin(a)])}}
const CP=[];[5.8,10.4,15,19.6,24].forEach((r,i)=>{const n=floor(2*PI*r/4.7);for(let k=0;k<n;k++){const a=2*PI*k/n+i;CP.push([r,a,i%2?1:-1])}});
const segD=(x,y,a,b)=>{const dx=b[0]-a[0],dy=b[1]-a[1],l=dx*dx+dy*dy||1e-6,k=cl(((x-a[0])*dx+(y-a[1])*dy)/l);return[hypot(x-a[0]-dx*k,y-a[1]-dy*k),lerp(a[2],b[2],k)]};
const camS=()=>{const e=NOW;if(e.cs)return e.cs;const o=[];for(let i=0;i<=6;i++){const u=i/6,c=e.cam(u*e.d,u);o.push([u*e.d,c.p,c.f??c.q])}return e.cs=o};
// keeps the way between the lens and the subject free, during the whole shot
const free=(x,y,w,hs)=>{for(const h of hs??[])if(hypot(x-h[0],y-h[1])<(h[2]??2.1))return 0;for(const[,p,f]of camS()){if(p[2]<8.6&&hypot(x-p[0],y-p[1])<w+1.1)return 0;const F=dist(p,f)>40?mix(p,f,.35):f,[d,z]=segD(x,y,p,F);if(z<8.4&&d<w)return 0}return 1};
export function crowd(t,o={}){const C=NOW.ck??={};const n=o.n??SL.length;CRO.set(k=>{const[x,y]=SL[k];if(o.rmin&&hypot(x,y)<o.rmin)return;if((C[k]??=free(x,y,o.w??2.5,o.hs))==0)return;const f=typeof o.face=='function'?o.face(k,x,y):o.face,m=o.mode?o.mode(k,t):0,mv=o.move?.(k,x,y,t);const X=mv?.[0]??x,Y=mv?.[1]??y;return[X,Y,0,(f?yawTo(f[0]-X,f[1]-Y):rnd(k,2)*6.28)+(m==9?0:.10*(rnd(k,4)-.5)),1,m]},n,o.ex??'calm',o.near??30)}
export function dance(t,o={}){const C=NOW.cd??={},T0=NOW.a;const at=(g,q)=>{const[r,a,d]=CP[g],A=a+d*.07*(o.v??1)*(T0+q);return[r*cos(A),r*sin(A)]};const n=(o.n??CP.length)*2;CRO.set(k=>{const g=k>>1,e=k%2?1:-1;if(C[g]===undefined){C[g]=1;for(let i=0;i<=6;i++){const[x,y]=at(g,NOW.d*i/6);if(!free(x,y,o.w??2.6,o.hs?.map(h=>[h[0],h[1],(h[2]??2.1)+1.2])))C[g]=0}}if(!C[g])return;const[x,y]=at(g,t),b=(T0+t)*1.55*(o.v??1)*CP[g][2]+g*1.9;return[x+e*1.12*cos(b),y+e*1.12*sin(b),0,yawTo(-e*cos(b),-e*sin(b)),1,7,rnd(g,3),(g*7+(e>0?0:5))%18]},n,o.ex??'calm',o.near??30)}
// one of two dancers, feet planted ; c(t) : middle of the couple
export const waltz=(h,c,e,t,o={})=>{const R=o.R??1.12,w=o.w??1.7,b0=o.b??0,path=q=>{const tt=q/(R*w),[x,y]=c(tt),b=b0+w*tt;return[x+e*R*cos(b),y+e*R*sin(b),0,yawTo(-e*cos(b),-e*sin(b))]};const g=gait(h,path,R*w*max(0,t),{stride:1.7,amp:.55,w:.36});return{...g,pz:0,st:.10*sin(t*2.6),sy:.07*sin(t*2.6+e),L:[-.75,-1.05,3.55],R:[.85,-.95,3.2],eL:.7,eR:.6,h0:.02,look:o.look,lw:.7}};
// a body that is thrown about while the feet stay planted and catch up : c centre, A size, yaw(q)
export const stag=(h,c,yaw,q,A=.3,k=0,f=.40)=>{const B=x=>[c[0]+A*sin(x*4.3+k),c[1]+A*.6*sin(x*3.2+k*2+1)],Y=typeof yaw=='function'?yaw:()=>yaw,s=h.sc,foot=i=>{const n=floor(q/f+i*.5),x=max(0,(n-i*.5+.55)*f),[bx,by]=B(x),w=Y(x),g=(i?1:-1)*.46*s;return{w:[bx+cos(w)*g,by+sin(w)*g,c[2]??0],yaw:w}},[x,y]=B(q);return{x,y,z:c[2]??0,yaw:Y(q),fL:foot(0),fR:foot(1)}};
// a jump : crouch, air, landing.  returns root height, crouch and arms
export const hop=(q,t0,H=.6,D=.42)=>{const x=q-t0;if(x<-.16||x>D+.22)return{z:0,c:0};if(x<0)return{z:0,c:sin(PI*cl((x+.16)/.16)*.5)*.8};if(x<D){const u=x/D;return{z:4*H*u*(1-u),c:0}}return{z:0,c:1-cl((x-D)/.22)}};
// breath in the cold : only for those who breathe
export const vap=(L,t)=>{const O=[];L.forEach(([p,d,per=2.3,ph=0],j)=>{for(let k=0;k<2;k++){const n=floor((t+ph)/per)-k,q=(t+ph)-n*per;if(q<0||q>1.7)continue;for(let i=0;i<7;i++){const a=rnd(i,n+j)*6.3,r=.05+.16*q;O.push([p[0]+d[0]*(.42+.60*q)+r*cos(a),p[1]+d[1]*(.42+.60*q)+r*sin(a)*.6,p[2]+.18*q+r*sin(a*2)*.6,.16+.30*q,0.05*sin(PI*cl(q/1.7))**.8,a])}}});PUF.set(O.length,i=>O[i],new T.Color('#e8e4ea'),new T.Color('#8a8aa8'))};
export const mouth=h=>{const v=new T.Vector3(0,-.75,.42).applyMatrix4(h.p.h.matrixWorld);const d=new T.Vector3(0,-1,0).transformDirection(h.p.h.matrixWorld);return[w2(v),[d.x,-d.z]]};
export const base=()=>{U.dy.value=0;for(const h of ALL){h.show(false);h.p.h.visible=true;h.bm.visible=true}for(const p of W.ALLP)p.hide();for(const m of[W.BREAD,W.HEAP,W.PAGES])m.w.visible=false;W.FIREW.m.visible=W.DROP.m.visible=false;PUF.o.visible=false;CRO.begin();for(const g of GL)g.visible=false;CITY.room='';CITY.lan=undefined;CITY.hide=0;SET.sea.visible=false;W.SKY.visible=true;U.bul.value.set(0,0,100,0);U.cly.value=-900;U.fp.value.set(0,0,0,0);U.dk.value=1;Object.assign(G.tint.value,new T.Color('#fff'));G.sat.value=1.02;G.vig.value=.30;G.bs.value=.30;G.wh.value=0;G.bk.value=0;G.gr.value=0;G.gp=null;U.al.value.w=0;clock(23.93);for(const h of ALL)h.wt_=1};
export const F2=(h,k,P,t,o={})=>{h.show(true);h.run(NOW.n+k,P,t,0,o);return h};
export function renderAt(t){let e=S[0];for(const q of S)if(t>=q.a-1e-6)e=q;NOW=e;const n=window.FAST?1:e.sub??1;for(let i=0;i<n;i++){W.ACC.i=i;one(max(e.a,t+(i-(n-1)/2)/96),e,n)}}
function one(t,e,n){const u0=t-e.a,u=cl(u0/e.d);CK.value=t;CT.value=t;newShot(S.indexOf(e));base();
 const camf=x=>{const q=x-e.a,c={lens:35,...e.cam(q,cl(q/e.d))},h=c.hand??1,sc=c.hs??1,o=hand(x,h*sc);{const wh=(e.wo?e.wo*cl((q-(e.d-.15))/.15)**2.4:0)+(e.wi?e.wi*(1-cl(q/.20))**2.6:0);if(wh){const dx=c.q[0]-c.p[0],dy=c.q[1]-c.p[1],C=cos(wh),Z=sin(wh);c.q=[c.p[0]+dx*C-dy*Z,c.p[1]+dx*Z+dy*C,c.q[2]];c.foc=c.f?dist(c.p,c.f):c.foc;c.mb=.9}}if(c.shk){const z=shake(x,c.shk);for(let i=0;i<3;i++)o[i]+=z[i]}c.p=add(c.p,o);c.q=add(c.q,o.map((v,i)=>v*.4+(i?0:.02*h*nz(x*.9,77))));c.foc=c.f?dist(c.p,c.f):c.foc??dist(c.p,c.q);return c};
 const c=camf(t);W.eye.p=c.p;{const d=[c.q[0]-c.p[0],c.q[1]-c.p[1],c.q[2]-c.p[2]],l=hypot(...d);W.eye.d=d.map(v=>v/l);W.eye.a=Math.atan(1.148*18/c.lens)+.03};e.set(u0,u,c);CRO.end();draw(camf,t,1/30*(e.sh??.62)*1.8/n)}
import{drawMask}from'./looks.js';export const redraw=(h,t)=>{drawMask(h.cx2,h.FN,h.look,h.F,t,h.mg);h.ft.needsUpdate=true};
export const cur=()=>S.indexOf(NOW);export const see=(x,y,w,hs)=>free(x,y,w,hs);
