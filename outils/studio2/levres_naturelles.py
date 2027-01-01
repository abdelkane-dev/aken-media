import cv2,numpy as np
bl=lambda I,s:cv2.GaussianBlur(I,(0,0),s)
G=cv2.imread('moi-dev.png').astype('f4')/255;H,W=G.shape[:2];Y,X=np.mgrid[0:H,0:W].astype('f4')
ss=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
ln=np.interp(X,[549,575,603,630,656],[820,820.4,821.3,823,824]).astype('f4');d=Y-ln
hx=ss((66-np.abs(X-602))/26)
dn=np.minimum(np.maximum(d,0)*.20,5.2)*(1-ss((d-27)/45));up=np.minimum(np.maximum(-d,0)*.13,2.4)*(1-ss((-d-18)/22))
R=cv2.remap(G,X,(Y+hx*(dn-up)).astype('f4'),cv2.INTER_CUBIC).astype('f4')
L=cv2.cvtColor(R,cv2.COLOR_BGR2LAB);m=bl(((((X-601)/46)**2+((d-12)/13)**2)<1).astype('f4'),3)
L[...,1]-=m*np.clip(L[...,1]-19,0,20)*.4;L[...,0]-=m*(np.clip(L[...,0]-62,0,30)*.5+1.5)
O=np.clip(cv2.cvtColor(L.astype('f4'),cv2.COLOR_LAB2BGR)*255,0,255).astype('u1');cv2.imwrite('moi-dev4.png',O);cv2.imwrite('moi-dev4.jpg',O,[1,95])
A=cv2.imread('moi-dev.png');q=lambda I:cv2.resize(I[560:925,450:750],(700,852),interpolation=cv2.INTER_AREA)
cv2.imwrite('l4.png',np.hstack([q(A),q(O)]))
