"""Decode elev.png (16-bit, metres+12000) -> elev.f16 for the GPU, and solve the sea-level table for a slowing Earth."""
import cv2,numpy as np,json
el=cv2.imread('elev.png',-1).astype(np.float32)-12000
H,W=el.shape
el[::-1].astype(np.float16).tofile('elev.f16')
lat=np.deg2rad(90-(np.arange(H)+.5)/H*180);A=np.cos(lat)[:,None]*np.ones((1,W));A/=A.sum()
V=-(np.minimum(el,0)*A).sum();T=[]
for i in range(21):                       # s = spin / today's spin
    s=i/20;off=-(1-s*s)*11030*np.cos(lat)[:,None]**2;lo,hi=-3000,14000
    for _ in range(32):
        C=(lo+hi)/2
        if (np.maximum(C+off-el,0)*A).sum()>V:hi=C
        else:lo=C
    T.append(round(C,1))
json.dump(T,open('sea.json','w'));print(W,H,T)
