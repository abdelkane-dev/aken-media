# Pose le vrai visage (photo non fournie, donnee personnelle) sur une scene coherente, puis le
# reeclaire avec la lumiere de la scene. Coordonnees reglees a la main pour une photo.
import cv2,numpy as np
G=cv2.imread('salon-debout.jpg').astype('f4');P=cv2.imread('tshirt.jpg').astype('f4');H,W=G.shape[:2]
# meme transformation partout : rotation + echelle uniforme, aucune deformation
src=np.float32([[553,857],[825,840]]);c=src.mean(0);ang=np.degrees(np.arctan2(-17,272))
K=.535;M=cv2.getRotationMatrix2D(tuple(map(float,c)),ang-1.2,K);M[:,2]+=np.float32([570.5,480])-c
pb=cv2.GaussianBlur(P,(0,0),.6);R=cv2.warpAffine(pb,M,(W,H),flags=cv2.INTER_AREA)
pts=np.float32([[424,700],[424,800],[430,870],[444,930],[458,975],[482,1032],[517,1104],[545,1162],[590,1222],[640,1254],[697,1268],[760,1256],[815,1218],[855,1165],[888,1120],[912,1075],[930,1026],[944,950],[946,870],[942,800],[938,700],[925,600],[880,510],[690,495],[500,510],[440,600]])
q=cv2.transform(pts[None],M)[0]
m=np.zeros((H*4,W*4),'u1');cv2.fillPoly(m,[(q*4).round().astype('i4')],255);m=cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype('f4')/255
m=cv2.GaussianBlur(m,(0,0),1.3)
yy,xx=np.mgrid[0:H,0:W].astype('f4')
hl=np.interp(xx[0],[425,450,475,500,530,570,610,650,675,700,725],[430,385,345,326,318,316,316,322,342,384,430])[None];top=np.clip((yy-hl)/20,0,1);top=top*top*(3-2*top);m*=top
# bord lateral doux au-dessus des pommettes (raccord avec les tempes et oreilles)
up=np.clip((530-yy)/60,0,1);side=np.clip(np.minimum(xx-q[:,0].min()-2,q[:,0].max()-2-xx)/20,0,1);m*=1-up*(1-side)
lab=lambda I:cv2.cvtColor(np.clip(I,0,255).astype('f4')/255,cv2.COLOR_BGR2LAB);bgr=lambda L:cv2.cvtColor(L.astype('f4'),cv2.COLOR_LAB2BGR)*255
LG,LR=lab(G),lab(R)
rim=cv2.GaussianBlur(((xx>422)&(xx<446)&(yy>400)&(yy<640)).astype('f4'),(0,0),3);LG[...,0]-=rim*np.clip(LG[...,0]-62,0,30)*.8
LG0=LG.copy()
z=(slice(500,600),slice(470,670));mg,mr=LG[z].reshape(-1,3).mean(0),LR[z].reshape(-1,3).mean(0);print('peau scene',mg,'vraie',mr)
# cible : sa vraie peau, a peine assombrie pour la piece
tgt=mr+np.float32([0.30*(mg[0]-mr[0]),.18*(mg[1]-mr[1]),.18*(mg[2]-mr[2])])
LR+=tgt-mr
# relief de lumiere de la scene : basses frequences de la scene, details du vrai visage
def nb(I,w,sg):
    a=cv2.GaussianBlur(w,(0,0),sg)+1e-4;return cv2.GaussianBlur(I*w,(0,0),sg)/a
fw=(m>.5).astype('f4');sk=fw*(LR[...,0]>38)*(LG[...,0]>34)
sg=20
lg,lr=nb(LG[...,0],sk,sg),nb(LR[...,0],sk,sg)
lg=lg+(np.median(lr[fw>0])-np.median(lg[fw>0]))*.55
rel=(lg-lr).clip(-16,12);print('relief',np.percentile(rel[fw>0],[2,50,98]))
LR[...,0]+=.72*rel
# meme nettete et meme contraste local que la scene
hp=lambda L,a:L-cv2.GaussianBlur(L,(0,0),a)
zz=(slice(500,560),slice(445,520));zc=(slice(330,400),slice(480,660))
e=lambda L:np.mean([hp(L,1.5)[z].std() for z in(zz,zc)])
print('grain peau scene/vrai',e(LG[...,0]),e(LR[...,0]))
d=hp(LR[...,0],1.5);LR[...,0]-=d*(1-np.clip(1.15*e(LG[...,0])/e(LR[...,0]),.70,1))
# yeux : blancs accordes a la piece
ey=((yy>462)&(yy<500)).astype('f4')*fw*np.clip((LR[...,0]-62)/15,0,1)*np.clip((14-LR[...,1])/6,0,1);LR[...,0]-=cv2.GaussianBlur(ey,(0,0),1)*6
# peau de la scene ramenee a sa vraie couleur
hue=np.clip((LG[...,1]-7)/7,0,1)*np.clip((LG[...,2]-7)/8,0,1)*np.clip((LG[...,0]-8)/10,0,1)
box=np.zeros((H,W),'f4')
for x0,x1,y0,y1 in((405,735,285,800),(190,440,1325,1520)):box[y0:y1,x0:x1]=1
hand=np.zeros((H,W),'u1');cv2.fillPoly(hand,[np.int32([[835,1725],[935,1765],[935,1810],[880,1868],[740,1880],[708,1830],[712,1790],[760,1745]])],1);box=np.maximum(box,hand)
s=cv2.GaussianBlur(hue*cv2.GaussianBlur(box,(0,0),4),(0,0),1.5)
LG2=LG+s[...,None]*(tgt-mg)*np.float32([.9,1,1])*(1-.6*cv2.GaussianBlur(hand.astype('f4'),(0,0),4))[...,None]
# cou et oreilles : meme teinte que le bas du visage
nk=s*(1-m)*((yy>430)&(yy<800)&(xx>405)&(xx<735)).astype('f4');w=nk>.5
fz=(m>.9)&(yy>560)&(yy<680)&(LR[...,0]>45)
mn,mf=np.median(LG2[w],0),np.median(LR[fz],0);print('cou',mn,'joues',mf)
LG2[...,1:]+=nk[...,None]*(mf-mn)[1:]*.6
# ombre de la nouvelle machoire sur le cou
sh=cv2.GaussianBlur((m>.5).astype('f4'),(0,0),9);sh=np.roll(sh,10,0)*np.clip((yy-600)/60,0,1)*(1-m);LG2[...,0]-=sh*9*s
G2,R2=bgr(LG2),bgr(LR)
O=R2*m[...,None]+G2*(1-m[...,None])
O=cv2.GaussianBlur(O,(0,0),.35)
# grain commun sur toute l'image
n=cv2.GaussianBlur(np.random.default_rng(3).normal(0,1,(H,W)).astype('f4'),(0,0),.7)*3.2;O+=n[...,None]
cv2.imwrite('moi-salon-v2.png',np.clip(O,0,255).astype('u1'))
C=O[180:820,330:850];T=P[300:1300,330:1030];T=cv2.resize(T,(int(700*.96),960));cv2.imwrite('essai-z2.png',np.hstack([cv2.resize(C,(780,960),interpolation=cv2.INTER_CUBIC),T]).clip(0,255))
