import{Hero}from'./hero.js';
export const GS=22;// a giant is this many times one of us
export async function heroes(){const H={},I=async(n,sc,o)=>{H[n]=await new Hero().init(n,sc,{em:.13,fn:n[0]=='v'?640:1024,...o})};
await I('wren',.82,{hs:1.16,wide:.96});await I('june',.60,{hs:1.24,coat:-1.0});await I('juneb',.60,{hs:1.24,coat:-1.0});await I('sol',.95*GS,{hs:1.12});await I('grand',1.10*GS,{wide:1.28,coat:-.5});
for(const[n,sc,o]of[['v_thim',1.0,{coat:-1.75,wide:1.3}],['v_cork',1.10,{coat:-1.2}],['v_peg',.74,{hs:1.16,coat:-1.2}],['v_sol',1.04,{coat:-.6,wide:1.1}],['v_wool',.92,{coat:-1.7,wide:1.08}]])await I(n,sc,o);return H}
