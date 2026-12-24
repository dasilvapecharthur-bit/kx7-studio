// carved wooden masks drawn on every frame : grain, eye holes, wooden lids, a mouth that never opens
const{sin,cos,PI,max,min,abs}=Math,cl=(x,a=0,b=1)=>max(a,min(b,x)),ss=x=>{x=cl(x);return x*x*(3-2*x)},lerp=(a,b,k)=>a+(b-a)*k;
const hx=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)),mul=(h,k)=>`rgb(${hx(h).map(v=>Math.round(min(255,v*k)))})`,rg=(h,a)=>`rgba(${hx(h)},${a})`;
const D='#0d0604';
// c : wood, e : eye shape, es : size, dx, ey, tl : tilt, m : mouth, my, mw, a b : paints, p : painted marks, wd : no living eye behind, iris
const M=(c,e,m,o={})=>({mask:1,wd:1,c,e,m,es:1,dx:24,ey:44,tl:0,my:79,mw:1,a:'#b8402e',b:'#2a1a14',p:[],iris:'#5a3a1c',...o});
export const LOOKS={
 boy:{skin:'#f2c4a4',iris:'#3f7a4a',iris2:'#a8d87a',brow:'#8a5224',bw:4.2,ew:13.8,eh:16.4,dx:22.5,ey:46,frk:1,ch:'#ee7a58',my:81,mw:1},
 girl:{skin:'#8a5a3c',iris:'#3a2210',iris2:'#b0742e',brow:'#1c100c',bw:4,ew:13.8,eh:16.4,dx:22.5,ey:46,lash:1,ch:'#c85a3c',my:81,mw:1},
 fa:{skin:'#e8b088',iris:'#4a5a6a',iris2:'#a8c0d0',brow:'#4a2c1a',bw:6,ew:11.4,eh:12.2,dx:21.5,ey:43,ch:'#d8705a',my:80,mw:.95},
 fm:{skin:'#f2c8a8',iris:'#4a6a3a',iris2:'#a0c070',brow:'#a86a30',bw:3.6,ew:12.6,eh:13.8,dx:22,ey:44,lash:1,ch:'#ee8a78',my:80,mw:.9},
 fk:{skin:'#f2c4a4',iris:'#6a4422',iris2:'#d89a4a',brow:'#8a5a28',bw:3.8,ew:13.6,eh:16,dx:22.5,ey:46,lash:1,frk:1,ch:'#ee7a58',my:81,mw:1},
 bmask:M('#d9b07c','rnd','small',{wd:0,es:1.12,my:82,a:'#2f6a78',p:['brow','cheek','star'],human:1,skin:'#f2c4a4',iris:'#3f7a4a',iris2:'#a8d87a'}),
 man:{skin:'#e8b490',iris:'#3f7a4a',iris2:'#a8d87a',brow:'#8a5224',bw:6,ew:12,eh:13,dx:22,ey:44,wr:1,ch:'#d87a58',my:81,mw:1},
 mmask:M('#d9b07c','rnd','small',{wd:0,es:1.05,my:82,a:'#2f6a78',p:['brow','cheek','star','crack'],human:1,skin:'#e8b490',iris:'#3f7a4a',iris2:'#a8d87a'}),
 gmask:M('#e6d4bc','alm','smile',{wd:0,a:'#b84a6a',p:['cheek','dots','lash'],human:1,skin:'#8a5a3c',iris:'#3a2210',iris2:'#b0742e'}),
 mom:M('#efe0c8','alm','smile',{es:1.12,tl:.10,mw:.85,a:'#c0402e',b:'#5a3a24',p:['lash','cheek','leaf'],iris:'#6a4a2a'}),
 mayor:M('#e8b24a','cre','teeth',{es:1.1,mw:1.25,my:80,a:'#8a2a24',p:['brow','rays'],dx:25}),
 baker:M('#eab49a','rnd','smile',{es:.82,dx:27,ey:40,my:84,mw:.8,a:'#c86a5a',p:['cheek','dots']}),
 teacher:M('#a87c50','rnd','none',{es:1.0,dx:23.5,ey:42,p:['feather'],a:'#e0c080'}),
 twa:M('#f4eee0','drp','smile',{tl:.05,b:'#26262e',a:'#26262e',p:['diam'],mw:1.1}),
 twb:M('#30303a','drp','frown',{tl:-.05,b:'#e8e2d4',a:'#e8e2d4',p:['diam'],mw:1.1,ln:'#0a0608'}),
 candle:M('#cdb088','slit','frown',{ey:43,mw:.8,my:76,a:'#8a6a44',p:['wrinkle','brow'],b:'#efe8d8'}),
 guest:M('#cfa878','alm','smile',{es:1.05,p:[],mw:1.05,iris:'#4a2e18'}),
 bear:M('#8a5834','rnd','none',{es:.72,dx:23,ey:38,a:'#d8a878',p:['brow']}),ram:M('#e6dcc8','slit','line',{dx:27,ey:40,mw:.6,my:88,a:'#a88a5a',p:['swirl']}),stag:M('#b0774a','alm','small',{dx:26,ey:40,tl:-.14,my:90,a:'#f0dcb0',p:['dots']}),crow:M('#34384a','rnd','none',{es:.85,dx:24,ey:40,a:'#c8a050',p:['ring'],b:'#c8a050'}),
 cat:M('#f0ece2','slit','cat',{tl:.16,es:1.1,a:'#d88a34',p:['stripe','whisk'],my:76}),hare:M('#e8e0d4','rnd','cat',{es:.95,dx:26,a:'#d88a90',p:['cheek'],my:76}),wolf:M('#8a929c','slit','fang',{tl:.22,es:1.05,ey:42,a:'#3a4048',p:['brow'],my:86}),moon:M('#dfe4ea','cre','smile',{a:'#4a68a8',p:['tear','ring'],mw:.8}),
 star:M('#f2d88a','drp','small',{a:'#2a6a6a',p:['diam','cheek']}),frog:M('#6a9a4a','slit','wide',{es:.8,ey:46,dx:22,a:'#d8d060',p:['dots'],my:78}),leafy:M('#7a8a4a','alm','line',{tl:-.08,a:'#d8c060',p:['wrinkle'],b:'#33401c'}),jest:M('#f4e6d0','tri','wide',{a:'#b83a34',b:'#2a4a6a',p:['half','diam']}),
 lion:M('#e0a850','alm','cat',{tl:.12,a:'#7a3a1c',p:['whisk','stripe'],my:80}),fox:M('#d8743a','slit','none',{tl:.2,a:'#f4e8d4',p:['half2'],dx:25,ey:42}),boar:M('#7a6258','rnd','none',{es:.68,dx:26,ey:40,a:'#c89a88',p:['brow','wrinkle']}),snowy:M('#eef4f8','cre','small',{a:'#5a9ac0',p:['ring','tear'],tl:-.05}),
 lady:M('#f6e2d4','alm','heart',{tl:.08,a:'#c03a58',p:['lash','cheek','dots']}),goat:M('#c8b8a0','slit','line',{dx:27,ey:40,mw:.55,my:90,tl:-.1,a:'#5a4a38',p:['swirl']})};
const eye=(x,L,X,Y,s,g=0)=>{const w=11.6*L.es+g,h=9.4*L.es+g,t=L.tl*s;x.beginPath();const k=L.e;
 if(k=='rnd')x.ellipse(X,Y,w*.98,w*1.02,0,0,7);
 else if(k=='alm'){x.moveTo(X-s*w*1.12,Y+2+t*w*1.1);x.quadraticCurveTo(X-s*w*.2,Y-h*1.75-t*w*.2,X+s*w*1.18,Y-1-t*s*w*1.4);x.quadraticCurveTo(X+s*w*.3,Y+h*1.45,X-s*w*1.12,Y+2+t*w*1.1)}
 else if(k=='slit'){x.moveTo(X-s*w*1.15,Y+abs(L.tl)*w*(L.tl>0?1:-1));x.quadraticCurveTo(X,Y-h*1.25-L.tl*4,X+s*w*1.2,Y-L.tl*w*1.6);x.quadraticCurveTo(X,Y+h*.95-L.tl*3,X-s*w*1.15,Y+abs(L.tl)*w*(L.tl>0?1:-1))}
 else if(k=='cre'){x.moveTo(X-w*1.1,Y+h*.55);x.quadraticCurveTo(X,Y-h*2.3,X+w*1.1,Y+h*.55);x.quadraticCurveTo(X,Y+h*.05,X-w*1.1,Y+h*.55)}
 else if(k=='drp'){x.moveTo(X,Y-h*1.35);x.bezierCurveTo(X+w*1.15,Y-h*.6,X+w*1.05,Y+h*1.25,X,Y+h*1.25);x.bezierCurveTo(X-w*1.05,Y+h*1.25,X-w*1.15,Y-h*.6,X,Y-h*1.35)}
 else{x.moveTo(X-w*1.05,Y+h*.85);x.lineTo(X,Y-h*1.35);x.lineTo(X+w*1.05,Y+h*.85);x.closePath()}x.closePath()};
const YR={rnd:[-1.05,1.05],alm:[-.95,.85],slit:[-.75,.6],cre:[-1.05,.6],drp:[-1.4,1.3],tri:[-1.4,.9]};
export function drawMask(x,N,L,f,t,G){const ms=G?.ms??1,u=N/100*ms,O=N*(1-ms)/2,ln=L.ln??D,cut=cl(f.carve??1),wood=f.wood??0;x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,N,N);x.setTransform(u,0,0,u,O,O);x.lineCap='round';x.lineJoin='round';
 // the whole plate : grain, knots, wear, a darker edge
 const sd=[...L.c].reduce((a,c)=>a+c.charCodeAt(0),0),mgr=G?50/ms:46,bw=G?G.W/G.so*100:46,bh=G?G.H/(G.so*.98)*100:46,be=G?.e??3,bc=G?.ch??0;const rim=k=>{x.beginPath();for(let i=0;i<=72;i++){const a=i/72*2*PI,c=cos(a),q=sin(a);let X=Math.sign(c)*abs(c)**(2/be)*bw*k,Y=Math.sign(q)*abs(q)**(2/be)*bh*k;if(Y>0)X*=1-bc*(Y/bh)**2;i?x.lineTo(50+X,50+Y):x.moveTo(50+X,50+Y)}x.closePath()};
 x.save();if(G){rim(.985);x.clip();const lg=x.createLinearGradient(0,50-bh,0,50+bh);lg.addColorStop(0,'rgba(255,236,200,.10)');lg.addColorStop(.5,'rgba(0,0,0,0)');lg.addColorStop(1,'rgba(60,26,10,.16)');x.fillStyle=lg;x.fillRect(50-bw,50-bh,2*bw,2*bh)}
 const n_=Math.round(mgr*2/2.5);for(let i=0;i<n_;i++){const X=50-mgr+(i+.5)*2.5+1.6*sin(i*7.3+sd),b=(X-50)*.05,A=abs(sin(i*3.1+sd)),k0=[[62+sin(sd)*8,18+cos(sd)*6],[20+cos(sd*2)*7,66+sin(sd*3)*5]];x.strokeStyle=i%3?mul(L.c,.66):mul(L.c,1.24);x.globalAlpha=.10+.17*A;x.lineWidth=.35+.75*abs(sin(i*2.2+sd));x.beginPath();for(let q=0;q<=22;q++){const Y=50-mgr+q/22*2*mgr;let xx=X+b*((Y-50)/18)+1.1*sin(Y*.06+i*.9+sd)+.5*sin(Y*.17+i);for(const[kx,ky]of k0){const d=xx-kx,g=Math.exp(-(((Y-ky)/8)**2))*Math.exp(-((d/9)**2));xx+=Math.sign(d||1)*3.2*g}q?x.lineTo(xx,Y):x.moveTo(xx,Y)}x.stroke()}
 for(const[kx,ky,r]of[[62+sin(sd)*8,18+cos(sd)*6,2.6],[20+cos(sd*2)*7,66+sin(sd*3)*5,2.0]]){x.fillStyle=mul(L.c,.52);x.globalAlpha=.32;x.beginPath();x.ellipse(kx,ky,r*.5,r*.85,.1,0,7);x.fill();x.strokeStyle=mul(L.c,.58);for(let k=0;k<3;k++){x.globalAlpha=.34-.08*k;x.lineWidth=.5;x.beginPath();x.ellipse(kx,ky,r*(.62+.4*k),r*(1.+.55*k),.1,0,7);x.stroke()}}
 if(G){for(const[w,a]of[[15,.055],[9,.075],[4.5,.10]]){rim(.99);x.globalAlpha=1;x.strokeStyle=`rgba(38,16,6,${a})`;x.lineWidth=w;x.stroke()}for(let k=0;k<9;k++){const a=k*2.4+sd,c=cos(a),q=sin(a),X=50+Math.sign(c)*abs(c)**(2/be)*bw*.93,Y=50+Math.sign(q)*abs(q)**(2/be)*bh*.93;x.globalAlpha=.5;x.strokeStyle=k%2?mul(L.c,.5):mul(L.c,1.32);x.lineWidth=.8;x.beginPath();x.moveTo(X,Y);x.lineTo(X+3.2*sin(a*3.1),Y+2.6*cos(a*1.7));x.stroke()}}
 x.restore();x.globalAlpha=1;
 if(cut<=0)return x.setTransform(1,0,0,1,0,0);const Y=L.ey,P=L.p,has=k=>P.includes(k);x.globalAlpha=cl(cut*1.6-.6);
 // paints
 x.fillStyle=L.a;x.strokeStyle=L.a;
 if(has('half')){x.globalAlpha*=.9;x.fillRect(50,0,50,100);x.globalAlpha=cl(cut*1.6-.6)}
 if(has('half2')){x.beginPath();x.moveTo(8,58);x.quadraticCurveTo(28,70,34,99);x.lineTo(66,99);x.quadraticCurveTo(72,70,92,58);x.quadraticCurveTo(94,99,50,100);x.quadraticCurveTo(6,99,8,58);x.fill()}
 for(const s of[-1,1]){const X=50+s*L.dx;
  if(has('cheek')){x.save();x.globalAlpha*=.75;x.beginPath();x.arc(50+s*31,Y+25,6.6,0,7);x.fill();x.restore()}
  if(has('brow')){x.lineWidth=4.2;x.strokeStyle=L.b;x.beginPath();x.moveTo(X-s*11,Y-15*L.es-3);x.quadraticCurveTo(X,Y-21*L.es-4,X+s*13,Y-13*L.es-2);x.stroke()}
  if(has('lash')){x.lineWidth=1.5;x.strokeStyle=L.b;for(const k of[0,1,2]){x.beginPath();x.moveTo(X+s*(11-3*k),Y-4-k*2.6);x.lineTo(X+s*(16.5-3.4*k),Y-9-k*3.4);x.stroke()}}
  if(has('tear')){x.fillStyle=L.a;x.beginPath();x.moveTo(X,Y+13);x.quadraticCurveTo(X+4,Y+21,X,Y+25);x.quadraticCurveTo(X-4,Y+21,X,Y+13);x.fill()}
  if(has('diam')){x.fillStyle=L.a;x.beginPath();x.moveTo(X,Y+13);x.lineTo(X+3.6,Y+20);x.lineTo(X,Y+28);x.lineTo(X-3.6,Y+20);x.fill();x.beginPath();x.moveTo(X,Y-15);x.lineTo(X+3,Y-20);x.lineTo(X,Y-27);x.lineTo(X-3,Y-20);x.fill()}
  if(has('dots')){x.fillStyle=L.a;for(let k=0;k<5;k++){const a=-.3+k*.45;x.beginPath();x.arc(X+s*cos(a)*18*L.es,Y-sin(a)*16*L.es-2,1.5,0,7);x.fill()}}
  if(has('ring')){x.strokeStyle=L.a;x.lineWidth=2;x.beginPath();x.ellipse(X,Y,16*L.es,16*L.es,0,0,7);x.stroke()}
  if(has('swirl')){x.strokeStyle=L.a;x.lineWidth=2;x.beginPath();for(let a=0;a<9;a+=.3)x.lineTo(50+s*30+cos(a)*a*.9,Y+27+sin(a)*a*.9);x.stroke()}
  if(has('stripe')){x.strokeStyle=L.a;x.lineWidth=3;for(const k of[0,1,2]){x.beginPath();x.moveTo(50+s*(4+k*8),5);x.lineTo(50+s*(3+k*6.4),17-k*2);x.stroke()}}
  if(has('whisk')){x.strokeStyle=L.b;x.lineWidth=1.1;for(const k of[-1,0,1]){x.beginPath();x.moveTo(50+s*16,68+k*3);x.lineTo(50+s*42,66+k*6.5);x.stroke()}}
  if(has('leaf')){x.fillStyle='#5a8a4a';for(const k of[0,1]){x.beginPath();x.ellipse(50+s*(7+k*8),12+k*2,4.4,1.9,s*(.5+k*.3),0,7);x.fill()}}
  if(has('wrinkle')){x.strokeStyle=mul(L.c,.55);x.lineWidth=1.2;for(const k of[0,1,2]){x.beginPath();x.moveTo(X-9,Y-17-k*4.4);x.quadraticCurveTo(X,Y-20-k*4.6,X+9,Y-17-k*4.4);x.stroke();x.beginPath();x.moveTo(X-s*3,Y+12+k*3);x.quadraticCurveTo(X+s*7,Y+16+k*4,X+s*13,Y+10+k*5);x.stroke()}}
  if(has('feather')){x.strokeStyle=mul(L.c,.62);x.lineWidth=1.4;for(let k=0;k<9;k++){const a=k*.7;x.beginPath();x.moveTo(X+cos(a)*17,Y+sin(a)*17);x.lineTo(X+cos(a)*23,Y+sin(a)*23);x.stroke()}}}
 if(has('star')){x.fillStyle=L.a;x.beginPath();for(let k=0;k<10;k++){const a=-PI/2+k*PI/5,r=k%2?2.6:6.2;x.lineTo(50+cos(a)*r,17+sin(a)*r)}x.fill()}
 if(has('rays')){x.strokeStyle=L.a;x.lineWidth=2.4;for(let k=-3;k<=3;k++){x.beginPath();x.moveTo(50+k*5,20-abs(k)*.4);x.lineTo(50+k*8.5,5+abs(k)*1.2);x.stroke()}}
 if(has('crack')){x.strokeStyle='#4a2e18';x.lineWidth=1.3;x.beginPath();x.moveTo(83,2);x.lineTo(78,13);x.lineTo(82,20);x.lineTo(76,33);x.stroke()}
 x.globalAlpha=1;
 // eyes
 for(const s of[-1,1]){const X=50+s*L.dx,[y0,y1]=YR[L.e],h=9.4*L.es,T0=Y+y0*h*1.15-1.5,B0=Y+y1*h*1.15+1.5,k=cl(cut*2.2-(s>0?.5:0));if(k<=0)continue;
  x.save();if(k<1){x.beginPath();x.rect(0,0,X-14+28*k,100);x.clip()}
  x.save();x.translate(0,-1.1);eye(x,L,X,Y,s,1.8);x.fillStyle=mul(L.c,.50);x.fill();x.restore();x.save();x.translate(0,1.4);eye(x,L,X,Y,s,1.5);x.fillStyle=mul(L.c,1.34);x.fill();x.restore();
  eye(x,L,X,Y,s,0);x.fillStyle=D;x.fill();x.save();eye(x,L,X,Y,s,0);x.clip();
  const r=6.6*L.es,ix=X+f.gx*5.2*L.es,iy=Y+1-f.gy*3.6*L.es+(L.e=='cre'?-2:0),up=cl(f.up,0,1.3);
  if(f.empty){const g=x.createLinearGradient(0,T0,0,B0);g.addColorStop(0,'#050202');g.addColorStop(1,'#2a160c');x.fillStyle=g;x.fillRect(X-22,T0-3,44,B0-T0+6)}else if(L.human){const g=x.createLinearGradient(0,T0,0,B0);g.addColorStop(0,'#7a6660');g.addColorStop(.4,'#efe4d8');g.addColorStop(1,'#fff8ee');x.fillStyle=g;x.fillRect(X-22,T0-3,44,B0-T0+6);const R=r*1.12;x.fillStyle=mul(L.iris,.35);x.beginPath();x.arc(ix,iy,R,0,7);x.fill();const q=x.createLinearGradient(0,iy-R,0,iy+R);q.addColorStop(0,mul(L.iris,.5));q.addColorStop(.5,L.iris);q.addColorStop(1,L.iris2);x.fillStyle=q;x.beginPath();x.arc(ix,iy,R*.86,0,7);x.fill();x.fillStyle='#0c0607';x.beginPath();x.arc(ix,iy,R*.50*f.pu,0,7);x.fill();x.fillStyle='#fff';x.beginPath();x.arc(ix+R*.34,iy-R*.36,R*.28,0,7);x.fill();
   if(f.tear>.02){x.fillStyle=`rgba(215,240,255,${.6*min(1,f.tear*2)})`;x.beginPath();x.ellipse(X,B0-1,13,3+2*f.tear,0,0,7);x.fill()}
   const cz=1-min(1,up),ld=T0+(B0-T0)*cz*.74,bw_=lerp(-1.5,7,ss((cz-.35)/.6));if(up<.99){if(cz>.62){x.fillStyle=mul(L.skin,.92);x.fillRect(X-22,lerp(B0,ld-1,ss((cz-.62)/.3)),44,B0-T0+6)}x.fillStyle=mul(L.skin,.82);x.beginPath();x.moveTo(X-22,T0-4);x.lineTo(X+22,T0-4);x.lineTo(X+22,ld);x.quadraticCurveTo(X,ld+bw_,X-22,ld);x.closePath();x.fill();x.strokeStyle='#1c0f0c';x.lineWidth=lerp(1.8,2.5,ss((cz-.5)/.4));x.beginPath();x.moveTo(X-22,ld);x.quadraticCurveTo(X,ld+bw_,X+22,ld);x.stroke()}
   const sh=x.createLinearGradient(0,T0,0,T0+h*1.2);sh.addColorStop(0,'rgba(10,4,4,.75)');sh.addColorStop(1,'rgba(10,4,4,0)');x.fillStyle=sh;x.fillRect(X-22,T0-3,44,h*1.6)}
  else{const a=(1-wood)*(f.gl??1);if(a>.01){x.globalAlpha=.30*a;x.fillStyle='#d8c8b0';x.beginPath();x.ellipse(X,Y+1,12*L.es,7.4*L.es,0,0,7);x.fill();x.globalAlpha=.85*a;x.fillStyle='#1c100a';x.beginPath();x.arc(ix,iy,r*.95,0,7);x.fill();x.globalAlpha=.9*a;x.fillStyle='#ffe8c4';x.beginPath();x.arc(ix+r*.34,iy-r*.34,r*.24,0,7);x.fill();x.globalAlpha=1}
   if(wood>.01){x.globalAlpha=wood;x.fillStyle=mul(L.c,.86);x.fillRect(X-22,T0-4,44,B0-T0+8);x.strokeStyle=mul(L.c,.56);x.lineWidth=.8;for(let k=1;k<7;k++){x.beginPath();x.ellipse(ix+.4*sin(k*2),iy+.3*cos(k),r*(.55+.42*k),r*(.52+.40*k),.1*sin(k),0,7);x.stroke()}x.fillStyle=mul(L.iris,.55);x.beginPath();x.arc(ix,iy,r*.95,0,7);x.fill();x.strokeStyle=mul(L.c,1.1);x.lineWidth=.7;for(let k=1;k<4;k++){x.beginPath();x.arc(ix,iy,r*.95*k/4,0,7);x.stroke()}x.fillStyle='#060302';x.beginPath();x.arc(ix,iy,r*.34*f.pu,0,7);x.fill();const sh=x.createLinearGradient(0,T0,0,T0+h);sh.addColorStop(0,'rgba(10,4,2,.8)');sh.addColorStop(1,'rgba(10,4,2,0)');x.fillStyle=sh;x.fillRect(X-22,T0-3,44,h*1.4);x.globalAlpha=1}
   if(up<.99){const lo=1-up,yu=T0+(B0-T0)*.74*lo,yl=B0-(B0-T0)*.28*lo,W_=(ya,yb,c)=>{x.fillStyle=c;x.fillRect(X-22,ya,44,yb-ya);x.strokeStyle=mul(L.c,.60);x.lineWidth=.55;for(let q=-9;q<10;q++){x.beginPath();x.moveTo(X+q*2.2+.6*sin(q*3),ya);x.lineTo(X+q*2.2+.5*cos(q*2),yb);x.stroke()}};W_(T0-5,yu,mul(L.c,.94));W_(yl,B0+5,mul(L.c,.84));x.strokeStyle=D;x.lineWidth=1.7;x.beginPath();x.moveTo(X-22,yu);x.lineTo(X+22,yu);x.stroke();x.strokeStyle=mul(L.c,1.3);x.lineWidth=.8;x.beginPath();x.moveTo(X-22,yu-1.3);x.lineTo(X+22,yu-1.3);x.stroke()}}
  x.restore();x.strokeStyle=ln;x.lineWidth=1.7;eye(x,L,X,Y,s,0);x.stroke();x.restore()}
 if(L.human){x.lineWidth=2.2;x.strokeStyle=mul(L.c,.60);x.beginPath();x.moveTo(47.5,52);x.quadraticCurveTo(46,62,45,65);x.quadraticCurveTo(50,69.5,55,65);x.stroke();x.strokeStyle=mul(L.c,1.25);x.lineWidth=1.6;x.beginPath();x.moveTo(51.5,51);x.lineTo(52.4,62);x.stroke()}
 // mouth : a groove
 const m=L.m;if(m=='none')return x.setTransform(1,0,0,1,0,0);const k2=cl(cut*2.4-1.4);if(k2<=0)return x.setTransform(1,0,0,1,0,0);const my=L.my,w=15*L.mw,pa=()=>{x.beginPath();
  if(m=='smile'){x.moveTo(50-w,my-4);x.quadraticCurveTo(50,my+7.5,50+w,my-4)}else if(m=='wide'){x.moveTo(50-w*1.7,my-8);x.quadraticCurveTo(50,my+13,50+w*1.7,my-8)}else if(m=='frown'){x.moveTo(50-w,my+3);x.quadraticCurveTo(50,my-6,50+w,my+3)}else if(m=='line'){x.moveTo(50-w,my);x.lineTo(50+w,my+.5)}
  else if(m=='small'){x.moveTo(50-w*.5,my-1);x.quadraticCurveTo(50,my+2.6,50+w*.5,my-1)}else if(m=='cat'){x.moveTo(50-w*.95,my-1);x.quadraticCurveTo(50-w*.4,my+6,50,my-1);x.quadraticCurveTo(50+w*.4,my+6,50+w*.95,my-1)}else if(m=='fang'){x.moveTo(50-w*1.2,my-3);x.quadraticCurveTo(50,my+5,50+w*1.2,my-3)}
  else if(m=='teeth'){x.moveTo(50-w,my-5);x.quadraticCurveTo(50,my+1,50+w,my-5);x.quadraticCurveTo(50+w*.8,my+8,50,my+9);x.quadraticCurveTo(50-w*.8,my+8,50-w,my-5)}else if(m=='heart'){x.moveTo(50-7,my-1);x.quadraticCurveTo(50-3,my-5,50,my-2);x.quadraticCurveTo(50+3,my-5,50+7,my-1);x.quadraticCurveTo(50,my+7,50-7,my-1)}};
 x.save();if(k2<1){x.beginPath();x.rect(0,0,30+40*k2,100);x.clip()}x.save();x.translate(0,1.7);pa();x.strokeStyle=mul(L.c,1.32);x.lineWidth=2.6;x.stroke();x.restore();if(m=='heart'){pa();x.fillStyle=L.a;x.fill()}if(m=='teeth'){pa();x.fillStyle='#efe0bc';x.fill();x.save();pa();x.clip();x.strokeStyle=D;x.lineWidth=1.1;for(let q=-7;q<8;q++){x.beginPath();x.moveTo(50+q*3.4,my-8);x.lineTo(50+q*3.2,my+10);x.stroke()}x.beginPath();x.moveTo(50-w,my-1);x.quadraticCurveTo(50,my+5.4,50+w,my-1);x.stroke();x.restore()}
 pa();x.strokeStyle=m=='heart'?D:ln;x.lineWidth=m=='teeth'?2.2:3.1;x.stroke();if(m=='fang'){x.fillStyle='#f4ecd8';for(const s of[-1,1]){x.beginPath();x.moveTo(50+s*w*.75,my-.4);x.lineTo(50+s*w*.55,my+7.5);x.lineTo(50+s*w*.38,my+1.4);x.fill()}}
 x.restore();x.setTransform(1,0,0,1,0,0)}
