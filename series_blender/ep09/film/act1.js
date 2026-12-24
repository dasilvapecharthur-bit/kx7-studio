import*as F from'./film.js';const{s,stag,hop,V,U,G,T,H,BM,GM,FM,mood,nite,fireL,lit,crowd,dance,waltz,vap,mouth,F2,lips,talk,gait,flow,keys,mixP,mix,curve,eio,eo,ei,ss,lerp,cl,nz,rnd,PUF,CRO,SNW,add,w2,yawTo,clock,great,CITY}=F;const{sin,cos,PI,abs,min,max,floor,exp}=Math;
export const PB=[-1.3,-2,0],PM=[1.25,-1.8,0],HH=[-.12,-2.25,2.45];
// boy and mother, side by side, looking at the tower ; hands joined
export const boyS=(o={})=>({x:PB[0],y:PB[1],z:0,yaw:PI,L:{w:HH,k:.9},look:[0,30,20],lw:.6,br:1.7,brs:2.7,...o});
export const momS=(o={})=>({x:PM[0],y:PM[1],z:0,yaw:PI,R:{w:HH,k:.9},look:[0,30,14],lw:.5,...o});
export const duo=[[PB[0],PB[1],1.9],[PM[0],PM[1],2.1]];
export const grip=(o=0,z=0,w=0)=>({L:{b:[-.97-w,-.92-o,5.25+z]},R:{b:[.97+w,-.92-o,5.25+z]},eL:.75,eR:.75});// boy's hands on his mask
const wear=(t,o={})=>BM.wear(H.boy,{t,...o});
export const sit=(x,y,yaw,o={})=>({x,y,z:0,yaw,hz:-.55,fL:{b:[-.45,-1.25,0]},fR:{b:[.45,-1.2,0]},L:[-.62,-1.28,2.92],R:[.66,-1.22,2.92],...o});
// 1 : the waltz
s('waltz',2.95,{sub:2,say:[['m1',.28]],fx:[['snow',0,.6],['steps',.2,.5]],set(t){nite({key:70,rim:110});
  F2(H.twa,'',q=>({...waltz(H.twa,x=>[-1.35+.5*x,-15.1+.55*x],1,q+.0,{b:.35,w:-2.0,look:q<.5?[.4,-19.5,5.4]:undefined}),f:{gx:.2}}),t);F2(H.twb,'',q=>waltz(H.twb,x=>[-1.35+.5*x,-15.1+.55*x],-1,q,{b:.35,w:-2.0}),t);
  F2(H.teacher,'',q=>waltz(H.teacher,x=>[3.6-.2*x,-10.6],1,q,{b:2.2,w:-2.3}),t);F2(H.mom,'',q=>waltz(H.mom,x=>[3.6-.2*x,-10.6],-1,q,{b:2.2,w:-2.3}),t);
  dance(t,{hs:[[-.7,-14.4,2.8],[3.4,-10.6,2.6]],w:3.2,near:34,v:1.35});lit([-.5,-14.5,3.4],7,90,{key:[-2.5,-6.5,1.5],rim:[3,6,4],cy:[6,-2,3]})},
 cam:(t,u)=>({p:(()=>{const e=eio(u,1.6),a=lerp(-1.36,-2.02,e),r=lerp(6.35,8.6,e);return[-1.05+r*cos(a),-14.8+r*sin(a),lerp(5.3,6.4,e)]})(),q:mix([-1.05+.5*t,-14.4+.5*t,6.0],[1.2,6,9.2],eio(u,2.4)),lens:lerp(30,20,eio(u)),f:[-1,-15,5],ap:.35})});
// 2 : one of us
s('one',2.55,{fx:[['creak',1.2,.6]],set(t,u){nite({key:60,rim:46,rimc:'#ffb070'});
  F2(H.guest,'',q=>({x:0,y:0,z:0,yaw:.04,still:1,br:0,life:.25,dart:0,L:[-1.15,-.1,2.35],R:[1.15,-.1,2.35],h1:q>1.35?.24:0,sp:1.5,f:{gl:.8}}),t);
  F2(H.baker,'',q=>waltz(H.baker,x=>[-3.9+.3*x,-1.8],1,q,{b:1,w:2.4}),t);F2(H.candle,'',q=>waltz(H.candle,x=>[-3.9+.3*x,-1.8],-1,q,{b:1,w:2.4}),t);
  dance(t,{hs:[[0,0,1.6],[-3.5,-1.8,2.6],[2.4,4.8,3.0]],w:2.2,v:1.45});lit([0,0,3.6],6,90,{key:[-2.2,-6,1.2],rim:[2.5,5,3.5],cy:[4,-3,2]})},
 cam:(t,u)=>({p:[.3-.2*u,lerp(-13.5,-8.2,eio(u,2)),lerp(5.2,5.35,u)],q:[0,0,lerp(4.6,5.3,eio(u))],lens:lerp(34,52,eio(u,2)),f:[0,-.8,5.4],ap:.75})});
// 3 : a hundred years ago
s('came',2.02,{say:[['m2',.02]],fx:[['wind',0,1],['step1',.35,.8],['step1',1.05,.8]],set(t){nite({lo:.8,key:20,rim:150,cy:26,rimc:'#ffb060',ex:1.7,snow:1,fog:1.6});F2(H.guest,'',q=>({...gait(H.guest,d=>[.4,-141+d,-1.45,PI],4.0*(q+.62),{stride:3.0,amp:1.1}),life:.6}),t);lit([.4,-137,2],9,90,{rim:[-3.2,5,3.4],key:[3.5,-6,3],cy:[4,3,4]})},
 cam:(t,u)=>({p:[-3.4+1.2*u,-150.2+7.6*u,1.15+.75*u],q:[1.4,-120,10.5],lens:25,f:[.4,-138.5+8*u,3],ap:.35})});
// 4 : it took a face
s('face',1.30,{fx:[['carve',.05,1]],set(t){nite({lo:.9,key:34,rim:70,cy:14,ex:1.5,rimc:'#7aa4ff',fog:1.4});const k=cl((t+.05)/1.05),X=.5,Y=-101;F2(H.guest,'',q=>({x:X,y:Y,z:-.27,yaw:PI,still:1,br:0,life:.3,h0:.42*(1-ss((q-.05)/.75))-.02,f:{carve:cl((q+.05)/1.05),gl:ss((q-.6)/.4)}}),t);PUF.set(26,i=>{const q=(t*1.1+rnd(i))%1,a=rnd(i,2)*6.3;return[X+.5*cos(a),Y+.95+.2*q,5.1+.4*sin(a)-q*1.5,.018+.02*rnd(i,4),.85*k*(1-q)]},new T.Color('#f0d0a0'),new T.Color('#a87a48'));lit([X,Y,4.4],4,80,{key:[-2.6,4.2,.8],rim:[2.2,-3.2,2.4],cy:[3,3,-1]})},
 cam:(t,u)=>({p:[2.6-2.4*eio(u,1.6),-101+5.9-.5*u,4.7+.35*u],q:[.5,-101,5.12],lens:54,f:[.5,-100.1,5.1],ap:.7})});
// 5 : it took a name
s('name',1.32,{fx:[['run',0,1],['land',.52,.8],['cloth',.10,.8]],set(t){fireL({key:64,rim:60,cy:40});F2(H.guest,'',q=>({x:496.1,y:-4.9,z:0,yaw:yawTo(1.7,-1.5),still:1,br:0,life:.3,sx:q>.5&&q<.66?-.16:.10+.24*ss((q-.15)/.5),L:[-.75,-.85,2.9],R:q<.6?[1.5,-.7,3.0]:[.35,-1.55,3.25],eR:.4,look:w2(H.fk.head()),lw:.85,h1:-.10,f:{gl:.9}}),t);
  F2(H.fk,'',q=>({...(q<.52?gait(H.fk,d=>[503.0-d,-5.75+.4*cl(d/4),0,yawTo(-1,-.05)],7.6*q,{run:1,stride:3.4}):{x:498.55,y:-5.35,z:.5*max(0,sin((q-.52)*8.5))*(q<.89?1:0),yaw:yawTo(-1.5,-.9),L:{w:[497.0,-6.25,3.3],k:.8},R:{w:[497.15,-4.3,3.3],k:.8},hz:.05}),look:w2(H.guest.head()),lw:.62,f:{sm:1,op:.35,up:.95,lo:.35,bL:.7,bR:.7,bl:.9,sq:.5}}),t);
  F2(H.fa,'',q=>sit(497.05,1.2,PI/2,{look:[497,-5,4],lw:.9,f:{sm:.9,up:.85,lo:.4,bl:.6}}),t);F2(H.fm,'',q=>sit(502.95,1.2,-PI/2,{look:[498,-5,4],lw:.9,f:{sm:.9,up:.85,lo:.4,bl:.7}}),t);lit([497.6,-5,3.4],6,40,{key:[1.6,-4.6,1.6],rim:[1.5,5.5,1.6],cy:[-3,-2.5,2]})},
 cam:(t,u)=>({p:[497.9-.2*u,-13.2+.5*u,4.0],q:[497.15,-4.5,3.75],lens:31+2*u,f:[497.4,-5.3,4],ap:.35})});
// 6 : dinner with its new family
export const table=(t,o={})=>{F2(H.guest,o.k??'',q=>sit(500,4.45,0,{still:1,br:0,life:.2,dart:0,h1:o.tilt?.(q)??0,f:{gl:.9,...o.gf},...o.g}),t);F2(H.fa,o.k??'',q=>sit(497.05,1.2,PI/2,{look:[500,4,5],lw:.7,f:{sm:.75,up:.9,lo:.3,bl:.6},...o.fa?.(q)}),t);F2(H.fm,o.k??'',q=>sit(497.05,-1.9,PI/2,{look:[500,4,5],lw:.75,f:{sm:.8,up:.95,lo:.25,bl:.7},...o.fm?.(q)}),t);F2(H.fk,o.k??'',q=>sit(502.95,1.2,-PI/2,{hz:-.12,L:[-.55,-1.0,3.62],R:[.6,-1.05,3.62],look:[500,4,5],lw:.7,f:{sm:.85,up:1.05,bL:.4,bR:.4,bl:.8},...o.fk?.(q)}),t)};
s('dinner',2.55,{fx:[['fire',0,.8],['spoon',.5,.5]],set(t){fireL();table(t,{fa:q=>{const u=.5-.5*cos(q*4.6);return{R:[lerp(.55,.12,u),lerp(-1.5,-1.0,u),lerp(2.95,4.55,u)],sx:.10*(1-u),h0:.10*(1-u)-.10*u}},fm:q=>({sx:.10*sin(q*5.5),h0:-.16*abs(sin(q*5.5)),h2:.16*sin(q*3),L:[-.35-.25*abs(sin(q*11)),-1.35,3.5],R:[.35+.25*abs(sin(q*11)),-1.35,3.5]}),fk:q=>({hz:-.12+.14*abs(sin(q*6.5)),st:.18*sin(q*6.5),R:[.75,-1.1,3.9+.55*sin(q*6.5)],h1:.12*sin(q*6.5)}),tilt:q=>.30*ss((q-.9)/1.2)});F.glow?.(0,[500,5.2,1.6],7,'#ff7a30',.35);lit([500,1.5,3.4],7,40,{key:[.0,-1.2,1.6],rim:[0,3.4,.4],cy:[-.6,-4.2,2.2]})},
 cam:(t,u)=>({p:[500.0,lerp(-9.2,-5.6,eio(u,1.8)),lerp(5.3,4.9,u)],q:[500,4,lerp(3.7,4.55,eio(u))],lens:lerp(27,36,eio(u)),f:[500,3.6,5],ap:.35,hs:.5})});
// 7 : the longest night
const street=(t,k)=>{const e=k%2?1:-1,y=-92+((k*1.9+t*2.6)%58);return[e*(1.3+2.2*rnd(k,3)),y,y<-86?-.1:0,PI+.1*(rnd(k)-.5),1,2]};
s('winter',4.62,{say:[['m3',.06]],fx:[['wind',0,.9],['crowd',2.2,.7]],set(t,u){nite({ex:1.55,key:0,rim:0,cy:0,fog:.9});CRO.set(k=>street(t,k),58,'calm',20);dance(t,{n:90,w:0,near:18});lit([0,0,3],48,220)},
 cam:(t,u)=>{const e=eio(cl(u*1.02),1.9);return{p:curve([[1.5,-178,7],[1.2,-140,13],[1.5,-108,35],[2,-74,50],[1,-46,31],[0,-31,17]],e),q:curve([[0,-90,11],[0,-70,13],[0,-30,15],[0,0,6],[0,20,9],[0,34,17]],e),lens:lerp(24,21,e),foc:lerp(180,60,e),ap:.06,hs:.4,mb:.22}}});
// 8 : at midnight, we take them off
s('mask',2.95,{fx:[['tock',.1,.8],['tock',1.1,.8],['tock',2.1,.8]],set(t){nite({ex:1.5,key:0,rim:0,cy:0});clock(23.95+.033*floor(t+.9)/1.0*.5);crowd(t,{face:[0,30],mode:()=>0,hs:[],w:1.2});lit([0,33,20],22,120)},
 cam:(t,u)=>{const e=eio(cl((t-.35)/2.0),2);return{p:mix([-4.5,8,17.6],[-3.2,13.5,16.3],e),q:mix([0,38,40],[0,36,24.6],e),lens:lerp(33,28,e),foc:30,ap:.10}}});
// 9 : they look at each other
s('monster',2.75,{wo:-.95,say:[['m4',.05]],fx:[['deep',1.4,.8]],set(t){nite({key:70,rim:16});[['baker',-4.4],['candle',-1.5],['twa',1.35],['teacher',4.2]].forEach(([n,x],i)=>F2(H[n],'',q=>({x,y:3+.2*(i%2),z:0,yaw:PI,still:1,look:[x*.3,34,18],lw:.5,dart:.3,h2:q>1.05+.12*i?(i<2?.62:-.62):0,st:q>1.15+.12*i?(i<2?.16:-.16):0,sp:1.35,f:{gx:q>1.1+.1*i?(i<2?-.95:.95):0}}),t));crowd(t,{face:[0,30],hs:[[-4.4,3,2.2],[-1.5,3,2.2],[1.4,3,2.2],[4.2,3,2.2]],w:2.6});lit([0,3,4.4],7,90,{key:[-3+t,7,1],rim:[1,-4,3.4],cy:[5,4,2]})},
 cam:(t,u)=>({p:[lerp(-4.6,3.4,eio(u,1.5)),12.0,5.3],q:[lerp(-3.7,2.6,eio(u,1.5)),3,5.25],lens:47,f:[0,3.8,5.3],ap:.6})});
// 10 : the question
s('ask',2.85,{wi:.95,say:[['b1',.10],['b2',.82]],fx:[['cloth',.10,.8],['cloth',.46,.9],['cloth',1.55,.8]],set(t){nite({key:60,rim:90});const tg=q=>max(0,...[.10,.46,1.55].map(c=>q>c&&q<c+.34?sin(PI*(q-c)/.34):0)),hh=q=>add(HH,[-.55*tg(q),.15*tg(q),.75*tg(q)]);F2(H.mom,'',q=>momS({R:{w:hh(q),k:.9},sy:.24*tg(q),st:.16*tg(q),h2:-.05,look:q>1.9?w2(H.boy.head()):[0,30,14]}),t);F2(H.boy,'',q=>boyS({look:q<.12?[0,30,16]:w2(H.mom.head()),lw:.72,sp:1.15,L:{w:hh(q),k:.9},hz:.10*tg(q),z:.34*tg(q),iw:30,sy:-.16*tg(q),sx:-.05-.10*tg(q),h0:-.04*talk('b',q),R:q>1.0?[.7,-.95,3.2]:[1.0,-.4,2.5],f:{up:1.08}}),t);wear(t);crowd(t,{face:[0,30],hs:duo,w:2.5});vap([[...mouth(H.boy),1.5,.4]],t);lit([-1,-1.8,4],4.5,90,{key:[3.0,5,1.2],rim:[1.5,-5,3],cy:[4,3,1]})},
 cam:(t,u)=>({p:[1.9-1.5*eio(u,1.6),4.0-.5*u,3.7],q:[-.62,-1.9,4.55+.1*u],lens:35,f:[-1.2,-1.3,4.3],ap:.6})});
// 11 : shh
s('shh',1.72,{say:[['o1',.10]],set(t){nite({key:56,rim:120});F2(H.boy,'',q=>boyS({look:w2(H.mom.head()),lw:.9}),t);H.boy.show(false);F2(H.mom,'',q=>momS({look:w2(H.boy.head()),lw:.95,yaw:PI-.05,L:[-1.15,-.35,2.5],R:q<1.15?{w:[.05,-1.02,4.72],k:.9}:{w:HH,k:.85},eL:.5,sx:q<.12?.0:.36,hz:q<.12?0:-.22,h1:.14,sp:1.35,h0:-.03*talk('o',q),f:{}}),t);crowd(t,{face:[0,30],hs:duo});lit([1,-1.8,4.6],4.5,90,{key:[-3.2,3.4,.2],rim:[3,-4,3],cy:[-1,5,2]})},
 cam:(t,u)=>({p:[-1.75,1.6-.1*u,3.55],q:[1.0,-1.9,5.15],lens:32+2*u,f:[.9,-1.4,5.2],ap:.6})});
// 12 : nine years old
s('nine',3.02,{say:[['m5',.05]],fx:[['cloth',.50,.9],['land',1.02,.8],['cloth',1.40,.9],['land',1.98,.9],['tock',.4,.8],['tock',1.4,.8],['tock',2.4,.9]],set(t){nite({key:26,rim:150,rimc:'#ffb060',cy:20});clock(23.985);const J=q=>{const a=hop(q,.55,1.0,.46),b=hop(q,1.45,1.25,.52);return{z:a.z+b.z,c:max(a.c,b.c)}},hh=q=>add(HH,[0,0,J(q).z*.75]);F2(H.mom,'',q=>momS({L:[-1.1,-.3,2.6],R:{w:hh(q),k:.9},sy:.08*J(q).z,look:q>1.2&&q<2.2?w2(H.boy.head()):[0,30,14]}),t);F2(H.boy,'',q=>boyS({look:[0,31,24],lw:.8,L:{w:hh(q),k:.9},z:J(q).z,hz:-.32*J(q).c,iw:30,fL:J(q).z>.05?{b:[-.42,.35,.25],p:-.5}:undefined,fR:J(q).z>.05?{b:[.42,.15,.12],p:-.5}:undefined,R:J(q).z>.05?[1.35,-.5,5.3]:[1.1,-.5,3.0]}),t);wear(t);crowd(t,{face:[0,30],hs:duo,w:2.0,mode:(k,q)=>k%5==0?1:k%3==0?12:0});vap([[...mouth(H.boy),1.9,.2]],t);lit([0,-1.8,3.6],7,90,{key:[-4,-5,3],rim:[0,7,5],cy:[5,1,3]})},
 cam:(t,u)=>({p:[-.4,lerp(-7.4,-13,eio(u,1.7)),lerp(2.9,7.0,eio(u,1.7))],q:[lerp(-.6,0,u),lerp(6,26,eio(u)),lerp(6.3,13.5,eio(u))],lens:lerp(26,21,u),f:[-.5,-2,4],ap:.3})});
