# Corrections du portrait du salon a partir de ses vraies photos (images non fournies, donnees personnelles).
import cv2,numpy as np
bl=lambda I,s:cv2.GaussianBlur(I,(0,0),s)
G=cv2.imread('n4.jpg').astype('f4')/255;H,W=G.shape[:2];Y,X=np.mgrid[0:H,0:W].astype('f4')
F=lambda P:np.int32([[390+a/3,220+b/3] for a,b in P])
rg=np.random.default_rng(3);N=lambda s:(lambda n:n/n.std())(bl(rg.normal(0,1,(H,W)).astype('f4'),s))
# 1. seulement les deux petits trous ; le reste de la coupe n'est pas touche
def fill(P,sx,sy,sf=2.2,op=1.):
    global G
    a=np.zeros((H,W),'u1');cv2.fillPoly(a,[F(P)],1);a0=bl(a.astype('f4'),sf)
    a=np.clip(a0*1.1+N(.9)*.16*(1-np.abs(2*np.clip(a0,0,1)-1)),0,1)*op
    S=cv2.warpAffine(G,np.float32([[1,0,-sx],[0,1,-sy]]),(W,H));l=cv2.cvtColor(S,cv2.COLOR_BGR2LAB)
    l[...,0]=np.where(l[...,0]>20,20+.2*np.clip(l[...,0]-20,0,15),l[...,0]);l[...,1:]=np.clip(l[...,1:],-1,4);S=cv2.cvtColor(l,cv2.COLOR_LAB2BGR)
    G=G*(1-a[...,None])+S*a[...,None]
fill([(890,372),(915,405),(936,452),(952,505),(968,548),(985,590),(1003,622),(1015,560),(1005,480),(960,400),(915,360)],12,-20,3.0,.8)   # tempe a droite : suit la ligne existante
fill([(205,362),(240,318),(290,292),(345,300),(330,326),(285,342),(240,372),(212,398)],14,-28)  # creux a gauche
# equilibre des deux tempes (mesure : meme distance a l'axe)
fill([(808,316),(838,330),(868,352),(893,376),(900,350),(870,318),(820,300)],6,-20,2.4,.9)
fill([(118,600),(132,560),(152,505),(172,455),(160,440),(125,490),(108,560)],-3,-30,2.6,.85)
# vraie bouche au repos (photo t-shirt noir), a la place de la bouche etiree
P=cv2.imread('tshirt.jpg').astype('f4')/255
t=np.radians(3.9);c,q=np.cos(t),np.sin(t);sx,sy=.57,.55
M=np.float32([[sx*c,-sx*q,0],[sy*q,sy*c,0]]);M[:,2]=np.float32([570,643])-M[:,:2]@np.float32([703,1128])
P=cv2.GaussianBlur(P,(0,0),.8);R=cv2.warpAffine(P,M,(W,H),flags=cv2.INTER_AREA)
dx=np.zeros((H,W),'f4');dy=dx.copy()
def push(x,y,vx,vy,rx,ry):
    global dx,dy
    k=np.exp(-((X-x)/rx)**2-((Y-y)/ry)**2);dx-=k*vx;dy-=k*vy
for x in(517,622):push(x,649,0,-.6,16,11)
R=cv2.remap(R,(X+dx).astype('f4'),(Y+dy).astype('f4'),cv2.INTER_CUBIC)
LG,LR=cv2.cvtColor(G,cv2.COLOR_BGR2LAB),cv2.cvtColor(R,cv2.COLOR_BGR2LAB)
el=lambda rx,ry:((X-570)/rx)**2+((Y-646)/ry)**2
ring=(el(100,50)<1)&(el(78,33)>1)&(LG[...,0]>40)&(LR[...,0]>40)&(LG[...,1]>8)&(LR[...,1]>6)&(Y>606)
L0=LR[...,0].copy()
A=np.stack([np.ones(ring.sum()),(X[ring]-570)/80,(Y[ring]-646)/40],1)
for i in range(3):
    k,*_=np.linalg.lstsq(A,(LG[...,i]-LR[...,i])[ring],rcond=None);q=1 if i==0 else np.clip((L0-16)/30,.1,1);LR[...,i]+=q*(k[0]+k[1]*np.clip((X-570)/80,-1.2,1.2)+k[2]*np.clip((Y-646)/40,-1.2,1.2))
d=LR[...,0]-bl(LR[...,0],1.4);LR[...,0]-=d*.2
m=np.clip((1.0-np.sqrt(el(94,45)))/.16,0,1);m=bl(m*m*(3-2*m),2)[...,None]
G=cv2.cvtColor(LG*(1-m)+LR*m,cv2.COLOR_LAB2BGR)
# sourcils a la meme hauteur, machoire equilibree
dx=np.zeros((H,W),'f4');dy=dx.copy()
push(640,449,0,6.5,48,13);push(602,450,0,2.5,16,12);push(525,452,0,1.5,20,12)
push(452,655,6.5,0,26,40);push(470,690,3,0,24,22);push(702,612,2.5,0,22,26)
G=cv2.remap(G,(X+dx).astype('f4'),(Y+dy).astype('f4'),cv2.INTER_CUBIC)
# 2. teinte seulement : decalage uniforme vers la main, traits et relief du visage intacts
L=cv2.cvtColor(G,cv2.COLOR_BGR2LAB)
S=np.clip((L[...,1]-6)/5,0,1)*np.clip((L[...,0]-14)/12,0,1);fr=np.zeros((H,W),'f4');cv2.ellipse(fr,(577,560),(180,260),0,0,360,1,-1);S=bl(S*(fr>0)*(Y>300),1.2)
hd=(L[...,1]>10)&(L[...,2]>8)&(L[...,0]>30)&(Y>1335)&(Y<1515)&(X>200)&(X<430);fc=(S>.9)&(Y>430)&(Y<700)
mh,mf=np.median(L[hd],0),np.median(L[fc],0)
lip=np.zeros((H,W),'f4');cv2.ellipse(lip,(568,658),(62,20),0,0,360,1,-1);S2=S*(1-.6*bl(lip,4))
L+=S2[...,None]*((mh-mf)*np.float32([1,.8,.9])+np.float32([-1,0,0]))
L[...,0]+=S2*(.3-2.6*np.clip((X-470)/245,0,1))
rim=bl(((X>418)&(X<437)&(Y>470)&(Y<585)).astype('f4'),3);L[...,0]-=rim*np.clip(L[...,0]-52,0,40)*.7
e=np.zeros((H,W),'f4')
for c in((498,504),(647,507)):cv2.ellipse(e,c,(36,15),3,0,360,1,-1)
L[...,0]-=bl(e,3)*np.clip(L[...,0]-52,0,None)*.5
lp=np.zeros((H,W),'f4');cv2.ellipse(lp,(570,661),(50,15),0,0,360,1,-1);lp=bl(lp,4);L[...,2]+=lp*np.clip(13-L[...,2],0,9)*.8;L[...,0]-=lp*3.5
# main sur la table : un peu moins orange
h=np.zeros((H,W),'u1');cv2.fillPoly(h,[np.int32([[835,1722],[938,1765],[938,1812],[880,1870],[738,1882],[706,1830],[710,1790],[760,1742]])],1)
L[...,2]-=bl(h.astype('f4'),4)*np.clip((L[...,1]-8)/5,0,1)*4
G=cv2.cvtColor(L,cv2.COLOR_LAB2BGR)
# 3. taille : meme tete, 8 % plus petite, sans la pencher
s=.92;ax,ay=572,742;cx,cy=ax+(578-ax)*s,ay+(478-ay)*s
rho=np.sqrt(((X-cx)/(163*s))**2+((Y-cy)/(262*s))**2);w=np.clip((1.52-rho)/.47,0,1);w=w*w*(3-2*w);c=np.clip((X-376)/46,0,1);w*=c*c*(3-2*c)
G=cv2.remap(G,(X+w*(X-ax)*(1/s-1)).astype('f4'),(Y+w*(Y-ay)*(1/s-1)).astype('f4'),cv2.INTER_CUBIC)
O=np.clip(G*255+(N(.8)*1.3)[...,None],0,255).astype('u1');cv2.imwrite('moi-salon-v7.png',O)
A=cv2.imread('moi-salon-v6.png');r=lambda I:cv2.resize(I,(640,800),interpolation=cv2.INTER_AREA)
cv2.imwrite('avant-apres7.png',np.hstack([r(A[240:755,366:778]),r(O[240:755,366:778])]))
