// faces drawn again on every frame : lids, gaze, brows, talking mouth, tears
const{sin,cos,PI,max,min,abs}=Math,cl=(x,a=0,b=1)=>max(a,min(b,x)),lr=(a,b,k)=>a+(b-a)*k;
const mul=(h,k)=>{const c=[1,3,5].map(i=>Math.round(min(255,parseInt(h.slice(i,i+2),16)*k)));return`rgb(${c})`},rg=(h,a)=>{const c=[1,3,5].map(i=>parseInt(h.slice(i,i+2),16));return`rgba(${c},${a})`};
export const F0={up:1,lo:0,gx:0,gy:0,bL:0,bR:0,bt:0,sm:.12,op:0,wd:1,sq:0,pu:1,tear:0,bl:.35,rd:0,tth:1,asy:0,hap:0};
// up : 0 closed .. 1 open .. 1.35 wide | lo : 0 .. 1 lower lid raised | bt : + worried, - angry | sm : -1 .. 1 | op : mouth 0..1 | rd : round lips | hap : eyes closed upward
export const LOOKS={nell:{skin:'#f4c3a2',iris:'#8a4f1c',iris2:'#e09a3c',brow:'#4a2214',bw:3.9,ew:13.6,eh:16.2,dx:22.5,ey:46,lash:1,frk:1,ch:'#f07a5a',my:81,mw:1},amos:{skin:'#d9a283',iris:'#4a86ac',iris2:'#a6dcf0',brow:'#f6f2ea',bw:7.2,ew:11.4,eh:12.2,dx:21.5,ey:42,wr:1,ch:'#d8705a',my:85,mw:.95,browo:1},ilo:{skin:'#8a5638',iris:'#4a2a10',iris2:'#b87a34',brow:'#1c1210',bw:4,ew:13.4,eh:15.8,dx:22.5,ey:46,ch:'#c8583a',my:81,mw:1}};
export function drawFace(x,N,L,f,t){const u=N/100,ink='#160c0c';x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,N,N);x.setTransform(u,0,0,u,0,0);x.lineCap='round';x.lineJoin='round';if(L.dark){dark(x,L,f,t);x.setTransform(1,0,0,1,0,0);return}
 // cheeks
 for(const s of[-1,1]){const X=50+s*30,Y=L.ey+L.eh+7-f.sq*2,r=12,g=x.createRadialGradient(X,Y,0,X,Y,r);g.addColorStop(0,rg(L.ch,.20+.34*f.bl));g.addColorStop(1,rg(L.ch,0));x.fillStyle=g;x.beginPath();x.arc(X,Y,r,0,7);x.fill()}
 if(L.frk){x.fillStyle=rg('#8a4a2a',.55);for(const s of[-1,1])for(const[a,b]of[[19,19.5],[23,21.5],[27,19.8],[21,23.4],[25.5,24.2]]){x.beginPath();x.arc(50+s*a,L.ey+b-f.sq*1.5,.62,0,7);x.fill()}}
 for(const s of[-1,1]){const as=s<0?f.asy:-f.asy,X=50+s*L.dx,ew=L.ew,eh=L.eh,up=cl(f.up+as*.12,0,1.4),lo=cl(f.lo,0,1),Y=L.ey-(f.up>1?(f.up-1)*2.4:0),H=eh*(up>1?1+(up-1)*.55:1);
  if(L.wr){x.strokeStyle=mul(L.skin,.62);x.lineWidth=.7;for(const k of[0,1,2]){x.beginPath();x.moveTo(X+s*(ew+2.2),Y-1.5+k*3.2);x.lineTo(X+s*(ew+6+f.sq*1.5),Y-4+k*4.6);x.stroke()}x.beginPath();x.moveTo(X-7,Y+eh+3.4);x.quadraticCurveTo(X,Y+eh+6.6,X+7.5,Y+eh+3);x.stroke()}
  if(f.hap>.5||up<.045){const h=f.hap>.5?-1:1;x.strokeStyle=ink;x.lineWidth=2.7;x.beginPath();const y=Y+(h>0?eh*.34:eh*.12);x.moveTo(X-ew,y);x.quadraticCurveTo(X,y+h*(h>0?6.2:-0)+(h<0?-11:0),X+ew,y);x.stroke();if(L.lash)for(const k of[0,1]){x.lineWidth=1.3;x.beginPath();x.moveTo(X+s*(ew-1.5*k),y+(h>0?.5:0));x.lineTo(X+s*(ew+3.6-1.8*k),y+(h>0?2.6+1.4*k:-3-1.2*k));x.stroke()}}
  else{const till=f.bt*3.6,tU=Y-H+2*H*(1-min(1,up))*.80,tL=Y+H-2*H*lo*.42;// lids
   const eye=()=>{x.beginPath();x.ellipse(X,Y,ew,H,0,0,7)};
   // socket shade
   x.fillStyle=mul(L.skin,.80);x.beginPath();x.ellipse(X,Y,ew+1.5,H+1.6,0,0,7);x.fill();
   x.save();eye();x.clip();
   x.beginPath();x.moveTo(X-ew-3,tU+s*-1*-till*0+(s<0?till*-1:till)*0+0);
   const yi=tU+(-till),yo=tU+till*.55; // inner / outer corner of the upper lid
   const xi=X-s*ew*1.15,xo=X+s*ew*1.15,cv=lr(2.5,-H*.42,cl((up-.2)/.8));
   const li=Y+H*.2+(tL-Y-H*.2);
   const path=()=>{x.beginPath();x.moveTo(xi,yi);x.quadraticCurveTo(X,min(yi,yo)+cv*(up<1?1:2),xo,yo);x.lineTo(xo,Y+H+4);x.lineTo(xi,Y+H+4);x.closePath()};
   x.save();path();x.clip();
   x.fillStyle='#fffaf2';x.fillRect(X-ew-2,Y-H-2,2*ew+4,2*H+4);
   const r=min(ew,eh)*.735,ix=X+f.gx*ew*.46,iy=Y+f.gy*-H*.36+(H-eh)*.1,g=x.createLinearGradient(0,iy-r,0,iy+r);g.addColorStop(0,mul(L.iris,.50));g.addColorStop(.45,L.iris);g.addColorStop(1,L.iris2);
   x.fillStyle=mul(L.iris,.32);x.beginPath();x.arc(ix,iy,r,0,7);x.fill();x.fillStyle=g;x.beginPath();x.arc(ix,iy,r*.86,0,7);x.fill();
   x.strokeStyle=rg('#ffffff',.13);x.lineWidth=.5;for(let k=0;k<14;k++){const a=k*.4488;x.beginPath();x.moveTo(ix+cos(a)*r*.45,iy+sin(a)*r*.45);x.lineTo(ix+cos(a)*r*.80,iy+sin(a)*r*.80);x.stroke()}
   x.fillStyle='#0c0607';x.beginPath();x.arc(ix,iy,r*.50*f.pu,0,7);x.fill();
   // shade under the lid
   const gs=x.createLinearGradient(0,tU-1,0,tU+H*.75);gs.addColorStop(0,'rgba(70,30,50,.42)');gs.addColorStop(1,'rgba(70,30,50,0)');x.fillStyle=gs;x.fillRect(X-ew-2,Y-H-2,2*ew+4,2*H+4);
   x.fillStyle='#fff';x.beginPath();x.ellipse(ix+r*.34,iy-r*.36,r*.30,r*.33,0,0,7);x.fill();x.globalAlpha=.85;x.beginPath();x.arc(ix-r*.36,iy+r*.42,r*.13,0,7);x.fill();x.globalAlpha=1;
   if(f.tear>.02){const w=f.tear,h_=tL-w*3.6+.4*sin(t*7+s);x.fillStyle=`rgba(215,240,255,${.62*min(1,w*2)})`;x.beginPath();x.ellipse(X,tL+1.8,ew*1.1,3.4+w*2.4,0,0,7);x.fill();x.fillStyle=`rgba(255,255,255,${.9*min(1,w*2)})`;x.beginPath();x.ellipse(X-ew*.3,tL-1.4,2.4,.8,0,0,7);x.fill()}
   if(lo>.02){x.fillStyle=mul(L.skin,.97);x.beginPath();x.moveTo(X-ew-3,Y+H+5);x.lineTo(X-ew-3,tL+3);x.quadraticCurveTo(X,tL-4*lo-1,X+ew+3,tL+3);x.lineTo(X+ew+3,Y+H+5);x.fill();x.strokeStyle=ink;x.lineWidth=1.9;x.beginPath();x.moveTo(X-ew-3,tL+3);x.quadraticCurveTo(X,tL-4*lo-1,X+ew+3,tL+3);x.stroke()}
   x.restore();
   // upper lid skin
   x.beginPath();x.moveTo(xi,yi);x.quadraticCurveTo(X,min(yi,yo)+cv*(up<1?1:2),xo,yo);x.lineTo(xo,Y-H-6);x.lineTo(xi,Y-H-6);x.closePath();x.fillStyle=mul(L.skin,.86);x.fill();
   x.strokeStyle=ink;x.lineWidth=3.0;x.beginPath();x.moveTo(xi,yi);x.quadraticCurveTo(X,min(yi,yo)+cv*(up<1?1:2),xo,yo);x.stroke();x.restore();
   x.strokeStyle=ink;x.lineWidth=2.1;x.beginPath();x.ellipse(X,Y,ew,H,0,0,7);if(up<.98||lo>.02){x.save();const m=new Path2D();m.rect(X-ew-6,max(Y-H-6,min(yi,yo)-(up>.9?9:1)),2*ew+12,(lo>.02?tL+2:Y+H+6)-max(Y-H-6,min(yi,yo)-(up>.9?9:1)));x.clip(m);x.stroke();x.restore()}else x.stroke();
   if(up>=.6){x.lineWidth=3.1;x.beginPath();x.ellipse(X,Y,ew,H,0,PI*1.12,PI*1.88);x.stroke()}
   if(L.lash){x.lineWidth=1.5;const yl=max(yo,Y-H*.62);for(const k of[0,1,2]){x.beginPath();x.moveTo(X+s*(ew*(1-.10*k)-.4),yl+1-k*2.5);x.lineTo(X+s*(ew*(1-.10*k)+4.2-.9*k),yl-3.2-k*2.7);x.stroke()}}
   if(f.sq>.05){x.strokeStyle=mul(L.skin,.68);x.globalAlpha=min(1,f.sq*1.4);x.lineWidth=1;x.beginPath();x.moveTo(X-ew*.7,Y+H+2.6);x.quadraticCurveTo(X,Y+H+5.2,X+ew*.8,Y+H+2);x.stroke();x.globalAlpha=1}}
  // tear running down
  if(f.tear>.55){const n=2;for(let k=0;k<n;k++){const p=((t*.55+k*.5+(s>0?.23:0))%1),y=Y+eh+1+p*24,a=min(1,(f.tear-.55)*4)*(1-p*.5);x.fillStyle=`rgba(150,215,245,${.85*a})`;x.beginPath();x.moveTo(X+s*2,y-4.4);x.quadraticCurveTo(X+s*2+3,y+.4,X+s*2,y+2.4);x.quadraticCurveTo(X+s*2-3,y+.4,X+s*2,y-4.4);x.fill();x.fillStyle=`rgba(255,255,255,${.9*a})`;x.beginPath();x.arc(X+s*2-.7,y-.3,.65,0,7);x.fill()}x.strokeStyle=`rgba(170,222,245,${min(.5,(f.tear-.55)*2)})`;x.lineWidth=1.5;x.beginPath();x.moveTo(X+s*2,Y+eh);x.lineTo(X+s*2,Y+eh+22);x.stroke()}
  // brow
  const b=s<0?f.bL:f.bR,by=Y-H-4.6-b*5.4-(L.browo?1.5:0),w=ew*1.02,q=f.bt*4.6;x.strokeStyle=L.browo?'#b9b2a6':ink;const P=()=>{x.beginPath();x.moveTo(X-s*w,by-q+(q<0?0:.6));x.quadraticCurveTo(X+s*w*.05,by-3.4-abs(b)*.6,X+s*w*1.06,by+q*.8+1.4);x.stroke()};if(L.browo){x.lineWidth=L.bw+1.6;P()}x.strokeStyle=L.brow;x.lineWidth=L.bw;P()}
 if(f.bt>.55||f.bt<-.4){x.strokeStyle=mul(L.skin,.70);x.lineWidth=.9;const a=min(1,(abs(f.bt)-.3)*1.6);x.globalAlpha=a;for(const k of f.bt>0?[0]:[-1,1]){x.beginPath();x.moveTo(50+k*2.4,L.ey-15);x.lineTo(50+k*2.0,L.ey-10);x.stroke()}x.globalAlpha=1}
 // small nose shade
 x.strokeStyle=mul(L.skin,.74);x.lineWidth=1.7;x.beginPath();x.moveTo(47.6,L.ey+20);x.quadraticCurveTo(50,L.ey+22,52.4,L.ey+20);x.stroke();
 // mouth
 const M=L.my,op=cl(f.op,0,1.2),w=11*L.mw*f.wd*(1-.45*f.rd)*(1+.18*max(0,f.sm)),c=f.sm*5.6,ax=f.asy*3;
 if(op<.05){x.strokeStyle=ink;x.lineWidth=2.5;x.beginPath();x.moveTo(50-w,M-c*.55-ax*.5);x.quadraticCurveTo(50+ax,M+c*1.25,50+w,M-c*.55+ax*.5);x.stroke();if(f.sm>.25){x.lineWidth=1.4;for(const s of[-1,1]){x.beginPath();x.moveTo(50+s*w-.4*s,M-c*.55-2);x.quadraticCurveTo(50+s*(w+1.7),M-c*.55,50+s*(w+.2),M-c*.55+2);x.stroke()}}}
 else{const h=op*15,tY=M-c*.45-h*.22*(1+f.rd*.6),bY=M+c*.4+h*.95,p=new Path2D();p.moveTo(50-w,M-c*.6+h*.10);p.bezierCurveTo(50-w*.75,tY-f.rd*2+max(0,c)*.5,50+w*.75,tY-f.rd*2+max(0,c)*.5,50+w,M-c*.6+h*.10);p.bezierCurveTo(50+w*1.02,bY,50+w*.45,bY+1,50,bY+1);p.bezierCurveTo(50-w*.45,bY+1,50-w*1.02,bY,50-w,M-c*.6+h*.10);p.closePath();x.save();x.clip(p);const g=x.createLinearGradient(0,tY,0,bY);g.addColorStop(0,'#2a070c');g.addColorStop(1,'#6a1a22');x.fillStyle=g;x.fillRect(0,tY-6,100,60);x.fillStyle='#e2646a';x.beginPath();x.ellipse(50,bY+h*.10,w*.72,h*.42,0,0,7);x.fill();x.fillStyle='#fffaf0';const th=min(3.6,h*.34)*f.tth;x.beginPath();x.moveTo(50-w,tY-5);x.lineTo(50-w,M-c*.6+h*.05+th*.4);x.quadraticCurveTo(50,tY+th+max(0,c)*.45-f.rd,50+w,M-c*.6+h*.05+th*.4);x.lineTo(50+w,tY-5);x.fill();x.restore();x.strokeStyle=ink;x.lineWidth=2.2;x.stroke(p)}
 x.setTransform(1,0,0,1,0,0)}

// the postman : no face, only a shadow where two small lights look back
function dark(x,L,f,t){const g=x.createRadialGradient(50,46,8,50,46,62);g.addColorStop(0,'rgba(6,6,14,1)');g.addColorStop(1,'rgba(6,6,14,0)');x.fillStyle=g;x.fillRect(0,0,100,100);const fl=.90+.10*sin(t*3.1)+.05*sin(t*7.7),k=f.glow??1;for(const s of[-1,1]){const X=50+s*17+f.gx*6,Y=48-f.gy*5,up=cl(f.up,0,1.3),r=5.2*(.8+.2*up);const h=x.createRadialGradient(X,Y,0,X,Y,19);h.addColorStop(0,`rgba(255,196,110,${.62*fl*cl(up*1.4)*k})`);h.addColorStop(.35,`rgba(255,150,60,${.20*fl*cl(up*1.4)*k})`);h.addColorStop(1,'rgba(255,130,40,0)');x.fillStyle=h;x.fillRect(X-22,Y-22,44,44);x.fillStyle='#ffe9b8';x.save();x.translate(X,Y);x.rotate(s*f.bt*.42);x.beginPath();if(up<.06){x.fillRect(-r,-.5,2*r,1)}else{x.ellipse(0,0,r,r*1.22*min(1,up),0,0,7);x.fill()}if(f.lo>.05){x.globalCompositeOperation='source-atop';x.fillStyle='#07070f';x.beginPath();x.ellipse(0,r*(2.15-1.1*f.lo),r*1.7,r*1.3,0,0,7);x.fill()}x.restore();
 if(f.tear>.3)for(let q=0;q<2;q++){const p=((t*.34+q*.5+(s>0?.21:0))%1),y=Y+r+2+p*30,a=min(1,(f.tear-.3)*2)*(1-p*.4);const c=x.createRadialGradient(X,y,0,X,y,4.6);c.addColorStop(0,`rgba(255,236,190,${a})`);c.addColorStop(.35,`rgba(255,190,100,${.55*a})`);c.addColorStop(1,'rgba(255,160,60,0)');x.fillStyle=c;x.fillRect(X-5,y-5,10,10)}}}
