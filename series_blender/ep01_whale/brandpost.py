import cv2, numpy as np
for n,o in (('pdp','VeryBounce_photo_de_profil_v2'),('ban','VeryBounce_banniere_YouTube_v2')):
    im=cv2.imread(f'out/{n}.png').astype(np.float32); H,W=im.shape[:2]; k=H/1440
    im=np.clip(im+.5*(im-cv2.GaussianBlur(im,(0,0),1.4)),0,255)
    x=im/255; x=np.clip((x-.04)/.90,0,1); x=x**1.12; x=x+.22*(x-.5)*(1-np.abs(2*x-1)); l=x.mean(2,keepdims=True); x=np.clip(l+(x-l)*1.28,0,1)
    b=cv2.GaussianBlur(np.clip(x-.8,0,1),(0,0),26*k)*.7; x=1-(1-x)*(1-b)
    yy,xx=np.mgrid[0:H,0:W]; v=1-.35*np.clip(((xx-W/2)/(W*.6))**2+((yy-H/2)/(H*.6))**2-.35,0,1); x=x*v[...,None]
    cv2.imwrite(f'final/{o}.png',(np.clip(x,0,1)*255).astype(np.uint8))
