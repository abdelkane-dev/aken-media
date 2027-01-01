# Corrections minimales sur l'image du salon (image non fournie, donnee personnelle) : petits trous des tempes, taille de tete, teint.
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
# 2. teinte seulement : decalage uniforme vers la main, traits et relief du visage intacts
L=cv2.cvtColor(G,cv2.COLOR_BGR2LAB)
S=np.clip((L[...,1]-6)/5,0,1)*np.clip((L[...,0]-14)/12,0,1);fr=np.zeros((H,W),'f4');cv2.ellipse(fr,(577,560),(180,260),0,0,360,1,-1);S=bl(S*(fr>0)*(Y>300),1.2)
hd=(L[...,1]>10)&(L[...,2]>8)&(L[...,0]>30)&(Y>1335)&(Y<1515)&(X>200)&(X<430);fc=(S>.9)&(Y>430)&(Y<700)
mh,mf=np.median(L[hd],0),np.median(L[fc],0)
lip=np.zeros((H,W),'f4');cv2.ellipse(lip,(568,658),(62,20),0,0,360,1,-1);S2=S*(1-.6*bl(lip,4))
L+=S2[...,None]*((mh-mf)*np.float32([1,.8,.9])+np.float32([-1,0,0]))
L[...,0]+=S2*(1-4.5*np.clip((X-470)/245,0,1))
rim=bl(((X>418)&(X<437)&(Y>470)&(Y<585)).astype('f4'),3);L[...,0]-=rim*np.clip(L[...,0]-52,0,40)*.7
e=np.zeros((H,W),'f4')
for c in((498,504),(647,507)):cv2.ellipse(e,c,(36,15),3,0,360,1,-1)
L[...,0]-=bl(e,3)*np.clip(L[...,0]-52,0,None)*.5
# main sur la table : un peu moins orange
h=np.zeros((H,W),'u1');cv2.fillPoly(h,[np.int32([[835,1722],[938,1765],[938,1812],[880,1870],[738,1882],[706,1830],[710,1790],[760,1742]])],1)
L[...,2]-=bl(h.astype('f4'),4)*np.clip((L[...,1]-8)/5,0,1)*4
G=cv2.cvtColor(L,cv2.COLOR_LAB2BGR)
# 3. taille : meme tete, 8 % plus petite, sans la pencher
s=.92;ax,ay=572,742;cx,cy=ax+(578-ax)*s,ay+(478-ay)*s
rho=np.sqrt(((X-cx)/(163*s))**2+((Y-cy)/(262*s))**2);w=np.clip((1.52-rho)/.47,0,1);w=w*w*(3-2*w);c=np.clip((X-376)/46,0,1);w*=c*c*(3-2*c)
G=cv2.remap(G,(X+w*(X-ax)*(1/s-1)).astype('f4'),(Y+w*(Y-ay)*(1/s-1)).astype('f4'),cv2.INTER_CUBIC)
O=np.clip(G*255+(N(.8)*1.3)[...,None],0,255).astype('u1');cv2.imwrite('moi-salon-v6.png',O)
A=cv2.imread('moi-salon-v4.png');r=lambda I:cv2.resize(I,(640,800),interpolation=cv2.INTER_AREA)
cv2.imwrite('avant-apres6.png',np.hstack([r(A[195:755,350:798]),r(O[240:755,366:778])]))
