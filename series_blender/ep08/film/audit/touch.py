import json,numpy as np
R=json.load(open('a0.json'))+json.load(open('a1.json'))
def f(h,a,b,P):
    for t0 in np.arange(a,b,.35):
        r=min(R,key=lambda r:abs(r['t']-t0));o=r['o'].get(h)
        if o:print(f"{t0:.2f}",h,'G',np.round(np.array(o['h0'])-P,2)[:2],'D',np.round(np.array(o['h1'])-P,2)[:2])
f('amos',.2,3,np.array([2.75,-2.55,0]));f('amos',12,14,np.array([2.75,-2.55,0]));f('nell',63.7,67.2,np.array([2.75,-2.55,0]));f('nell',27.3,29,np.array([-5.92,4.9,0]));f('nell',103,104.5,np.array([5.5,-4.86,0]));f('amos',33.8,36,np.array([2.75,-2.55,0]))
