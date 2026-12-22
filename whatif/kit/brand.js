// t=0 profile (square crop centre 1080x1080) | 1 banner | 2 thumbnail ep01
import * as K from './kit.js';const{C}=K,x=K.X;export const D=3;const G=K.Globe();
export const F=t=>{t=Math.round(t);
if(t==0){G.set({lat:36,lon:-22,d:3.75,spin:0,sun:[48,-50],night:.2});K.show(G,{vig:0,bloom:.25});K.text('IF',960,800,690,{c:C.acc,al:'center',sh:.85})}
if(t==1){G.set({lat:26,lon:-40,d:2.35,spin:0,oy:-560,sun:[50,-60],night:.16,fov:40});K.show(G,{vig:.5,bloom:.3});x.fillStyle='rgba(5,9,18,.42)';x.fillRect(0,0,1920,1080);K.text('WHAT IF?',960,590,205,{al:'center',c:C.acc,sh:.9});K.text('EXTREME SCENARIOS. REAL MAPS. REAL PHYSICS.',960,655,44,{al:'center',f:'B',sh:.9})}
if(t==2){G.set({lat:38,lon:-18,d:3.1,spin:0,ox:400,sun:[46,-46],night:.2,roll:-.08});K.show(G,{vig:.25,bloom:.3});K.text('EARTH',70,330,300,{sh:.9});K.text('STOPS',70,640,300,{c:C.acc,sh:.9});K.plate('WHO SURVIVES?',74,900,130,{bg:C.red,c:'#fff'})}};
