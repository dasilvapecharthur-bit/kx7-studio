import*as F from'./film.js';const{s,stag,hop,V,U,G,T,H,LB,LW,HF,NOTE,MORE,HEAP,PEN,INK,HSE,nite,fireL,dayL,lit,crowd,vap,mouth,F2,lips,gait,mix,eio,eo,ei,ss,lerp,cl,nz,rnd,PUF,CRO,add,w2,yawTo,clock,CITY,see}=F;import{DX,WST,EST,PO,steps,doors}from'./act1.js';import{flying,crumbs,seat}from'./act2.js';import{PB2,ringP,desk}from'./act3.js';const{sin,cos,PI,abs,min,max,floor,exp,hypot}=Math;
const SAD={up:1.2,bL:.9,bR:.9,bt:.9,sm:-.45,op:.1,tear:.9};
const B=[0,-10];const glowK={rimc:'#ffb060'};
const boy=(o={})=>({x:B[0],y:B[1],z:0,yaw:0,L:[-.85,-.5,2.7],R:[.85,-.5,2.7],br:1.9,brs:3.8,f:{...SAD},...o});
// everyone has moved aside : an aisle to the south
const aisle=(t,o={})=>crowd(t,{face:o.face??((k,x,y)=>[0,-30]),ex:o.ex??'stare',mode:o.mode??(()=>0),w:o.w??2.8,hs:[[0,-10,o.r??4],[0,-15,4],[0,-20,4],[0,-25,4],[0,-30,4],...(o.hs??[])],move:o.move});
// 43 : nobody laughed anymore
s('nolaugh',1.52,{say:[['m12a',.0]],fx:[['wind',0,.9]],set(t){nite({lo:.9,key:60,rim:60,...glowK});F2(H.mayor,'',q=>({x:-4.2,y:-8,yaw:.5,L:[-.9,-.5,2.6],R:[.35,-1.15,3.8],h0:.22,look:q<.8?undefined:[0,-10,3.8],lw:.7,f:{...SAD}}),t);F2(H.girl,'',q=>({x:-1.6,y:-7.6,yaw:.2,L:[-.35,-1.1,4.0],R:[.35,-1.1,4.0],h0:q>.6?.28:0,look:q<.6?[0,-10,4]:undefined,f:{...SAD,up:.7}}),t);F2(H.baker,'',q=>({x:1.6,y:-7.4,yaw:-.1,L:[-.6,-1.1,3.0],R:[.6,-1.1,3.0],h0:.30,h2:-.10*sin(q*2),f:{...SAD,up:.5}}),t);F2(H.broa,'',q=>({x:4.6,y:-8,yaw:-.4,look:[6.8,-8,4.6],lw:.6,R:[1.9,-.4,3.6],f:SAD}),t);F2(H.brob,'',q=>({x:7.0,y:-8,yaw:-.5,h0:.3,f:{...SAD,up:.4}}),t);crowd(t,{hs:[[-4,-8,2.6],[-1.6,-7.6,2],[1.6,-7.4,2.6],[4.6,-8,2.6],[7,-8,2.6]],face:[0,-12],ex:'cry',mode:k=>k%3?0:6});lit([0,-8,4],8,90,{key:[-3,-6,1.4],rim:[3,5,4]})},
 cam:(t,u)=>({p:[lerp(-5.6,1.6,eio(u,1.2)),-16.2,4.1],q:[lerp(-4.0,2.2,eio(u,1.2)),-8,4.4],lens:36,f:[lerp(-3,2,u),-8.6,4.5],ap:.45})});
// 44 : at the end of the street
s('street',1.52,{say:[['m12b',.0]],fx:[['out',.25,.8],['out',.70,.9],['out',1.12,1]],set(t){const n=[.25,.70,1.12].filter(c=>t>c).length;nite({lo:[.95,.62,.34,.12][n],key:0,rim:0,cy:0,ex:1.65,fog:1.5});aisle(t,{face:()=>[0,-60],w:1.6});CITY.lan=[.55,.36,.18,.0][n];if(t>.95){U.dk.value=1}if(t>.95)F2(H.post,'',q=>PO({x:0,y:-84,yaw:PI,f:{up:1.3,glow:2.4}}),t);lit([0,t>.95?-84:-60,t>.95?7:4],30,160,{rim:[0,-9,5]});F.rim.intensity=t>.95?900:0},
 cam:(t,u)=>({p:[1.1,-14.5-3*u,6.6],q:[0,-80,8.6],lens:lerp(30,44,eio(u,2)),foc:55,ap:.05})});
// 45 : the postman was coming
s('coming',1.52,{say:[['m12c',.0]],fx:[['stepg',.12,1.1],['stepg',.92,1.2]],set(t){nite({lo:.18,key:20,rim:420,rimc:'#ffa050',cy:60,cyc:'#6a94ff',ex:1.7,fog:1.4});F2(H.post,'',q=>({...gait(H.post,d=>[0,-66+d,0,PI],4.2*(q+.3),{stride:3.1}),h0:.12,f:{up:1.0,glow:1.4}}),t);lit([0,-62,6],12,90,{key:[-4,8,2],rim:[3,-9,6],cy:[-6,-3,5]})},
 cam:(t,u)=>({p:[-.9,-47.5+1.0*u,1.1],q:[0,-63+4*u,6.6],lens:27+3*u,f:[0,-61+4*u,6],ap:.2,shk:.05*(exp(-abs(t-.15)*7)+exp(-abs(t-.95)*7))})});
// 46 : through the whole crowd
s('through',2.12,{sub:2,say:[['m13a',.0]],fx:[['stepg',.2,1.1],['stepg',1.0,1.1],['stepg',1.75,1.1],['heart',.1,.8]],set(t){nite({lo:.42,key:46,rim:240,rimc:'#ffa050',cy:30,ex:1.6});const P=q=>-31+4.6*(q+.1);F2(H.post,'',q=>({...gait(H.post,d=>[0,-31+d,0,PI],4.6*(q+.1),{stride:3.1}),h0:.14,f:{up:1,glow:1.2}}),t);const py=P(t);crowd(t,{ex:'stare',mode:()=>0,w:1.5,hs:[],face:()=>[0,py],move:(k,x,y,q)=>{const e=ss((py+9-y)/7)*4.6,s_=x>=0?1:-1;return[x+s_*max(0,e*(1-abs(x)/9)),y]}});lit([0,py,5],12,90,{key:[-4.5,6,1],rim:[4,-8,6]})},
 cam:(t,u)=>({p:[lerp(2.6,3.4,u),-13.2+1.0*u,1.7],q:[-.1,-31+4.6*t+.8,lerp(5.6,7.4,u)],lens:26,f:[0,-29+4.6*t,6],ap:.2,shk:.03})});
// 47 .. : he bends
const PM=[0,-16.6];
const bend=(q,k,o={})=>PO({x:PM[0],y:PM[1],yaw:PI,sx:.05+.80*k,hz:-.10-.95*ss(k*1.3-.3),hy:-.10*k,h0:-.05-.18*k,fL:{b:[-.52,-.55-.45*k,0]},fR:{b:[.50,.35+.65*k,.06*k],p:.75*k},L:[-1.25,-.6-.4*k,2.3-.6*k],R:[1.25,-.6-.4*k,2.3-.6*k],f:{up:1,glow:1.1,gy:-.3},...o});
const bLook=(z,o={})=>boy({look:[0,PM[1]+3.4,z],lw:.9,L:[-.45,-.95,3.0],R:[.45,-.95,3.0],...o});
const bk=(a,b,d)=>q=>lerp(a,b,eio(cl(q/d),2));
s('b1',1.12,{say:[['m13b',.0]],fx:[['leather',0,1]],set(t){nite({lo:.5,key:70,rim:150,...glowK,ex:1.6});const k=bk(.0,.32,.95);F2(H.post,'',q=>bend(q,k(q)),t,{pre:2});F2(H.boyi,'',q=>bLook(9.5-2*q),t);aisle(t,{w:4,face:()=>[0,-13]});lit([0,-13.4,4.4],10,90,{key:[-6,.5,2.4],rim:[5,2.6,5]})},
 cam:(t,u)=>({p:[-14.6+1.6*u,-11.8,2.8],q:[0,-13.1,5.4],lens:29,f:[-1,-14,5],ap:.2})});
s('b2',.92,{say:[['m13c',.0]],fx:[['leather',0,1]],set(t){nite({lo:.5,key:44,rim:130,...glowK,ex:1.6});const k=bk(.32,.62,.8);F2(H.post,'',q=>bend(q,k(q),{h0:-.30,f:{up:1.05,glow:1.3,gy:-.5}}),t,{pre:2});CITY.lan=0;aisle(t,{w:3});lit([0,-14.5,6],8,90,{key:[-2.6,4.6,-2],rim:[3.5,-3.5,4]})},
 cam:(t,u)=>({p:[.5,-10.1,3.5],q:[0,-14.6,lerp(8.2,6.9,u)],lens:30,f:[0,-13.6,7],ap:.22})});
s('b3',.95,{say:[['m13d',.0]],fx:[['leather',0,1],['snowc',.45,.9]],set(t){nite({lo:.5,key:60,rim:120,...glowK,ex:1.6});const k=bk(.62,.86,.8);F2(H.post,'',q=>bend(q,k(q)),t,{pre:2});F2(H.boyi,'',q=>bLook(6-1.4*q,{sx:-.10}),t);aisle(t,{w:2.6,face:()=>[0,-13]});lit([0,-12,3.6],7,90,{key:[4.6,2.0,1.6],rim:[-3.5,-3.5,4]})},
 cam:(t,u)=>({p:[7.4-.6*u,-5.6,4.4],q:[-.2,-11.8,lerp(4.7,4.3,u)],lens:33,f:[0,-10.4,4.2],ap:.32})});
s('hat',2.02,{say:[['m13e',.0]],fx:[['leather',0,.8],['soft',1.18,1.2],['drone',1.2,.8]],set(t){nite({lo:.55,key:64,rim:36,...glowK,ex:1.6});const k=bk(.84,1.32,1.2);F2(H.post,'',q=>bend(q,k(q),{hz:lerp(-1.0,-1.78,ss(q/1.2)),hy:lerp(0,.55,ss(q/1.2)),px:.72*ss(q/1.15),sx:lerp(.75,1.12,ss(q/1.15)),h0:.42*ss(q/1.1)-.1,fL:{b:[-.5,.2,0]},fR:{b:[.5,1.2,.1],p:1},L:{w:[1.9,-13.6,.5],k:ss(q/.9)*.9},R:{w:[-1.9,-13.6,.5],k:ss(q/.9)*.9}}),t,{pre:2});F2(H.boyi,'',q=>bLook(4-1.6*ss(q),{h0:.05}),t);crumbs([0,-12.4,.1],t-1.2,30);aisle(t,{w:3.6,face:()=>[0,-13]});lit([0,-12.6,3],8,90,{key:[-5,1.2,2],rim:[4,-3.5,4.4]})},
 cam:(t,u)=>({p:[-12.2+1.2*eio(u),-10.8-.4*u,2.2],q:[-.0,-12.7,lerp(3.8,2.5,eio(u))],lens:31+3*u,f:[-1,-12.6,3],ap:.28})});
const down=(o={})=>PO({x:0,y:-16.6,yaw:PI,hz:-1.24,hy:.12,sx:.62,fL:{b:[-.46,1.12,.10],p:1.05},fR:{b:[.46,1.12,.10],p:1.05},h0:-.55,L:[-1.0,-1.0,1.4],R:[1.0,-1.0,1.4],f:{up:.95,glow:1},...o});
export{down};
// 51 : is it time ?
const say=(t,h,w)=>{const m=lips(w)(t);if(!m)return;h.F={...h.F,op:max(h.F.op,m.op)};F.redraw(h,t)};
s('time',2.48,{say:[['k3',.28]],fx:[['heart',.05,1],['heart',1.2,1]],set(t){nite({lo:.6,key:60,rim:90,...glowK,ex:1.6});F2(H.post,'',q=>down({h2:.05*sin(q)}),t,{pre:2.5});F2(H.boyi,'',q=>boy({look:[0,-13,q<.2?2.6:4.6],lw:.85,sx:-.05,L:[-.40,-.95,2.9],R:[.40,-.95,2.9],h0:-.04*F.talk('k',q),f:{...SAD,up:1.05,op:0}}),t);say(t,H.boyi,'k');aisle(t,{w:3,ex:'cry'});vap([[...mouth(H.boyi),1.5,.6]],t);lit([0,-10.4,4],4.5,90,{key:[-2.6,-3.4,.8],rim:[2.6,3.6,2.6]})},
 cam:(t,u)=>({p:[4.1-.3*u,-14.6+.3*u,4.3],q:[0,-10.0,4.0],lens:46+5*u,f:[0,-10.6,4.2],ap:.5})});
// 52 : in his hand
const HP=[.55,-11.9,3.5];
s('inhand',2.02,{say:[['m13f',.0]],fx:[['leather',.1,.6],['paper',.75,.8]],set(t){nite({lo:.65,key:74,rim:90,...glowK,ex:1.6});const k=q=>eio(cl((q-.15)/.8),2);F2(H.post,'',q=>down({R:{w:[lerp(-1.9,HP[0],k(q)),lerp(-14.8,HP[1]-.55,k(q)),lerp(1.6,HP[2]-.62,k(q))],k:.9},h0:-.55}),t,{pre:2.5});{const h=H.post.hand(1);NOTE.at([h.x,-h.z+.40,h.y+1.18],[.20+.03*sin(t*3),0,PI],.86)}F2(H.boyi,'',q=>boy({x:-1.3,y:-9.8,yaw:-.35,look:[.3,-12.4,3.9],lw:.8}),t);aisle(t,{w:4,ex:'stare',r:5});lit([.3,-11.9,3.6],5,90,{key:[2.4,4.6,2.0],rim:[-3,-3,3.4]})},
 cam:(t,u)=>({p:[lerp(1.8,.9,eio(u,1.4)),lerp(-3.6,-4.8,u),4.7],q:[lerp(.0,.3,u),-12.3,4.6],lens:32+5*u,f:[.3,-12.1,4],ap:.3})});
s('open',1.02,{say:[['m13g',.0]],fx:[['paper',.05,1]],set(t){nite({lo:.7,key:60,rim:60,...glowK,ex:1.6});F2(H.post,'',q=>down({R:{w:[HP[0],HP[1]-.55,HP[2]-.62],k:.9},h0:-.62,f:{up:.75,glow:1.1,gy:-.5}}),t,{pre:2.5});{const h=H.post.hand(1);NOTE.at([h.x,-h.z+.40,h.y+1.18],[.18+.03*sin(t*3),0,PI+.05],.86)}aisle(t,{w:3,r:5});lit([.3,-12.4,3.6],4,90,{key:[-1.6,4.4,1.6],rim:[3,-3,3]})},
 cam:(t,u)=>({p:[.2+.2*u,-6.6-.6*u,4.5],q:[.5,-12.2,4.45],lens:48+6*u,f:[.5,-11.6,4.4],ap:.4})});
// 53 : I had written one for him, too
s('forhim',1.92,{say:[['m14a',.0]],fx:[['fire',0,.8],['scratch',.1,1],['scratch',1.0,.7]],set(t){fireL({lo:.9,key:56,rim:110});desk(t,{wr:q=>q<1.1,p:q=>({f:{up:.75,sm:q>.5?.55:.2,bL:.4,bR:.4,lo:.25,bl:.8},look:q<1.1?[499.9,2.1,2.9]:[500,-3,4.6],h1:.12})});NOTE.at([499.95,2.25,2.99],[-PI/2,0,PI+.06],.80);lit([500,2.6,3.4],5,40,{key:[-1.4,-2.6,2.0],rim:[.6,2.6,.2],cy:[2.6,-2.4,1.4]})},
 cam:(t,u)=>({p:[499.2+.5*u,lerp(-1.6,-2.2,u),lerp(6.2,5.2,eio(u))],q:[500,3.3,3.7],lens:38+4*u,f:[500,3.2,4],ap:.35,hs:.6})});
// 54 : what it said
s('note',3.72,{say:[['m14b',.05],['m14c',2.62]],fx:[['paper',.0,.7],['wind',0,.6]],set(t){nite({lo:.8,key:90,rim:80,...glowK,ex:1.6});F2(H.post,'',q=>PO({x:0,y:-16,yaw:PI,h0:.32,sx:.15,hz:-.1,L:{w:[.95,-14.05,7.35],k:.95},R:{w:[-.95,-14.05,7.35],k:.95},eL:.5,eR:.5}),t,{pre:2});CITY.lan=0;NOTE.at([0,-14.1,8.15+.03*sin(t*1.7)],[-.12+.02*sin(t*2.1),.02*sin(t*1.3),0],1.30);H.post.p.h.visible=false;H.post.bm.visible=false;aisle(t,{w:2.4,ex:'cry',r:5.5,face:()=>[0,-16]});lit([0,-14,8],5,90,{key:[-1.2,-3.8,2.6],rim:[3,4,3]})},
 cam:(t,u)=>({p:[.25-.3*u,-18.0+.55*eio(u,1.4),8.9-.2*u],q:[0,-14.1,8.05],lens:34+4*u,f:[0,-14.1,8.1],ap:.30})});
