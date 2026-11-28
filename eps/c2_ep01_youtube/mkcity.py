import numpy as np, cv2, random
W,H=1400,1800
img=np.zeros((H,W,3),np.float32)
for y in range(H):
    k=y/H; img[y]=np.array([.03,.05,.16])*(1-k)+np.array([.10,.16,.42])*k
rng=random.Random(3)
# stars
for i in range(150): img[rng.randrange(0,H//2),rng.randrange(W)]=(.7,.75,1)
def layer(base_y,hmin,hmax,col,wincol,winp,scale,blur):
    L=np.zeros_like(img); A=np.zeros((H,W),np.float32)
    x=-20
    while x<W:
        w=rng.randint(int(60*scale),int(170*scale)); h=rng.randint(hmin,hmax); top=base_y-h
        c=np.array(col)*rng.uniform(.8,1.15)
        L[top:base_y,x:x+w]=c; A[top:base_y,x:x+w]=1
        if rng.random()<.3: L[top-int(30*scale):top,x+w//3:x+w//3+int(8*scale)]=c; A[top-int(30*scale):top,x+w//3:x+w//3+int(8*scale)]=1
        ws=int(9*scale); gap=int(18*scale)
        for wy in range(top+gap,base_y-ws,gap):
            for wx in range(x+int(8*scale),x+w-ws,gap):
                if rng.random()<winp:
                    wc=np.array(wincol[rng.randrange(len(wincol))])*rng.uniform(.6,1.1)
                    L[wy:wy+ws,wx:wx+int(ws*.8)]=wc
        x+=w+rng.randint(0,int(14*scale))
    if blur: L=cv2.GaussianBlur(L,(0,0),blur); A=cv2.GaussianBlur(A,(0,0),blur)
    return L,A
for base,hmin,hmax,col,p,s,b in [(H,500,1100,(.07,.09,.22),.35,.8,2.2),(H,350,900,(.045,.06,.16),.45,1.0,1.0),(H,150,600,(.025,.035,.1),.55,1.3,0)]:
    L,A=layer(base,hmin,hmax,col,[(1,.85,.5),(.6,.85,1),(1,.95,.8),(.5,1,1)],p,s,b)
    img=img*(1-A[...,None])+L*A[...,None]
glow=cv2.GaussianBlur(img,(0,0),12); img=np.clip(img+glow*.6,0,1)
cv2.imwrite('plates/city.png',(img[...,::-1]*255).astype(np.uint8))
