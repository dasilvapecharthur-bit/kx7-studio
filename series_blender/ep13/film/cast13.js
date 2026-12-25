import{Hero}from'./hero.js';
export async function heroes(){const H={},I=async(n,sc,o)=>{H[n]=await new Hero().init(n,sc,{em:.12,fn:n[0]=='v'?640:1024,...o})};
await I('pip',.80,{hs:1.17,em:.16,coat:-.7,wide:.95});await I('pa',1.08,{wide:1.36,coat:-.5});await I('ma',1.02,{coat:-1.75});await I('nan',.88,{coat:-1.7,hs:1.05,wide:1.1});
for(const[n,sc,o]of[['v_mask',1.06,{}],['v_pan',1.0,{coat:-1.4,wide:1.1}],['v_mud',.98,{coat:-1.7}],['v_smith',1.14,{wide:1.42}],['v_braid',1.0,{coat:-1.75}],['v_quilt',1.02,{coat:-1.2,wide:1.2}],['v_owl',.76,{hs:1.16}],['v_twin',.74,{hs:1.16,coat:-1.3}],['v_sock',1.1,{coat:-1.75}],['v_red',.98,{coat:-1.6}],['v_pearl',1.04,{coat:-1.75,wide:1.3}],['v_bald',1.08,{}]])await I(n,sc,o);return H}
