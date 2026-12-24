import{Hero}from'./hero.js';const FUR=c=>({col:c});
export async function heroes(){const H={},I=async(n,sc,o)=>{H[n]=await new Hero().init(n,sc,{em:.10,...o})};
 await I('boy',.80,{coat:-1.0,hs:1.17,em:.16,chains:[{par:'c',side:1,at:[-.30,.62,1.05],dir:[-.1,1,-.35],n:12,len:2.3,w:.25,th:.065,g:15,dr:1.7,cr:.86,band:i=>i%4==3?'#e8dcc4':'#d8683a',fold:.5}]});
 await I('girl',.78,{coat:-1.15,hs:1.17,em:.16});await I('mom',1.02,{coat:-1.75});await I('mayor',1.10,{coat:-1.75});await I('baker',1.06,{coat:-1.0});await I('teacher',1.10,{coat:-1.75});await I('twa',.98,{coat:-1.2});await I('twb',.98,{coat:-1.2});await I('candle',1.0,{coat:-1.75,stoop:.17});
 await I('man',1.08,{coat:-1.55,em:.14,chains:[{par:'c',side:1,at:[-.30,.62,1.05],dir:[-.1,1,-.35],n:12,len:2.7,w:.27,th:.065,g:15,dr:1.7,cr:.86,band:i=>i%4==3?'#e8dcc4':'#b8583a',fold:.5}]});
 await I('guest',1.06,{coat:-1.75});await I('fa',1.05,{});await I('fm',1.0,{coat:-1.7});await I('fk',.78,{hs:1.17,coat:-.9});return H}
