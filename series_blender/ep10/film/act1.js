import*as F from'./film.js';const{s,stag,hop,V,U,G,T,H,LB,LW,HF,NOTE,MORE,BREAD,HEAP,PAGES,BALL,APPLE,CHAIN,PEN,INK,HSE,nite,fireL,dayL,lit,crowd,dance,waltz,vap,mouth,F2,lips,talk,gait,flow,keys,mixP,mix,curve,eio,eo,ei,ss,lerp,cl,nz,rnd,PUF,CRO,SNW,add,w2,yawTo,clock,CITY}=F;const{sin,cos,PI,abs,min,max,floor,exp,hypot}=Math;
export const DX=-43.41,WST=yawTo(-1,0),EST=yawTo(1,0);// the boy's door, seen from the square
export const PO=(o={})=>({z:0,L:[-1.15,-.15,2.4],R:[1.15,-.15,2.4],br:.7,brs:1.2,life:.6,...o});
// letters on the doorsteps
export const steps=(o={})=>{const n=HSE.length;HEAP.set(i=>{if(i<n){const[x,y,a,w]=HSE[i],r=w*.2604+1.05-(o.out?o.out:0),c=cos(a),q=sin(a);return[x-c*r,y-q*r,.60,1.05,-1.45,0,a-PI/2+.3*(rnd(i)-.5)]}},n)};
// people coming out of their doors
export const doors=(t,o={})=>CRO.set(k=>{const i=k%HSE.length,j=floor(k/HSE.length)+(o.j0??0),[x,y,a,w]=HSE[i];if(o.skip?.(i))return;const c=cos(a),q=sin(a),lat=[0,-2.6,2.6,-4.8][j]+.5*(rnd(k)-.5),r=w*.2604+2.6+[0,1.6,2.0,.8][j]+(o.go??0)*max(0,t-.4*rnd(k,2));return[x-c*r-q*lat,y-q*r+c*lat,j==0?.0:0,yawTo(-c,-q)+(o.turn??0)*(rnd(k,3)-.5),1,o.mode?o.mode(k,t):0,rnd(k,4),(k*5+j)%14]},HSE.length*(o.per??3),o.ex??'stare',o.near??30);
// 1 : he hands it over
s('letter',2.62,{say:[['m1a',.02]],fx:[['stepg',.0,.9],['cloth',.35,1],['paper',.95,.9]],set(t){nite({lo:.95,key:120,rim:300,rimc:'#ffb060',cy:60,ex:1.6});const P=q=>{const k=eio(cl((q+.25)/1.25),2);return PO({x:-36.4-.7*k,y:.5,yaw:WST,sx:.10+.62*k,hz:-.05-.35*k,h0:-.42*k+.05,L:[-1.2,.1,2.5],R:[lerp(.62,.25,k),lerp(-.6,-1.72,k),lerp(2.6,2.0,k)],eR:.4,fR:{b:[.46,lerp(0,-.55,k),0]},fL:{b:[-.46,.35*k,0]},f:{up:.95,gy:-.2},look:[-42.6,.2,3.4],lw:.35})};F2(H.post,'',P,t,{pre:2});LB[0].held(H.post,{one:1,d:[0,-.72,.10],rx:.10+.05*sin(t*2)-.42*ss((t-1.35)/.22)*(1-ss((t-1.75)/.35)),ry:.16*sin(t*3.1),rz:PI*0,s:1.42});lit([-37,0,6],8,90,{key:[-3.6,-3.0,-2.6],rim:[5,3.5,5],cy:[2,-6,1]})},
 cam:(t,u)=>({p:[-42.75+.12*u,-.35,2.75],q:[-37.2,lerp(.45,.20,u),lerp(6.3,5.9,eio(u))],lens:lerp(19,22,u),f:[-40.6,0,4],ap:.12})});
// 2 : on the step
s('step1',1.52,{say:[['m1b',.0]],fx:[['paper',.05,.8],['drum',.42,1]],set(t){nite({lo:.9,key:46,rim:80,rimc:'#ffb070',cy:20});const q=min(1,t/.42),b=t>.42?.10*abs(sin((t-.42)*14))*exp(-(t-.42)*9):0;LB[0].at([DX+1.0+.6*(1-q),.25*(1-q),.60+2.6*(1-q*q)+b],[-1.5+1.5*(1-q)*sin(t*9),.5*(1-q),WST+PI+.25],1.05);PUF.set(t>.42?20:0,i=>{const e=t-.42,a=i/20*6.28;return[DX+1+(.5+1.6*e)*cos(a),(.5+1.6*e)*sin(a),.66+.25*e*rnd(i),.12+.35*e,.6*exp(-e*3.4)]},new T.Color('#e4ecf8'),new T.Color('#8a98bc'));lit([DX+1,0,1],3,90,{key:[2.6,-1.8,2.4],rim:[1,2.6,2],cy:[3,2,1]})},
 cam:(t,u)=>({p:[DX+3.9-.8*eio(u),-1.9+.5*u,2.8-.3*u],q:[DX+.75,.05,1.0],lens:38+6*u,f:[DX+1,0,.6],ap:.35,shk:.03*exp(-max(0,t-.42)*8)*(t>.42)})});
// 3 : everyone
s('every',2.38,{sub:2,say:[['m1c',.02]],fx:[['whoosh',0,.8],['crowdup',.5,.8]],set(t){dayL({dawn:1,lo:.75,key:0,rim:0,cy:0,snow:.6});steps();doors(t,{per:4,go:1.1,ex:'stare',mode:(k,q)=>k%4==0?0:q>.5+.8*rnd(k)?(k%3?12:3):0,near:20});lit([0,0,3],48,220)},
 cam:(t,u)=>{const e=eio(u,1.7),a=lerp(-.10,-1.30,e),r=lerp(33,13,e);return{p:[r*cos(a),r*sin(a),lerp(4.2,21,e)],q:[lerp(43,4,e),lerp(-1.0,38,e),lerp(2.6,9,e)],lens:lerp(26,20,e),foc:lerp(9,50,e),ap:.08}}});
// 4 : as tall as a lamp post
s('tall',2.42,{say:[['m2a',.03]],fx:[['stepg',.12,1],['stepg',1.06,1],['stepg',2.0,1],['wind',0,.8]],set(t){nite({lo:.9,key:60,rim:260,rimc:'#ffb060',cy:60,ex:1.65});F2(H.post,'',q=>({...gait(H.post,d=>[1.6,-86+d,0,PI],3.75*(q+.1),{stride:2.9,amp:.95}),h0:.10,f:{up:.85}}),t);lit([1.6,-86+3.75*t,5],11,90,{key:[-5,8,1],rim:[5,-7,8],cy:[-7,-5,4]})},
 cam:(t,u)=>({p:[-3.4+1.0*u,-72.5+1.2*u,1.0],q:[1.3,-86+3.75*t,lerp(4.4,6.0,u)],lens:26,f:[1.6,-84.5+3.75*t,6],ap:.18})});
// 5 : no face
s('face',1.98,{say:[['m2b',.03]],fx:[['drone',.2,1]],set(t){nite({lo:.7,key:26,rim:230,rimc:'#7aa4ff',cy:34});F2(H.post,'',q=>PO({x:0,y:-60,yaw:PI,h0:.40-.52*ss((q-.45)/.6),h2:-.35+.35*ss((q-.4)/.8),sx:.10,f:{up:q<.95?0:1.05,glow:ss((q-.95)/.35)},life:.9}),t);lit([0,-60,9.6],6,90,{key:[-3.4,5.5,-3],rim:[4,-4,3],cy:[-5,-2,2]})},
 cam:(t,u)=>({p:[.9-.5*u,-53.4-1.5*eio(u,1.5),8.6],q:[0,-60,9.55],lens:44+8*u,f:[0,-59,9.7],ap:.7})});
// 6 : before dawn
s('dawn',1.38,{say:[['m2c',.0]],fx:[['stepg',.35,.8],['wind',0,.9]],set(t){nite({lo:.6,key:0,rim:420,rimc:'#ffb878',cy:0,ex:1.8,fog:1.7,sun:.5});U.rd.value=.0;F2(H.post,'',q=>({...gait(H.post,d=>[.2,-128+d,-1.2,PI],4.4*(q+.4),{stride:3.0})}),t);lit([.2,-124,4],14,90,{rim:[-1,14,7]})},
 cam:(t,u)=>({p:[-2.2,-146+3*u,1.2],q:[.4,-118,8.4],lens:27,f:[.2,-124,5],ap:.2})});
// 7 : one letter, one door
s('slip',1.90,{say:[['m2d',.0]],fx:[['cloth',0,.9],['paper',.25,1],['knock',1.18,1]],set(t){nite({lo:.95,key:90,rim:140,rimc:'#ffb060',cy:30});const k=q=>eio(cl((q-.05)/.55),2);F2(H.post,'',q=>PO({x:DX+4.7,y:-.6,yaw:WST,hz:-1.24,hy:.12,sx:.55+.18*k(q),fL:{b:[-.52,-.98,0]},fR:{b:[.46,1.12,.10],p:1.05},L:[-1.0,-.9,1.4],R:q<1.0?{w:[lerp(DX+3.4,DX+1.9,k(q)),.1,1.25],k:.9}:{w:[DX+1.7,-.2,q>1.12&&q<1.2||q>1.4&&q<1.48?3.0:3.1],k:.9},h0:-.1,look:[DX,0,1.5],lw:.4}),t);LB[0].at([lerp(DX+2.6,DX+.55,k(t)),.1,lerp(1.1,.64,k(t))],[-1.52,0,WST+PI],1.1);lit([DX+2,0,2],6,90,{key:[5,-4.5,3],rim:[2,5,3],cy:[4,2,4]})},
 cam:(t,u)=>({p:[DX+5.4-.4*u,-11.6+1.0*u,2.3],q:[DX+2.9,0,3.7-.2*u],lens:30+3*u,f:[DX+1.8,0,1.6],ap:.3})});
// 8 : the lights go out behind him
s('wrong',1.85,{say:[['m2e',.02]],fx:[['stepg',.1,.9],['out',.62,1],['stepg',1.05,.9]],set(t){const k=1-ss((t-.62)/.16)*.94;nite({lo:.95*k,key:30*k,rim:200,rimc:'#7aa4ff',cy:20,ex:1.65});F2(H.post,'',q=>({...gait(H.post,d=>[0,-19-d,0,0],5.0*(q+.2),{stride:3.1}),f:{up:.9}}),t);lit([0,-23,6],12,90,{key:[4,-7,2],rim:[-5,7,8],cy:[6,3,3]})},
 cam:(t,u)=>({p:[3.2-1.2*u,-38.5+1.0*u,2.6],q:[0,-20-3*u,8.4],lens:24,f:[0,-22,7],ap:.16})});
