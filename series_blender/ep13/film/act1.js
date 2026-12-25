import*as F from'./film.js';const{s,H,HO,HA,HB,K,F2,KN,M,play,night,dawn,room,lit,row,gran,burst,smoke,lips,ss,lerp,cl,mix,add,eo,ei,eio,bump,ring,curve,nz,rnd,U,G,yawTo,gait}=F;const{sin,cos,PI,abs,min,max}=Math;
const A=(h,L,x,y,yaw,o={})=>play(L,{at:[x,y,o.z??0],yaw,sc:h.sc,...o});const KS=14.4/2.2,KP=(L,x,y,yaw,o={})=>play(L,{at:[x,y,0],yaw,sc:KS,...o});
const WD={up:1.3,lo:0,bL:.9,bR:.9,bt:.5,op:.35,rd:.9,pu:.55},SM={up:.95,sm:.9,bL:.5,bR:.5},FEAR={up:1.25,bL:.7,bR:.7,bt:.9,sm:-.4,pu:.6};
{const h=H.v_pan,d=(y=>y)(0),P=u=>[1.2-.6*cl(u/24),13+u,0,PI];
s('wave',1.72,{say:[['m1',.12]],fx:[['run',.0],['run',.7],['wind',0,.6],['whoosh',.1,.8]],cam:(q,u)=>{const k=eio(u,2.2);return{p:mix([4.5,-9,5.2],[7.2,33.4,4.9],k),q:mix([-.5,46,33],[.4,38.8,4.5],eio(cl(u*1.05),2)),lens:lerp(19,33,k),foc:lerp(26,8,k),ap:.25,mb:.7}},
 set:(q,u)=>{night();row({br:.012*sin(q*2)},{},{});smoke([[[3.4,47,29],10,.35],[[-20,44,33],10,.3],[[22,44,26],10,.3]],q+3);F2(h,'a',t=>({...gait(h,P,1+25.4*ss(t/1.72,-.12,1.02),{run:1,stride:3.6}),f:SM}),q);lit([1,30,3],14)}});}
{const h=H.v_pan,g=H.pa,B=A(h,['141_16',.15,9,{v:.9}],.7,37.0,PI-.25),I=A(h,['79_73',.0,9,{v:.35}],.7,37.6,PI),Pa=A(g,['104_53',.25,1.1,{v:1.}],0,42.6,0,{end:[-.1,39.6],T:.75}),kn=[.40,.64,.88];
s('tap',2.3,{fx:[['knock1',.40],['knock1',.64],['knock1',.88],['door',1.18],['pop',1.42,.6]],cam:(q,u)=>({p:mix([7.2,33.4,4.9],[9.4,37.4,4.9],eio(cl(u*1.6))),q:mix([.4,38.8,4.5],[.2,38.7,4.9],ss(u)),lens:33,f:[.4,38.6,5],ap:.3}),
 set:q=>{night();const op=eo((q-1.18)/.22,2);row({open:op*.92,lid:.0});const k=kn.reduce((a,t)=>a+bump(q,t-.10,.17),0);F2(h,'a',t=>{const kk=kn.reduce((a,x)=>a+bump(t,x-.10,.17),0),w=1-ss(t,1.15,1.4);const f=t<1.3?I(t):F.MC.mixM(I(t),B(t-1.3),ss(t,1.3,1.6));return M(f,{x:f.p[0],R:{w:[.35,40.35-.75*(1-kk),4.55],k:w},f:t>1.3?{...SM,op:.4,sm:1}:SM,look:[0,40,t>1.3?6.2:4.8],lw:.6,sqa:-.02*kk})},q);
 if(q>1.12)F2(g,'a',t=>M(Pa(max(0,t-1.12)),{f:{up:1,sm:.9,bL:.6,bR:.6,op:.15},look:[.7,37,5.2],lw:.7}),q);lit([0,38,4],7)}});
// the fourth knock, on his belly
const I2=A(h,['79_73',.2,9,{v:.3}],.5,37.15,PI),FL=A(h,['90_18',.45,2.4,{v:1.0}],.5,36.9,PI),P2=A(g,['79_73',.0,9,{v:.35}],-.1,39.5,0);const SL=1.52;
s('four',2.72,{say:[['m2',.04],['m3',1.16]],fx:[['knockb',.62,1.1],['stare',.75,.7],['slam',SL,1.2],['clang',SL+.06,1.],['land',SL+.75],['powder',SL+.8]],cam:(q,u)=>{const z=q<SL?ss(q,.55,1.3):1;return q<SL?{p:mix([8.6,35.2,5.0],[5.4,34.4,5.4],z),q:mix([.2,38.3,4.8],[.0,39.0,5.3],z),lens:lerp(34,42,z),f:[0,39,5.4],ap:.35}:{p:mix([6.6,32.2,4.4],[6.2,31.6,3.9],eo((q-SL)/.8)),q:mix([.3,38.2,4.4],[.6,36.6,2.6],ss(q,SL+.2,SL+.9)),lens:31,f:[.5,37,3],ap:.25,shk:.34*Math.exp(-(q-SL)*6)}},
 set:q=>{night();const op=q<SL?.92:.92*(1-eo((q-SL)/.09,1));row({open:op,by:0,br:.05*bump(q,SL+.05,.35),lid:q>SL?bump(q,SL+.5,.3):0});const kk=bump(q,.52,.2);
 F2(h,'b',t=>{if(t<SL+.03)return M(I2(t),{R:{w:[.0,38.55-.7*(1-bump(t,.52,.2)),3.9],k:1-ss(t,.8,1.05)},f:t<.9?{...SM,op:.2}:{...SM,sm:.5-1*ss(t,1,1.3),bL:.8,bR:.8,up:1.15},look:[0,39.4,6.1],lw:.7});return M(FL(t-SL-.03),{f:{up:0,op:.5,rd:1,sm:-.5,noblink:1},sqa:.05})},q);
 if(q<SL+.03)F2(g,'b',t=>M(P2(t),{f:t<.62?{up:1,sm:.9,bL:.5,bR:.5}:{...WD,op:.1+.35*ss(t,.62,.8),up:1.35,sm:-.3},look:t<.95?[.4,37,lerp(5.2,3.7,ss(t,.62,.75))]:[.4,37.2,5.3],lw:.75,sqa:.06*ring(t,.62,4,7)}),q);
 if(q>SL+.02){const d=q-SL-.02,z=4.9+3.2*d-9*d*d,zz=max(.05,z);}
 if(q>SL)burst([.4,37.6,1.0],q-SL-.72,{n:34,v:5,up:.7,s:.26});lit([0,37.5,4],8)}});}
// it comes : the foot
{const P=KP(['74_01',.45,9,{v:.95}],-2.5,38,.06),h=H.v_sock,R1=A(h,['77_01',.0,9,{v:.5}],4.2,17.5,PI-.5),R2=A(h,['127_25',.0,9],4.2,17.5,.95);
s('mid',1.75,{say:[['m4',.08]],fx:[['stomp',.52,1.3],['stomp',1.38,1.1],['gasp',.62,.8],['run',.85],['cold',0,.8]],cam:(q,u)=>({p:[1.4,8.6,1.5],q:mix([.2,24,4.6],[-.4,24,13.5],eio(cl((q-.35)/1.1),2)),lens:21,foc:11,ap:.2,shk:.5*Math.exp(-abs(q-.56)*9)*(q>.5?1:0)+.4*(q>1.38?Math.exp(-(q-1.38)*7):0)}),
 set:q=>{night({key:40});row();KN(t=>[P(t),{dark:1,look:[1,8,3],lw:.55}],q);const fz=K.L.map(l=>l.f.position);F2(h,'a',t=>t<.72?M(R1(t),{f:t>.55?WD:{up:.8}, look:t>.5?[-2,30,14]:[-3,30,3],lw:.8,sqa:.08*ring(t,.56,4,6)}):M(R2(t-.72),{f:{...WD,op:.9}}),q);burst([-1.5,27,0],q-.54,{n:44,v:8});lit([1,24,6],16)}});}
// it walks : over the square, along the windows
{const P=play(['104_41',3.2,9,{v:1.9}],{at:[0,0,0],yaw:0,sc:KS,path:t=>[lerp(-25,9,t/1.95),24,PI/2-.10,0]});
s('walk1',1.95,{say:[['m5',.04]],fx:[['stomp',.35,.9],['stomp',1.05,.9],['stomp',1.72,.9],['whoosh',.1,.5]],wo:.7,cam:(q,u)=>({p:mix([-13,-1,2.2],[3,-3,2.6],u),q:mix([-21,24,14.0],[8,24,14.0],u),lens:20,foc:26,ap:.15,shk:.10}),
 set:q=>{night();row({gz:[-1+q,0]});KN(t=>[P(t),{dark:1,look:[P(t).p[0]+14,40,9],lw:.7,wind:[-5,0]}],q);lit([-10,28,10],26,120)}});
const Q=KP(['74_01',.45,9,{v:1.1}],-3.2,31,.04),o=H.v_owl,O1=A(o,['127_19',.0,9,{v:1.0}],-1.0,26,.05);
s('walk2',1.98,{fx:[['stomp',.30,1.1],['stomp',1.02,1.2],['squeak',.55,.8],['run',.1],['run',.8],['stomp',1.7,1.1]],wi:-.7,cam:(q,u)=>({p:mix([.6,6,1.35],[.8,-7,1.5],u),q:mix([-.6,30,6.6],[-.6,17,7.2],u),lens:22,foc:12,ap:.22,shk:.12+.3*(bump(q,.3,.3)+bump(q,1.02,.3)+bump(q,1.7,.3))}),
 set:q=>{night();row();const p=Q(q).p;KN(t=>[Q(t),{dark:1,look:[0,Q(t).p[1]-16,2],lw:.7}],q);F2(o,'a',t=>({...gait(o,u=>[.9+.9*sin(u*.35)+u*.17,17-u,0,.32*cos(u*.35)],12.5*t,{run:1,stride:3.6,amp:1.1}),f:{...WD,op:1,rd:.2,sm:-.6},L:[-1.5,-.3,5.2+.3*sin(t*22)],R:[1.5,-.3,5.2-.3*sin(t*22)]}),q);burst([-2.6,p[1]-7,0],q-1.0,{n:30,v:6});lit([0,p[1]-10,6],16)}});}
// one house disappears
{s('gone',2.68,{say:[['m6',.02]],fx:[['wind',0,.9],['suck',1.32,1.2],['pop',1.66,1.3],['bird',2.2,.5]],cam:(q,u)=>({p:mix([10,-4,6.5],[13,8,6],eio(u)),q:mix([9,44,13],[14.5,43,9],eio(u)),lens:27,foc:42,ap:.12,shk:.12*bump(q,1.3,.5)}),
 set:q=>{night({snow:1});const k=cl((q-1.30)/.36),g=k<1;row({lid:bump(q,2.12,.24),gz:[1,-.2],pu:0},{},g?{st:-.96*k**3+.12*sin(k*PI),br:.35*k*sin(k*PI),z:0,twist:0,yaw:-.36+k**3*2.2,x:18,y:43}:0);U.sq4.value.set(18,43,5.6,q>1.62?1:0);if(q>1.6)burst([18,43,1],q-1.62,{n:60,v:12,up:1.1,s:.4,ps:2.6,T:1.3});lit([14,40,6],20,120)}});}
// the walls, the roof, the family
{const F3=[['v_red',15.9,42.6,-.1,['13_04',1,9]],['v_twin',18.6,41.2,.0,['79_73',.5,9]],['v_smith',20.6,43.0,-.4,['13_04',5,9]]];const fam=F3.map(([n,x,y,w,c])=>[H[n],A(H[n],[c[0]=='13_04'?'79_73':c[0],c[1]*.3,9,{v:.5}],x,y,w)]);
s('parts',2.86,{say:[['m7a',.04],['m7b',.98],['m7c',1.86]],fx:[['pop',.30,1.2],['pop',1.22,1.2],['slidew',1.2,.8],['pop',2.12,1.3],['flop',2.42],['flop',2.50],['flop',2.60]],cam:(q,u)=>({p:mix([8,19,6.4],[11.5,24,4.4],eio(u)),q:mix([18,43,11],[18.2,42,4.8],eio(cl(u*1.15))),lens:29,foc:22,ap:.2,shk:.12*(bump(q,.3,.2)+bump(q,1.22,.2)+bump(q,2.12,.2))}),
 set:q=>{night();row({},{},q<1.24?{cut:q>.30?[11.5,99]:undefined,st:q<.3?-.05*bump(q,.1,.25):0,up:0,z:q>.95?.0:0}:0);U.sq4.value.set(18,43,5.6,1);
 if(q>=1.24&&q<1.7)HB.set({x:18,y:43,yaw:-.36+(q-1.24)*3,z:(q-1.24)**2*220,cut:[11.5,99]});
 if(q>.3&&q<2.13)fam.forEach(([h,f],i)=>F2(h,'a',t=>M(f(t),{f:t<.75?{up:.9,sm:.4}:t<1.3?{...WD,op:.15}:{...WD,up:1.3},look:t<.8?[11,24,4.4]:t<1.4?[18+i-1,42,22]:[11,24,4.6],lw:.8,sqa:.07*ring(t,.32+.05*i,4,6)}),q));
 if(q>2.13){[[15.9,42.6],[18.6,41.2],[20.6,43]].forEach(([x,y],i)=>{const d=q-2.13-i*.05,z=max(.12,4+1*d-16*d*d);if(i<1)F.SLIP.at([x,y,z],[z>.2?d*9:0,0,.6],1.25);else if(i<2)F.PAN.at([x,y,z],[z>.2?d*7:0,0,1],1)});}
 if(q>.3)burst(q<1.22?[18,43,5]:q<2.12?[18,43,13]:[18,42,3],q<1.22?q-.3:q<2.12?q-1.22:q-2.12,{n:22,v:8,s:.22,T:.7,pa:1.2,ps:2.2});lit([18,42,5],12)}});}
// in the morning : a clean square
{const L=[['v_quilt',12.2,39.0,-2.0,['77_01',.6,9,{v:.9}]],['v_mud',22.6,37.0,2.4,['79_73',.2,9,{v:.8}]],['v_bald',24.4,42.0,1.7,['02_06',.4,9,{v:1.1}]],['v_braid',12.0,43.4,-1.5,['22_04',.4,9]],['v_mask',13.6,35.6,-2.6,['56_02',3.0,9,{v:1.2}]]].map(([n,x,y,w,c])=>[H[n],A(H[n],c,x,y,w)]),o=H.v_owl,O=A(o,['90_17',2.25,9,{v:1.0}],17.2,39.4,.5),O0=A(o,['16_01',.3,9],15.4,35.2,PI-.3,{end:[17.2,39.4],T:.95});
s('morn',3.58,{say:[['m8',.04]],fx:[['bird',.1,.8],['mur',.2,.7],['hop',.9,.8],['slip',1.55,1.],['flop',2.15,1.2],['giggle',2.5,.8]],cam:(q,u)=>{const a=-1.9+.42*eio(u),r=lerp(3,13.5,eio(u)),z=lerp(31,8.6,eio(u,2.2));return{p:[18+r*cos(a),43+r*sin(a)*.95,z],q:mix([18,42.6,0],[18,41,2.6],eio(u)),lens:lerp(26,27,u),foc:lerp(33,15,u),ap:.15}},
 set:q=>{dawn();row({pu:0,lid:.25},{lid:.1},0);U.sq4.value.set(18,43,5.6,1);L.forEach(([h,f],i)=>F2(h,'a',t=>M(f(t),{f:i==1?{...WD,op:.2}:i==0?{up:1,bL:.8,bR:-.1,bt:.3}:{...FEAR,up:1},look:t>1.75&&t<3.4?[17.4,39,1.2]:i==2?undefined:[18,43,.2],lw:.7}),q));
 F2(o,'a',t=>t<.95?M(O0(t),{f:SM}):M(O(t-.95),{f:t<1.6?{...SM}:{...WD,op:t<2.1?.9:.2,up:t>2.2?.9:1.3}}),q);if(q>2.05)burst([17,39,0],q-2.08,{n:12,v:3,s:.18,up:.5,pa:.5});lit([18,41,2],13)}});}
// so we lock the doors
{const a=H.v_mask,b=H.v_smith,c=H.pa;const Pa=u=>[-21+u*.27,24+u,0,PI-.27],Pc=u=>[7-u*.42,20+u,0,PI+.40];const D=A(b,['127_23',.05,9,{v:1.0}],15.4,31.5,PI-.25,{end:[17.2,37.0],T:.95});
s('lock',1.5,{say:[['m9a',.02]],fx:[['run',0],['run',.55],['slam',.62,1.],['slam',.98,1.],['slam',1.27,1.2],['latch',1.36]],cam:(q,u)=>({p:mix([-12,14,4.4],[9,13,4.2],eio(u)),q:mix([-17,42,5.5],[14.5,42,5],eio(u)),lens:27,foc:26,ap:.15,mb:.8,shk:.12}),
 set:q=>{night({lo:.9});const cd=(t0)=>q<t0?1-.0:1-eo((q-t0)/.10,1);row({open:cd(.98)*.95},{open:cd(.62)*.95},{open:cd(1.27)*.95});if(q<.66)F2(a,'a',t=>({...gait(a,Pa,4+24*t,{run:1,stride:4}),f:{...WD,op:.8}}),q);if(q<1.0)F2(c,'a',t=>({...gait(c,Pc,.5+22*t,{run:1,stride:4}),f:{...WD,op:.6}}),q);F2(b,'a',t=>M(D(max(0,t-.35)),{f:{...WD,op:.9}}),q);if(q>1.27)b.show(false);if(q>.98)burst([0,40,.4],q-1.0,{n:14,v:4,s:.2,pa:.5});lit([0,34,3],22,120)}});}
