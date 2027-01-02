import cv2,numpy as np
bl=lambda I,s:cv2.GaussianBlur(I,(0,0),s)
ss=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
B=cv2.imread('bureau2-brut.jpg');G=B.astype('f4')/255;H,W=G.shape[:2];Y,X=np.mgrid[0:H,0:W].astype('f4')
# levres : un peu moins epaisses, ancrees sur la ligne de la bouche
ln=np.interp(X,[522,560,595,630,666],[895,896,898,897,898]).astype('f4');d=Y-ln;hx=ss((80-np.abs(X-594))/30)
dn=np.minimum(np.maximum(d,0)*.17,5.2)*(1-ss((d-32)/50));up=np.minimum(np.maximum(-d,0)*.11,2.2)*(1-ss((-d-20)/24))
R=cv2.remap(G,X,(Y+hx*(dn-up)).astype('f4'),cv2.INTER_CUBIC).astype('f4')
L=cv2.cvtColor(R,cv2.COLOR_BGR2LAB)
m=bl(((((X-594)/62)**2+((d-10)/17)**2)<1).astype('f4'),4)
L[...,1]-=m*np.clip(L[...,1]-16,0,20)*.12
# peau moins orange, visage cou et main ensemble
z=np.zeros((H,W),'u1');cv2.ellipse(z,(585,770),(215,345),0,0,360,1,-1);cv2.rectangle(z,(872,1530),(1000,1775),1,-1)
S=bl(np.clip((L[...,1]-8)/6,0,1)*np.clip((L[...,0]-15)/12,0,1)*z,2)
L[...,0]-=S*.10*np.clip(L[...,0]-55,0,25);L[...,1]-=S*(1.2+.18*np.clip(L[...,1]-18,0,15));L[...,2]-=S*(2.2+.15*np.clip(L[...,2]-22,0,20))
O=np.clip(cv2.cvtColor(L.astype('f4'),cv2.COLOR_LAB2BGR)*255,0,255).astype('u1')
cv2.imwrite('bureau2.png',O);cv2.imwrite('bureau2.jpg',O,[1,95])
q=lambda I:cv2.resize(I,(620,800),interpolation=cv2.INTER_AREA)
j=cv2.imread('jaune-visage.jpg')
cv2.imwrite('bureau2-compare.jpg',np.hstack([q(B[420:1030,355:828]),q(O[420:1030,355:828]),q(j[0:1100,10:863])]),[1,92])
