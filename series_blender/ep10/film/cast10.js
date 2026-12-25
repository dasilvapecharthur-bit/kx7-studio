import{Hero}from'./hero.js';const sc=(a,b,o={})=>({par:'c',side:1,at:[-.30,.62,1.05],dir:[-.1,1,-.35],n:12,len:2.3,w:.25,th:.065,g:15,dr:1.7,cr:.86,band:i=>i%4==3?b:a,fold:.5,...o});
export async function heroes(){const H={},I=async(n,s,o)=>{H[n]=await new Hero().init(n,s,{em:.12,...o})};
 for(const n of['boy','boyi'])await I(n,.82,{coat:-1.0,hs:1.17,em:.16,chains:[sc('#c83a2c','#f0e4c8')]});
 await I('old',1.02,{coat:-1.45,em:.14,stoop:.12,chains:[sc('#a8342a','#e0d4b8',{len:2.7})]});await I('post',1.92,{coat:-1.95,hs:.70,em:.95});
 await I('baker',1.08,{coat:-1.0});await I('mayor',1.08,{coat:-1.75});await I('mom',1.0,{coat:-1.8});await I('teach',1.06,{coat:-1.8});await I('broa',1.06,{coat:-.8,stoop:.06});await I('brob',1.06,{coat:-.8,stoop:.06});await I('girl',.80,{coat:-.9,hs:1.17,em:.16});return H}
