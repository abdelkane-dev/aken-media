import cv2,numpy as np
bl=lambda I,s:cv2.GaussianBlur(I,(0,0),s)
G=cv2.imread('dev1.jpg').astype('f4')/255;H,W=G.shape[:2];Y,X=np.mgrid[0:H,0:W].astype('f4')
# peau (visage, cou, bras, mains) : un peu moins orange et moins claire, partout pareil
L=cv2.cvtColor(G,cv2.COLOR_BGR2LAB);z=np.zeros((H,W),'u1')
cv2.ellipse(z,(600,670),(195,350),0,0,360,1,-1);cv2.fillPoly(z,[np.int32([[420,1530],[700,1560],[960,1520],[1110,1560],[1085,1720],[800,1710],[420,1735]]),np.int32([[865,1335],[1152,1400],[1152,1530],[865,1470]])],1)
S=bl(np.clip((L[...,1]-8)/6,0,1)*np.clip((L[...,0]-18)/14,0,1)*z,1.5)
L[...,0]-=S*(2.2+.10*np.clip(L[...,0]-60,0,20));L[...,1]-=S*1.6;L[...,2]-=S*3.2
G=cv2.cvtColor(L,cv2.COLOR_LAB2BGR)
# tete 7 % plus petite, ancree au cou
s=.93;ax,ay=600,900;cx,cy=ax+(605-ax)*s,ay+(645-ay)*s
r=np.sqrt(((X-cx)/(178*s))**2+((Y-cy)/(272*s))**2);w=np.clip((1.62-r)/.57,0,1);w=w*w*(3-2*w)
G=cv2.remap(G,(X+w*(X-ax)*(1/s-1)).astype('f4'),(Y+w*(Y-ay)*(1/s-1)).astype('f4'),cv2.INTER_CUBIC)
O=np.clip(G*255,0,255).astype('u1');cv2.imwrite('moi-dev.png',O)
k=cv2.imread('tshirt.jpg');j=cv2.imread('jaune-visage.jpg');M=cv2.getRotationMatrix2D((690,1000),-3.6,1);k=cv2.warpAffine(k,M,(k.shape[1],k.shape[0]))
q=lambda I:cv2.resize(I,(640,800),interpolation=cv2.INTER_AREA)
cv2.imwrite('compare-dev.png',np.hstack([q(k[330:1380,270:1110]),q(O[400:925,390:810]),q(j[0:1100,10:890])]))
