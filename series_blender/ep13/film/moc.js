// real human motion (CMU mocap, free) worn by the square people
const{sin,cos,PI,abs,min,max,floor,hypot,atan2}=Math,cl=(x,a=0,b=1)=>max(a,min(b,x)),lr=(a,b,k)=>a+(b-a)*k;
const IDX=await(await fetch('mc/idx.json')).json(),D={};
export const need=async L=>{await Promise.all([...new Set(L)].map(async n=>{if(D[n])return;if(!IDX[n])throw Error('clip '+n);D[n]=new Float32Array(await(await fetch(`mc/${n}.f32`)).arrayBuffer())}))};
// p3 qh4 qc4 qd4 a0 a1 e0 e1 l0 l1 k0 k1 t0 t1
const O={p:[0,3],qh:[3,4],qc:[7,4],qd:[11,4],a0:[15,3],a1:[18,3],e0:[21,3],e1:[24,3],l0:[27,3],l1:[30,3],k0:[33,3],k1:[36,3],t0:[39,3],t1:[42,3]},NC=45;
const raw=(n,t)=>{const[N,h]=IDX[n],d=D[n],x=cl(t*h,0,N-1.001),i=floor(x),f=x-i,o={};for(const k in O){const[a,c]=O[k],r=[];for(let q=0;q<c;q++)r.push(lr(d[i*NC+a+q],d[(i+1)*NC+a+q],f));if(c==4)nrm(r);o[k]=r}return o};
const nrm=q=>{const l=hypot(...q)||1;for(let i=0;i<q.length;i++)q[i]/=l;return q};
const qz=(w,q)=>{const s=sin(w/2),c=cos(w/2),[x,y,z,r]=q;return[c*x-s*y,c*y+s*x,c*z+s*r,c*r-s*z]};// Rz(w)*q
const rz=(w,v)=>{const c=cos(w),s=sin(w);return[c*v[0]-s*v[1],s*v[0]+c*v[1],v[2]]};
const yawQ=q=>{const[x,y,z,w]=q;// where -y goes
 const fx=-(2*(x*y-w*z)),fy=-(1-2*(x*x+z*z));return atan2(fx,-fy)};
export const dur=n=>IDX[n][0]/IDX[n][1];
export const yaw0=(n,t)=>yawQ(raw(n,t).qh);
const turn=(o,w)=>{const r={...o};r.p=rz(w,o.p);for(const k of['qh','qc','qd'])r[k]=qz(w,o[k]);for(const k of['a0','a1','e0','e1','l0','l1','k0','k1','t0','t1'])r[k]=rz(w,o[k]);return r};
const mir=o=>{const v=a=>[-a[0],a[1],a[2]],q=a=>[a[0],-a[1],-a[2],a[3]];return{p:v(o.p),qh:q(o.qh),qc:q(o.qc),qd:q(o.qd),a0:v(o.a1),a1:v(o.a0),e0:v(o.e1),e1:v(o.e0),l0:v(o.l1),l1:v(o.l0),k0:v(o.k1),k1:v(o.k0),t0:v(o.t1),t1:v(o.t0)}};
export const mixM=(A,B,k)=>{if(k<=0)return A;if(k>=1)return B;const o={};for(const n in O){let b=B[n];const a=A[n];if(a.length==4){const d=a[0]*b[0]+a[1]*b[1]+a[2]*b[2]+a[3]*b[3];if(d<0)b=b.map(v=>-v);o[n]=nrm(a.map((v,i)=>lr(v,b[i],k)))}else o[n]=a.map((v,i)=>lr(v,b[i],k))}return o};
const S3=k=>{k=cl(k);return k*k*(3-2*k)};
// one clip, or several in a row : L=[[name,from,seconds,{v speed, m mirror, dz}],...]. at : [x,y,z] of the hips on the ground at time 0, yaw : facing at time 0
// go : scale of the travelled distance (or 0 to stay), end : [x,y] forces the arrival, by drift
export function play(L,o={}){if(typeof L[0]=='string')L=[L];const sc=o.sc??1,XF=o.x??.28,U=2.2*sc,go=o.go??1;const C=[];let T=0,P=[...(o.at??[0,0,0])],Y=o.yaw??0;
 const get=(c,q)=>{let r=raw(c.n,c.a+q*c.v);if(c.m)r=mir(r);return r};
 L.forEach(([n,a,d,x={}],i)=>{const c={n,a,d:d??1e3,v:x.v??1,m:x.m,T,go:x.go??go,z:x.z??0};const f0=get(c,0);c.w=(x.yaw??Y)-yawQ(f0.qh);if(x.turn)c.w+=x.turn;c.p0=rz(c.w,f0.p);c.P=x.at?[...x.at]:[...P];C.push(c);if(i<L.length-1){const f=get(c,c.d),p=rz(c.w,f.p);P=[c.P[0]+(p[0]-c.p0[0])*U*c.go,c.P[1]+(p[1]-c.p0[1])*U*c.go,c.P[2]??0];Y=yawQ(f.qh)+c.w}T+=c.d});
 const one=(c,t)=>{const f=turn(get(c,t-c.T),c.w);f.p=[c.P[0]+(f.p[0]-c.p0[0])*U*c.go,c.P[1]+(f.p[1]-c.p0[1])*U*c.go,(c.P[2]??0)/U*0+f.p[2]+c.z];f.gz=c.P[2]??0;return f};
 const at=t=>{let i=C.length-1;while(i&&C[i].T>t)i--;let f=one(C[i],t);if(i){const k=(t-C[i].T)/XF;if(k<1){const g=one(C[i-1],t),kk=S3(k);const z=lr(g.gz,f.gz,kk);f=mixM(g,f,kk);f.gz=z}}return f};
 let E=null;if(o.end){const f=at(o.T??T);E=[(o.end[0]-f.p[0]),(o.end[1]-f.p[1])]}
 return t=>{const f=at(t+(o.t0??0));if(E){const k=cl(t/(o.T??T));f.p[0]+=E[0]*k;f.p[1]+=E[1]*k}const r=o.path?.(t);if(r){const w=(r[2]??0);const g=turn({...f,p:[0,0,f.p[2]]},w);g.gz=r[3]??0;g.p[0]=r[0];g.p[1]=r[1];return g}return f}}
// a pose for hero.run : { ...M(clip(t)), look, f, L:{w:..}, ... }
export const M=(f,e={})=>({mc:f,x:f.p[0],y:f.p[1],z:(f.gz??0)+(e.dz??0),yaw:0,...e});
export const face=f=>yawQ(f.qh);
