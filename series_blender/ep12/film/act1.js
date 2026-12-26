import*as F from'./film.js';import{A,WD,SM,FEAR,AWE,SAD,EFF,JOY,HAP}from'./com.js';const{s,H,F2,M,MC,play,night,lit,field,L_,string,burst,dust,lips,ss,lerp,cl,mix,add,eo,ei,eio,bump,ring,nz,rnd,U,G,gait,birds,FAR,CORK}=F;const{sin,cos,PI,abs,min,max}=Math;
const{wren,june,v_thim,v_cork,v_peg,v_sol,v_wool}=H;const DR=(q,v=9,h=70)=>i=>max(0,h*(.25+rnd(i,7))-v*q*(1+.5*rnd(i,8)));
// a golden thing turns in front of us, then the whole town under it
s('hang',3.5,{say:[['m1',.10]],fx:[['tick',.05,1.],['chime',.1,1.],['whoosh',1.15,1.],['swell',1.3,1.]],cam:(q,u)=>{const k=eio(cl((q-.75)/2.3),2.4);return{p:mix([-1.6,-33.2,18.4],[4,-63,30],k),q:mix([-.15,-27.6,18.3],[0,34,21],eio(cl((q-.75)/2.1),2.2)),lens:lerp(38,23,k),foc:lerp(6.2,60,ss(q,.8,1.7)),ap:.35,mb:.6}},
 set:q=>{night({fog:.0036,key:80});L_.clock.hang([-.1,-27.5,20.0],q,{sw:.10,spin:.5,rot:.15,s:.95});L_.cake.hang([11,-6,24-3*q],q,{ph:2,s:1.3});L_.mbox.hang([-12,2,27-3*q],q,{ph:4,s:1.4});field(q,{drop:DR(q,8,60),n:64,skip:(x,y)=>abs(x)<5&&y<-20});birds(q);lit([0,-26,16],16,110,{key:[-3,-6,3],rim:[3,4,3],cy:[-4,2,0]});F.dust([0,-999,0],.1)}});
// never touch them : the soldier slaps a hand
{const P=A(v_peg,['13_10',.9,9,{v:.75}],.9,-3.6,.45),S=A(v_sol,['104_53',.2,9,{v:1.25}],4.4,-1.6,.95,{end:[2.7,-3.0],T:.9}),W_=A(wren,['79_73',.2,9,{v:.6}],-3.2,-1.6,.5);const L0=[-1.0,-4.9,3.75];
s('never',2.5,{say:[['m1b',.02]],fx:[['chime',.0,.7],['slap',.96,1.1],['gasp',1.0,.8],['step1',.3]],cam:(q,u)=>({p:mix([-2.6,-13.4,3.4],[-1.0,-12.4,3.7],eio(u)),q:mix([.4,-3,3.4],[.9,-3,3.4],u),lens:29,f:[.6,-3.4,4],ap:.3,shk:.10*bump(q,.98,.3)}),
 set:q=>{night();const hit=ss(q,.9,.98);L_.mbox.hang(add(L0,[0,0,.6*ss(q,1.05,2.2)]),q,{sw:.08+.10*bump(q,.98,1.),s:.56});field(q,{n:40,r0:24,s:1.2});birds(q,[0,60,60,1]);
 F2(v_peg,'a',t=>M(P(t*.8),{f:t<.95?{...AWE,sm:.6}:{...FEAR,op:.2},look:t<1.0?[-1,-5,2.6]:[2.3,-3,5.4],lw:.75,L:{w:mix([-.35,-4.7,2.75],[-.1,-4.2,1.9],ss(t,.95,1.05)),k:ss(t,.15,.6)},sqa:-.05*bump(t,.97,.25)}),q);
 F2(v_sol,'a',t=>M(S(min(t,1.6)),{f:t<1?{up:1,bt:-.6,bL:-.3,bR:-.3,op:.5,rd:.7}:{up:.8,bt:-.7,bL:-.4,bR:-.4,sm:-.5},look:t<1.1?[-.3,-4.6,2.8]:[.6,-3.2,3.4],lw:.7,L:{w:t<.9?[2.6,-4.6,5.0-.3*t]:mix([-.2,-4.75,2.9],[1.3,-4.6,4.6],ss(t,1.15,1.4)),k:ss(t,.35,.8)}}),q);
 F2(wren,'a',t=>M(W_(t),{f:t<.95?AWE:WD,look:t<1?[-1,-5,2.8]:[1.2,-4,4],lw:.75}),q);lit([.4,-3.2,3.4],7)}});}
// they come down
s('strings',2.7,{say:[['m2',.03]],fx:[['shimmer',0,1.],['whoosh',.2,.6],['chime',1.2,.6],['chime',1.7,.5]],cam:(q,u)=>({p:mix([-30,-26,52],[-24,-18,33],eio(u)),q:mix([10,30,64],[6,26,14],eio(u,2.2)),lens:23,foc:46,ap:.10}),
 set:q=>{night({fog:.0034});field(q*1,{n:88,drop:i=>max(0,92*(.15+.9*rnd(i,7))-34*q),r1:105});L_.clock.hang([-15,-2,44-13*q],q,{s:1.5,ph:1});L_.cake.hang([-10,8,66-16*q],q,{s:1.6,ph:3});L_.bike.hang([-24,2,70-15*q],q,{s:1.6,ph:5});birds(q,[10,30,34,2]);lit([-14,4,34-10*q],26,130)}});
// three of them, one after the other
{const C=A(v_cork,['77_29',1,9,{v:.8}],1.2,.6,-.45,{go:.3});
s('gold',1.32,{say:[['m3a',.03]],fx:[['tick',.0,1.2],['tick',.5,1.],['tick',1.,1.]],cam:(q,u)=>({p:mix([-2.0,-8.6,3.0],[-1.4,-7.2,3.0],eio(u)),q:[.3,0,2.7],lens:33,f:[-.1,-2.2,2.6],ap:.42}),
 set:q=>{night();L_.clock.hang([-.75,-2.6,3.25+2.6*(1-eo(q/.75))],q,{s:.62,sw:.13*Math.exp(-q),spin:.6,ph:.4});field(q,{n:34,r0:26});F2(v_cork,'a',t=>M(C(t),{f:AWE,look:[-.7,-2.6,2.3],lw:.85}),q);lit([0,-1.5,2.6],6)}});
const P2=A(v_thim,['79_69',.4,9,{v:.5}],-1.0,.6,.3,{go:.4});
s('music',1.35,{say:[['m3b',.03]],fx:[['mbox',.0,1.3]],wi:.5,cam:(q,u)=>({p:mix([2.6,-7.6,2.2],[1.4,-6.9,2.9],eio(u)),q:mix([0,0,3.0],[-.1,0,3.1],u),lens:33,f:[.1,-2,2.9],ap:.42}),
 set:q=>{night();L_.mbox.hang([.75,-2.2,3.35+2.4*(1-eo(q/.7))],q,{s:.55,sw:.10*Math.exp(-q),spin:.25,rot:.2});field(q,{n:34,r0:26,ph:1});F2(v_thim,'a',t=>M(P2(t),{f:{...HAP,op:.1},look:[.7,-2.2,2.4],lw:.7}),q);lit([0,-1.2,2.8],6)}});
const W3=A(v_wool,['79_70',.3,9,{v:.6}],1.75,.8,-.45,{go:.3}),P3=A(v_peg,['79_69',1,9,{v:.8}],-1.6,.4,.5,{go:.3});
s('cake',2.85,{say:[['m3c',.03]],fx:[['fire',.2,.7],['chime',.0,.6],['gulp',1.7,.8]],cam:(q,u)=>({p:mix([-3.2,-8.2,4.4],[1.8,-7.2,3.5],eio(u)),q:mix([0,0,3.0],[0,0,2.9],u),lens:lerp(29,33,u),f:[0,-2,3],ap:.38}),
 set:q=>{night({key:40});L_.cake.hang([0,-2.2,4.05+2.6*(1-eo(q/.8))],q,{s:.62,sw:.09,spin:.5});field(q,{n:34,r0:26,ph:2});const c=F.glow(0,[0,-2.4,3.4],3,'#ffb040',.45);F2(v_wool,'a',t=>M(W3(t),{f:t>1.5?{...HAP,op:.05}:AWE,look:[0,-2.2,2.8],lw:.7}),q);F2(v_peg,'a',t=>M(P3(t),{f:t>1.6?{...JOY,op:.3}:AWE,look:[0,-2.2,2.8],lw:.75}),q);lit([0,-1.2,3],6);U.al.value.set(0,4.6,2,1.2);U.alc.value.set(1,.6,.2)}});}
// just above the grass
s('stop',2.1,{say:[['m4',.03]],fx:[['whoosh',.05,.6],['tight0',.72,.8],['swish',.6,.7]],cam:(q,u)=>({p:mix([-4.2,-10.4,1.25],[-2.6,-9.6,.95],eio(u)),q:mix([0,0,2.6],[0,0,1.7],eio(u)),lens:27,f:[.2,-3.6,1.5],ap:.30}),
 set:q=>{night();const z=(d,h)=>h+14*max(0,1-(q+d)/.8)**1.5-.35*bump(q,.78-d,.5);L_.cake2.hang([-2.6,1.6,z(.0,2.95)],q,{s:.66,sw:.06,ph:2});L_.clock.hang([1.6,-3.4,z(.05,2.75)],q,{s:.68,sw:.10,ph:1});L_.mbox.hang([4.8,3,z(-.05,2.95)],q,{s:.66,sw:.08,ph:3});L_.bike.hang([-1.2,9,z(-.1,3.5)],q,{s:.8,sw:.06,ph:4});field(q,{n:50,r0:22,s:1.2});birds(q);lit([.5,-1,2],9)}});
s('wait',1.45,{say:[['m4b',.05]],fx:[['tick',.0,1.],['tick',.55,1.],['tick',1.1,1.],['drone',0,.9]],cam:(q,u)=>({p:mix([1,-23,32],[1,-21,26],u),q:mix([.5,6,0],[.5,8,0],u),lens:26,foc:34,ap:.12}),
 set:q=>{night();field(q*.35,{n:72,r0:5,r1:62,c:[0,8],s:1.25});lit([0,8,2],34,120)}});
// every child knows
{const X=[[wren,-4.6,['79_69',1.0,9,{v:1.}]],[june,-1.4,['49_02',4.0,9,{v:1.1}]],[v_peg,1.6,['79_69',4.4,9,{v:1.}]]],Pl=X.map(([h,x,c],i)=>A(h,c,x,-2+.6*i,[.1,0,-.2][i],{go:.3}));
s('rule',1.72,{say:[['m5',.03]],fx:[['hop',.2,.7],['hop',.7,.7],['giggle',.1,.9],['ding',1.18,1.2]],cam:(q,u)=>({p:mix([-6,-13.5,3.0],[-1.4,-12.4,3.0],eio(u)),q:[-1.2,-2,2.7],lens:28,f:[-1.2,-2,3],ap:.3}),
 set:q=>{night();L_.clock.hang([4.0,-5.6,3.0+9*max(0,1-q/1.15)**1.4],q,{s:.68,sw:.08});field(q,{n:40,r0:24});X.forEach(([h],i)=>F2(h,'a',t=>M(Pl[i](min(t,1.18+.04*i)),{f:t<1.2?JOY:{...WD,op:.15},look:t<1.18?[-1,-10,3]:[4.2,-5.4,2.4],lw:t<1.18?.3:.9,sqa:.09*ring(t,1.2+.04*i,4,7)}),q));lit([-1,-3,2.6],8)}});
// and they all walk away, very stiff
const WK=X.map(([h,x],i)=>play(['104_41',3.2+.02*i,9,{v:1.5}],{at:[0,0,0],yaw:0,sc:h.sc,path:t=>[x-1.2-4.2*max(0,t-.45),-2+.6*i-.6*t,-PI/2*ss(t,.18+.05*i,.5+.05*i),0]}));
s('shines',2.1,{say:[['m5b',.02]],fx:[['chime',0,.8],['whistle',.9,.9],['step1',.6],['step1',.95],['step1',1.3],['step1',1.65]],wo:-.5,cam:(q,u)=>({p:mix([-1.6,-13.0,2.8],[-6.4,-12.6,2.9],eio(u)),q:mix([-1.8,-2,2.6],[-6.6,-3,2.6],eio(u)),lens:27,f:[-3,-3,2.8],ap:.25}),
 set:q=>{night();L_.clock.hang([4.0,-5.6,3.0],q,{s:.68,sw:.12,ph:2});field(q,{n:40,r0:24});X.forEach(([h],i)=>F2(h,'a',t=>M(WK[i](t),{f:t<.5?{...WD,op:0}:{up:t>1.0+.2*i&&t<1.45+.2*i?1.1:.55,sm:.1,rd:1,op:.10,bL:.6,bR:.6,asy:.3},look:t<.4?[4.2,-5,2.4]:t>1.0+.2*i&&t<1.45+.2*i?[4,-7,2.6]:[-16,-7,5],lw:.85}),q));lit([-4,-3,2.6],8)}});}
// those who touch them go up
{const C=A(v_cork,['77_08',.8,9,{v:.8}],.4,-1.2,-.2,{go:.3});const T0=.86;
s('goup',2.42,{say:[['m6',.02]],fx:[['tick',0,1.],['click',T0-.06,1.2],['twang',T0,1.2],['reel',T0+.02,1.],['whoosh',T0+.05,1.1],['yell',T0+.05,.9]],cam:(q,u)=>{const k=eio(cl((q-T0)/1.0),2);return{p:mix([-3.0,-10.4,3.2],[-3.4,-12.6,2.2],eio(u)),q:mix([.4,-2,3.7],[.8,3,27],k),lens:lerp(31,24,k),foc:lerp(9,30,k),ap:.2,shk:.28*(q>T0?Math.exp(-(q-T0)*5):0)}},
 set:q=>{night();const up=q<T0?0:-.25*sin(PI*cl((q-T0)/.12))+46*max(0,q-T0-.10)**1.7;const c=[-.5,-3.3,4.05+up];L_.clock.hang(c,q,{s:.62,sw:q<T0?.05:.0,spin:.1});field(q,{n:40,r0:24});
 F2(v_cork,'a',t=>{const u_=t<T0?0:-.25*sin(PI*cl((t-T0)/.12))+46*max(0,t-T0-.10)**1.7;const m=C(min(t,T0));return M(m,{y:m.p[1],x:lerp(m.p[0],-.5,ss(t,T0,T0+.2)),z:u_,f:t<T0-.1?{...AWE,sm:.7}:{...WD,op:1,up:1.4},look:t<T0?[-.5,-3.4,3.0]:[-.5,-12,2+u_],lw:.8,sqa:t>T0?.10:0,L:{w:[-.95,-3.35,3.05+u_],k:ss(t,.35,.75)},R:{w:[-.05,-3.35,3.05+u_],k:ss(t,.4,.8)}})},q);
 if(q>T0+.12){const d=q-T0-.12,z=4.9+7*d-9*d*d;}burst([.2,-1.6,0],q-T0-.06,{n:34,v:5,s:.20,T:1.});dust([.2,-1.6,0],q-T0-.06,{v:4});lit([.2,-2,3+min(up,14)],7)}});
// nobody has ever come back down : only the cork
const W=A(wren,['79_73',1.2,9,{v:.4}],2.6,-1.0,.35),W2=A(v_thim,['79_73',.4,9,{v:.5}],-3.0,1.0,-.3);const zc=q=>{const T=1.45;if(q<T)return .0+17*(1-(q/T)**2);const d=q-T;return d<.42?5.2*d*(1-d/.42)*1.6:d<.62?1.6*(d-.42)*(1-(d-.42)/.2):0};
s('nobody',2.6,{say:[['m6b',.02]],fx:[['wind',0,.9],['cork',1.45,1.1],['cork',1.87,.8],['cork',2.07,.5]],cam:(q,u)=>({p:mix([.2,-9.6,1.5],[.2,-8.8,1.3],u),q:mix([.4,3,19],[.1,-1,1.9],eio(cl((q-.35)/1.1),2.2)),lens:lerp(23,30,eio(u)),foc:lerp(30,8,ss(q,.6,1.3)),ap:.25}),
 set:q=>{night({key:44});field(q,{n:36,r0:26});string([-.5+.5*sin(q),-3,60+30*q],[-.5,-3,400],.05);CORK.at([-.2+.25*ss(q,1.45,2.1),-1.6,.05+zc(q)],[q<2.07?q*7:PI/2,q<2.07?q*3:0,.6],.9);F2(wren,'a',t=>M(W(t),{f:t<1.5?{...AWE,op:.2}:{...FEAR},look:t<1.35?[-.4,-3,30-20*t]:[-.1,-1.6,.6],lw:.9,hmax:1.4}),q);F2(v_thim,'a',t=>M(W2(t),{f:FEAR,look:t<1.45?[-.4,-3,30-20*t]:[-.1,-1.6,.6],lw:.8,hmax:1.4,L:{b:[-.4,-1.2,3.7],k:.9},R:{b:[.4,-1.2,3.7],k:.9}}),q);burst([0,-1.6,0],q-1.45,{n:14,v:2.4,s:.13,T:.8});lit([0,-1.4,2.4],7)}});}
