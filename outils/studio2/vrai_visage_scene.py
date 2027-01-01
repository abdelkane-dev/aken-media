# Pose le vrai visage (photo non fournie, donnee personnelle) sur une scene coherente :
# echelle uniforme, lumiere, peau et grain accordes. Coordonnees reglees a la main pour une photo.
import cv2,numpy as np
G=cv2.imread('salon-debout.jpg').astype('f4');P=cv2.imread('tshirt.jpg').astype('f4');H,W=G.shape[:2]
# meme transformation partout : rotation + echelle uniforme, aucune deformation
src=np.float32([[553,857],[825,840]]);c=src.mean(0);ang=np.degrees(np.arctan2(-17,272))
K=.535;M=cv2.getRotationMatrix2D(tuple(map(float,c)),ang-1.2,K);M[:,2]+=np.float32([570.5,480])-c
pb=cv2.GaussianBlur(P,(0,0),.6);R=cv2.warpAffine(pb,M,(W,H),flags=cv2.INTER_AREA)
pts=np.float32([[424,700],[424,800],[430,870],[444,930],[458,975],[482,1032],[517,1104],[545,1162],[590,1222],[640,1254],[697,1268],[760,1256],[815,1218],[855,1165],[888,1120],[912,1075],[930,1026],[944,950],[946,870],[942,800],[938,700],[880,600],[690,585],[500,600]])
q=cv2.transform(pts[None],M)[0]
m=np.zeros((H*4,W*4),'u1');cv2.fillPoly(m,[(q*4).round().astype('i4')],255);m=cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype('f4')/255
m=cv2.GaussianBlur(m,(0,0),1.3)
yy,xx=np.mgrid[0:H,0:W].astype('f4')
top=np.clip((yy-345)/62,0,1);top=top*top*(3-2*top);m*=top
# bord lateral doux au-dessus des pommettes (raccord avec les tempes et oreilles)
up=np.clip((530-yy)/60,0,1);side=np.clip(np.minimum(xx-q[:,0].min()-2,q[:,0].max()-2-xx)/20,0,1);m*=1-up*(1-side)
lab=lambda I:cv2.cvtColor(np.clip(I,0,255).astype('f4')/255,cv2.COLOR_BGR2LAB);bgr=lambda L:cv2.cvtColor(L.astype('f4'),cv2.COLOR_LAB2BGR)*255
LG,LR=lab(G),lab(R)
z=(slice(500,600),slice(470,670));mg,mr=LG[z].reshape(-1,3).mean(0),LR[z].reshape(-1,3).mean(0);print('peau scene',mg,'vraie',mr)
# cible : sa vraie peau, a peine assombrie pour la piece
tgt=mr+np.float32([0.30*(mg[0]-mr[0]),.18*(mg[1]-mr[1]),.18*(mg[2]-mr[2])])
LR+=tgt-mr
# lumiere de la fenetre : gauche plus claire, droite plus sombre
g=np.clip((570-xx)/150,-1,1);LR[...,0]+=g*3.2
# peau de la scene ramenee a sa vraie couleur
hue=np.clip((LG[...,1]-7)/7,0,1)*np.clip((LG[...,2]-7)/8,0,1)*np.clip((LG[...,0]-8)/10,0,1)
box=np.zeros((H,W),'f4')
for x0,x1,y0,y1 in((405,735,285,800),(190,440,1325,1520)):box[y0:y1,x0:x1]=1
hand=np.zeros((H,W),'u1');cv2.fillPoly(hand,[np.int32([[835,1725],[935,1765],[935,1810],[880,1868],[740,1880],[708,1830],[712,1790],[760,1745]])],1);box=np.maximum(box,hand)
s=cv2.GaussianBlur(hue*cv2.GaussianBlur(box,(0,0),4),(0,0),1.5)
LG2=LG+s[...,None]*(tgt-mg)*np.float32([.9,1,1])*(1-.6*cv2.GaussianBlur(hand.astype('f4'),(0,0),4))[...,None]
# ombre de la nouvelle machoire sur le cou
sh=cv2.GaussianBlur((m>.5).astype('f4'),(0,0),9);sh=np.roll(sh,10,0)*np.clip((yy-600)/60,0,1)*(1-m);LG2[...,0]-=sh*9*s
G2,R2=bgr(LG2),bgr(LR)
O=R2*m[...,None]+G2*(1-m[...,None])
# grain commun sur toute l'image
n=cv2.GaussianBlur(np.random.default_rng(3).normal(0,1,(H,W)).astype('f4'),(0,0),.7)*3.2;O+=n[...,None]
cv2.imwrite('moi-salon-debout.png',np.clip(O,0,255).astype('u1'))
C=O[180:820,330:850];T=P[300:1300,330:1030];T=cv2.resize(T,(int(700*.96),960));cv2.imwrite('essai-z.png',np.hstack([cv2.resize(C,(780,960),interpolation=cv2.INTER_CUBIC),T]).clip(0,255))
