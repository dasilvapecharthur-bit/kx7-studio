import{T,V,U,scene,lerp,cl}from'./fast5.js';
export const PM=(c,o={})=>new T.MeshStandardMaterial({color:c,roughness:.5,...o});
export const grp=(p,par)=>{const g=new T.Group();if(!par){g.rotation.x=-Math.PI/2;scene.add(g);const r=new T.Group();g.add(r);r.w=g;return r}par.add(g);return g};
export const add=(g,geo,m,p=[0,0,0],r=[0,0,0],s=1)=>{const o=new T.Mesh(geo,m);o.position.set(...p);o.rotation.set(...r);typeof s=='number'?o.scale.setScalar(s):o.scale.set(...s);o.castShadow=o.receiveShadow=true;g.add(o);return o};
