import*as F from'./film.js';const{play,M,MC,F2,H,cl,ss,lerp,V}=F;const{sin,cos,PI}=Math;
export const A=(h,L,x,y,yaw,o={})=>play(L,{at:[x,y,o.z??0],yaw,sc:h.sc,...o});
export const WD={up:1.3,lo:0,bL:.9,bR:.9,bt:.5,op:.35,rd:.9,pu:.55},SM={up:.95,sm:.9,bL:.5,bR:.5},FEAR={up:1.25,bL:.7,bR:.7,bt:.9,sm:-.4,pu:.6},AWE={up:1.2,bL:.8,bR:.8,bt:.3,op:.28,rd:.6,sm:.3,pu:1.25},SAD={up:.72,bL:.5,bR:.5,bt:.95,sm:-.5,pu:1.2},EFF={up:.4,sq:.6,bt:-.5,bL:-.3,bR:-.3,op:.45,sm:-.7,tth:1.4},JOY={up:1.05,sm:1,op:.5,bL:.7,bR:.7,bl:.7,pu:1.15},HAP={hap:1,sm:1,op:.35,bl:.8};
// a run along a path, feet from a capture
export const RUN='127_05';
export const W2=(p,q)=>p.map((v,i)=>v+q[i]);
