import {T,B,building,tree,lamp,car,clouds,sky,scene,rng,lerp,plane} from './engine.js';
export const ST={x:-250,z:150};            // stadium centre
export function town(){const G=new T.Group(),r=rng(11);const near=new B(),far=new B(),gr=new B();
 gr.box(0,-1.1,-100,2400,2,2400,'#7ccf5a');gr.box(0,-.62,-170,620,1.14,390,'#a3a9b6');      // asphalt slab under town
 gr.box(0,-.58,95,236,1.16,140,'#e9dcc3');                                                     // plaza
 for(let i=-11;i<=11;i++)for(let j=0;j<13;j++)if((i+j)%2)gr.box(i*10,.01,31+j*10.6,9.8,.03,10.4,'#dccaa6');
 // blocks : main street x in [-9,9], sidewalks to 15
 const cx=[],BW=52,RW=18;for(let i=-4;i<=3;i++)cx.push((i+.5)*(BW+RW));const rows=[];for(let j=0;j<5;j++)rows.push(-6-37-j*(66+RW-4));
 let sd=1;for(const z of rows){for(const x of cx){gr.box(x,.02,z,BW,.5,70,'#d9d5cc');gr.box(x,.05,z,BW-1.2,.5,68.8,'#e8e4da');gr.box(x,.08,z,BW-13,.5,56,'#8fd46a');
   const hot=Math.abs(x)<40&&z>-220,mid=z>-140;const b=hot?near:far;
   for(const s of[-1,1])for(let k=0;k<4;k++){const w=lerp(12.5,15.6,r()),d=lerp(11,14,r()),h=[13,15,18,20,24,12][r()*6|0]+(hot?0:r()*10),zz=z+(k-1.5)*16.4,fx=x+s*(BW/2-6-d/2);building(b,fx,zz,s*Math.PI/2,w,d,h,sd++,hot&&((x>0&&s<0)||(x<0&&s>0))?2:(hot||mid?1:0),hot&&k%2==0)}
   for(let k=0;k<5;k++){tree(hot?near:far,x+(r()-.5)*8,z-26+k*13,lerp(.9,1.4,r()),sd+k)}
   if(hot){const s=x>0?-1:1,ex=x+s*(BW/2-1.8);const fr=x>0&&z>-60;for(let k=0;k<4;k++){if(!(fr&&k==2))lamp(near,ex,z-24+k*17,s);if(!(fr&&k>1))tree(near,ex,z-32+k*17,.72,k+sd)}
     for(let k=0;k<3;k++){if(fr&&k)continue;const zz=z-20+k*19;near.on(ex-s*2,0,zz,1,1.1,4,'#a8683a');near.on(ex-s*2.5,1.1,zz,.25,1.3,4,'#b87a48')}if(!fr){near.cyl(ex,.9,z+6,.42,.5,1.8,'#e8453c',{n:10});near.sph(ex,1.9,z+6,.42,.35,.42,'#e8453c')}}}
  }
 for(let i=-4;i<=4;i++){const x=i*70;for(let z=-6;z>-400;z-=9)gr.box(x,-.03,z,.5,.05,4,'#fff6d8')}
 for(const z of rows)for(let x=-280;x<280;x+=9)gr.box(x,-.03,z-42,4,.05,.5,'#fff6d8');
 for(const z of rows)for(let k=0;k<7;k++)gr.box(-7.8+k*2.6,-.02,z+38.4,1.4,.05,5,'#ffffff');
 // side blocks around plaza
 for(const s of[-1,1])for(let k=0;k<8;k++){building(far,s*(136+ (k%2)*3),18+k*20,-s*Math.PI/2,16,13,lerp(14,24,r()),sd++,1);tree(far,s*122,26+k*20,1.3,k)}
 for(const i of[0,1,7,8]){tree(far,-104+i*26,172,1.5,i)}
 // cars
 const cc=['#e8453c','#2f8fe0','#ffd23a','#ffffff','#22a96b','#ff8a3a'];for(const[x,z,i]of[[-5.8,-60,0],[5.8,-95,1],[-5.8,-128,2],[5.8,-160,4],[-5.8,-190,5]])car(near,x,z,x>0?Math.PI:0,cc[i]);
 for(let k=0;k<44;k++){const x=(((r()*8)|0)-4)*70;if(x==0)continue;car(far,x+(r()<.5?-4.5:4.5),-20-r()*350,r()<.5?0:Math.PI,cc[r()*6|0])}
 // stadium
 const S=ST;gr.box(S.x,.0,S.z,170,.6,170,'#d9d5cc');for(let i=0;i<40;i++){const a=i/40*6.2832,x=S.x+Math.cos(a)*62,z=S.z+Math.sin(a)*62;far.box(x,12,z,14,24,10.4,i%2?'#f3f1ea':'#e4e8ee',{ry:-a});far.box(x,25,z,15.5,2,10.8,'#2f8fe0',{ry:-a});far.box(S.x+Math.cos(a)*54,15,S.z+Math.sin(a)*54,7,14,8.8,i%2?'#e8453c':'#ffffff',{ry:-a,rz:.0});if(i%5==0){far.box(x,40,z,1.6,32,1.6,'#5a6475');far.box(x-Math.cos(a)*2,56,z-Math.sin(a)*2,3,7,10,'#fffbe0',{ry:-a,k:'e'})}}
 // hills
 for(let i=0;i<46;i++){const a=i/46*6.283,q=lerp(620,980,r()),h=lerp(40,150,r());far.sph(Math.cos(a)*q,-14,Math.sin(a)*q-100,lerp(110,210,r()),h,lerp(110,210,r()),['#6cc04f','#5fb255','#83d062'][i%3],{n:14,m:9})}
 for(let i=0;i<260;i++){const a=r()*6.283,q=lerp(390,620,r());tree(far,Math.cos(a)*q,Math.sin(a)*q-100,lerp(1.6,3,r()),i)}
 const a=near.build(),b=far.build(),c=gr.build(false);G.add(a,b,c);G.near=a;return G}
export function crane(){const b=new B(),Y='#ffb21a';for(let y=0;y<62;y+=5){for(const[x,z]of[[-1.8,-1.8],[1.8,-1.8],[-1.8,1.8],[1.8,1.8]])b.box(x,y+2.5,z,.5,5,.5,Y);for(const s of[-1.8,1.8]){b.box(0,y,s,3.6,.4,.4,Y);b.box(s,y,0,.4,.4,3.6,Y);b.box(0,y+2.5,s,.35,6.2,.35,Y,{rz:.62})}}b.box(0,64,0,5,5,5,'#e8453c',{r:.4});b.box(2.6,64.5,1,.2,2.6,2.6,'#9bd6f5');for(let x=-20;x<48;x+=4){b.box(x+2,67,-1.2,4,.5,.5,Y);b.box(x+2,67,1.2,4,.5,.5,Y);b.box(x+2,69.6,0,4,.5,.5,Y);b.box(x+2,68.3,1,.35,4.2,.35,Y,{rz:.9});b.box(x+2,68.3,-1,.35,4.2,.35,Y,{rz:-.9})}b.box(-18,65,0,5,4,4,'#8d99a6');b.box(38,54,0,.25,25,.25,'#333');b.box(38,41,0,2,1.4,1,'#e8453c');return b.build()}
export function shoebox(o={}){const G=new T.Group(),b=new B(),c='#d98c4a',c2='#b86f35',w=4.4,h=2.5,d=2.6;   // units: tiny-person scale (person = 5.35)
 const s=2.4;b.box(0,h*s/2,-d*s/2,w*s,h*s,.16,c);b.box(-w*s/2,h*s/2,0,.16,h*s,d*s,c2);b.box(w*s/2,h*s/2,0,.16,h*s,d*s,c2);b.box(0,.08,0,w*s,.16,d*s,c);const F=d*s/2; // front with door+windows
 b.box(-3.6,h*s/2,F,3.36,h*s,.16,c);b.box(3.9,h*s/2,F,2.76,h*s,.16,c);b.box(.0,h*s-.55,F,5.1,1.1,.16,c);b.box(1.95,2.45,F,1.2,4.9,.16,c);b.box(-1.55,2.45,F,.8,4.9,.16,c);
 b.on(-.0,0,F+.02,2.5,4.7,.14,'#3f8fe0');b.box(.8,2.3,F+.16,.22,.22,.22,'#ffd23a');for(const x of[-3.7,3.9]){b.box(x,3.1,F+.1,1.7,1.7,.08,'#fff3b8',{k:'e'});b.box(x,3.1,F+.15,.12,1.7,.08,'#7a4a24');b.box(x,3.1,F+.15,1.7,.12,.08,'#7a4a24');for(const q of[-1,1]){b.box(x+q*.95,3.1,F+.13,.16,2.1,.1,'#7a4a24');b.box(x,3.1+q*.95,F+.13,2,.16,.1,'#7a4a24')}}
 b.cyl(6.6,1.4,F+1,.1,.1,2.8,'#ffffff');b.box(6.6,3,F+1,.7,.8,1.2,'#e8453c',{r:.15});b.on(0,0,F+1.2,2.6,.06,1.5,'#22a96b');G.add(b.build());
 const L=new T.Group(),l=new B();l.box(0,.5,0,w*s+.5,1.1,d*s+.5,'#e8453c',{r:.08});l.box(0,.5,F+.27,w*s*.62,.7,.05,'#ffffff');l.cyl(3,2,-1,.38,.38,3,'#ffffff');for(let i=0;i<3;i++)l.cyl(3,.95+i*1,-1,.4,.4,.45,'#e8453c');L.add(l.build());L.position.y=h*s-.35;G.add(L);G.lid=L;const t=plane(5.4,.62,(x,W,H)=>{x.fillStyle='#fff';x.fillRect(0,0,W,H);x.fillStyle='#e8453c';x.font='900 '+H*.8+'px Lil';x.textAlign='center';x.textBaseline='middle';x.fillText('SUPER SHOES  SIZE 9',W/2,H*.56)},1024);t.position.set(0,.5,F+.31);L.add(t);return G}
export function classroom(){const b=new B();b.box(0,-.2,0,44,.4,40,'#d9a566');for(let i=-10;i<=10;i++)b.box(i*2.1,.02,0,.06,.02,40,'#b98548');b.box(0,9,-20,44,18,.4,'#ffe9b8');b.box(-22,9,0,.4,18,40,'#bfe3d0');b.box(22,9,0,.4,18,40,'#bfe3d0');b.box(0,18,0,44,.4,40,'#ffffff');b.box(0,9.3,-19.7,24,9,.3,'#a8683a');b.box(0,9.3,-19.6,23,8,.3,'#2c6b4f');for(const z of[-10,2,14])for(const s of[-1,1]){b.box(s*21.7,9.5,z,.3,7,8,'#fff');b.box(s*21.6,9.5,z,.35,6.2,7.2,'#a9e0ff',{k:'e'});b.box(s*21.5,9.5,z,.4,.25,7.2,'#fff')}
 for(let i=-2;i<=2;i++)for(let j=0;j<3;j++){if(i==0&&j==0)continue;desk(b,i*7.6,-3+j*8)}desk(b,0,-3);b.box(-14,2.6,-15,8,.5,4,'#a8683a',{r:.1});b.on(-14,0,-15,7.4,2.6,3.4,'#b87a48');b.box(-15.5,3.4,-15,1.6,1.1,1.2,'#e8453c',{r:.2});b.sph(-12,3.4,-15,.55,.55,.55,'#ff4b3a');return b.build(false)}
function desk(b,x,z){b.box(x,3.1,z,4.6,.3,2.8,'#f0b870',{r:.08});for(const s of[-1,1])for(const q of[-1,1])b.box(x+s*2,1.5,z+q*1.1,.2,3,.2,'#8d99a6');b.box(x,1.9,z+2.7,2.2,.25,2,'#3f8fe0',{r:.08});b.box(x,3.4,z+3.6,2.2,2.4,.25,'#3f8fe0',{r:.08})}
export function poster(w,sc=1,txt='MISSING'){return plane(w,w*1.38,(x,W,H)=>{x.fillStyle='#fffdf4';x.fillRect(0,0,W,H);x.fillStyle='#e02424';x.fillRect(0,0,W,H*.2);x.fillStyle='#fff';x.font='900 '+H*.155+'px Lil';x.textAlign='center';x.textBaseline='middle';x.fillText(txt,W/2,H*.108);x.fillStyle='#a9dcff';x.fillRect(W*.13,H*.24,W*.74,H*.5);x.save();x.beginPath();x.rect(W*.13,H*.24,W*.74,H*.5);x.clip();const u=W/100;x.fillStyle='#ffc933';x.beginPath();x.roundRect(22*u,H*.62,56*u,60*u,8*u);x.fill();x.fillStyle='#f6c9a0';x.beginPath();x.roundRect(29*u,H*.33,42*u,40*u,8*u);x.fill();x.fillStyle='#4a2c1a';for(const[a,b,q]of[[32,.31,13],[44,.285,15],[57,.29,14],[67,.32,11],[38,.345,10],[52,.34,11],[64,.35,9]]){x.beginPath();x.roundRect((a-q/2)*u,H*b,q*u,q*.9*u,3*u);x.fill()}x.fillStyle='#1c1622';for(const s of[-1,1]){x.beginPath();x.ellipse((50+s*9)*u,H*.33+21*u,3*u,4.3*u,0,0,7);x.fill()}x.strokeStyle='#1c1622';x.lineWidth=1.6*u;x.beginPath();x.moveTo(44*u,H*.33+30*u);x.quadraticCurveTo(50*u,H*.33+35*u,56*u,H*.33+30*u);x.stroke();x.restore();x.fillStyle='#1c1622';x.font='900 '+H*.15+'px Lil';x.fillText('LEO',W/2,H*.83);x.font='900 '+H*.052+'px Lil';x.fillStyle='#e02424';x.fillText('LAST SEEN: THIS MORNING',W/2,H*.935)},512*sc)}
