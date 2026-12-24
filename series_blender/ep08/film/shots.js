import*as F from'./film.js';import'./act1.js';import'./act2.js';import'./act3.js';import'./act4.js';
window.SHOTS=F.S.map(e=>[e.n,e.a,e.d]);window.CUES=F.cues;window.TOTAL=F.total();export const renderAt=F.renderAt;
