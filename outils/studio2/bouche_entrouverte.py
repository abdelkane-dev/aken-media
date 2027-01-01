import cv2,numpy as np
bl=lambda I,s:cv2.GaussianBlur(I,(0,0),s)
G=cv2.imread('moi-dev.png').astype('f4')/255;H,W=G.shape[:2];Y,X=np.mgrid[0:H,0:W].astype('f4')
ss=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
ln=np.interp(X,[549,575,603,630,656],[820,820.4,821.3,823,824]).astype('f4')
u=(X-601)/42;g=5.6*np.clip(1-u*u,0,1)**.85           # ouverture, plus basse au centre
d=Y-ln
# la levre du bas et un peu la machoire descendent ; la levre du haut remonte a peine
up=1.1*np.clip(1-u*u,0,1)*ss(1-np.abs(d+4)/16)*(d<0)
fall=1-ss((d-30)/45)
sy=np.where(d<0,Y+up,Y-np.minimum(g,np.maximum(d,0))*fall)
k=np.exp(-((Y-ln)/24)**2)                                   # bouche 5 % moins etiree, coins souples
sx=X+k*(np.exp(-((X-552)/16)**2)*-2.6+np.exp(-((X-654)/15)**2)*3.2)
R=cv2.remap(G,sx.astype('f4'),sy.astype('f4'),cv2.INTER_CUBIC)
# interieur de la bouche : ombre chaude, dents a peine visibles
a=ss((d+2.9)/1.5)*ss((g-d+.5)/1.5)*(g>.6);a=bl(a.astype('f4'),.6)
t=np.clip(d/np.maximum(g,.1),0,1)
I=np.zeros_like(G);I[...]=np.float32([.085,.085,.16])
te=(ss((t-.12)/.15)*ss((.72-t)/.25)*np.clip(1-(u/.62)**2,0,1)**.6)[...,None]
gap=(1-.18*(np.abs(((X-601)/7.2+.5)%1-.5)<.07))[...,None]
I=I*(1-te*.4)+np.float32([.33,.37,.45])*te*.4*gap
R=R*(1-a[...,None])+bl(I,.7)*a[...,None]
# levre du bas : rose un peu moins vif, moins brillante
L=cv2.cvtColor(R.astype("f4"),cv2.COLOR_BGR2LAB);m=bl(((((X-601)/46)**2+((Y-ln-g-14)/15)**2)<1).astype('f4'),3)*(1-a)
L[...,1]-=m*np.clip(L[...,1]-20,0,20)*.35;L[...,0]-=m*np.clip(L[...,0]-64,0,30)*.45
O=np.clip(cv2.cvtColor(L.astype("f4"),cv2.COLOR_LAB2BGR)*255,0,255).astype('u1');cv2.imwrite('moi-dev2.png',O)
A=cv2.imread('moi-dev.png');q=lambda I:cv2.resize(I[400:925,390:810],(800,1000),interpolation=cv2.INTER_AREA)
cv2.imwrite('avant-apres-levres.png',np.hstack([q(A),q(O)]))
