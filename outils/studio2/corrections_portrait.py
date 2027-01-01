# Corrections locales sur l'image du salon (image non fournie, donnee personnelle) : tempes, taille de tete, teint, bouche.
import cv2,numpy as np
bl=lambda I,s:cv2.GaussianBlur(I,(0,0),s)
G=cv2.imread('n4.jpg').astype('f4')/255;H,W=G.shape[:2];Y,X=np.mgrid[0:H,0:W].astype('f4')
F=lambda P:np.int32([[390+a/3,220+b/3] for a,b in P])
rg=np.random.default_rng(3);N=lambda s:(lambda n:n/n.std())(bl(rg.normal(0,1,(H,W)).astype('f4'),s))
# 1. contour des cheveux : tempes remplies avec ses propres cheveux
line=[(120,560),(140,500),(165,440),(205,392),(262,352),(340,328),(500,318),(700,322),(835,338),(902,376),(945,440),(968,500),(985,560)]
up=[(1000,520),(975,420),(925,330),(850,275),(700,262),(500,262),(335,268),(240,288),(170,370),(120,470)]
a=np.zeros((H,W),'u1');cv2.fillPoly(a,[F(line+up)],1)
a0=bl(a.astype('f4'),3.6);a=np.clip(a0+(N(.9)*.16+N(4)*.10)*(1-np.abs(2*a0-1)),0,1);a=a*a*(3-2*a)
L=cv2.cvtColor(G,cv2.COLOR_BGR2LAB)
skin=(((L[...,0]>13)&(L[...,1]>1.5))|(L[...,0]>24)).astype('f4')*(X>425)*(X<722);skin=np.clip(bl(cv2.dilate(skin,np.ones((7,7))),2.5)*1.1,0,1)*(Y<430)
mx=(X+np.where(X<575,16,-16)*np.clip(np.abs(X-575)/90,0,1)).astype('f4');src=cv2.remap(G,mx,(Y-36).astype('f4'),cv2.INTER_CUBIC)
ls=cv2.cvtColor(np.clip(src,0,1),cv2.COLOR_BGR2LAB);ls[...,0]=np.where(ls[...,0]>18,18+.2*np.clip(ls[...,0]-18,0,15),ls[...,0]);ls[...,1:]=np.clip(ls[...,1:],-1,3);src=cv2.cvtColor(ls,cv2.COLOR_LAB2BGR)
G=G*(1-(a*skin)[...,None])+src*(a*skin)[...,None]
# 2. expression : bouche detendue, sourcils non inquiets
dx=np.zeros((H,W),'f4');dy=dx.copy()
def push(zx,zy,vx,vy,rx,ry):
    global dx,dy
    k=np.exp(-((X-390-zx/3)/rx)**2-((Y-220-zy/3)/ry)**2);dx-=k*vx;dy-=k*vy
push(345,1275,-4,-5.5,17,15);push(740,1280,5,-7.5,18,16)      # coins releves, un peu plus d'un cote
push(530,1300,0,1.5,24,10)
push(450,700,0,4.5,20,13);push(630,690,0,6.5,20,14);push(900,740,0,-2.5,18,13)
push(330,905,0,-1.5,20,8);push(780,905,0,-1.8,20,8)            # joues a peine remontees
G=cv2.remap(G,(X+bl(dx,1)).astype('f4'),(Y+bl(dy,1)).astype('f4'),cv2.INTER_CUBIC)
# 3. couleur : visage et cou ramenes a la teinte des mains
L=cv2.cvtColor(G,cv2.COLOR_BGR2LAB)
S=np.clip((L[...,1]-6)/5,0,1)*np.clip((L[...,0]-14)/12,0,1)
fr=np.zeros((H,W),'f4');cv2.ellipse(fr,(577,560),(180,260),0,0,360,1,-1);S=S*(fr>0)*(Y>300);S=bl(S,1.2)
hd=(L[...,1]>10)&(L[...,2]>8)&(L[...,0]>30)&(Y>1335)&(Y<1515)&(X>200)&(X<430)
fc=(S>.9)&(Y>430)&(Y<700);mh,mf=np.median(L[hd],0),np.median(L[fc],0);print('mains',mh,'visage',mf)
tgt=mh;low=np.stack([bl(L[...,i]*S,26)/(bl(S,26)+1e-3) for i in range(3)],-1)
L+=S[...,None]*((tgt-mf)*np.float32([.8,.85,.8])+(mf-low)*np.float32([.25,.55,.55]))
# lumiere de la fenetre a gauche, visage tourne vers la piece
L[...,0]+=S*(3.2-9.5*np.clip((X-440)/275,0,1)**1.3-2.5*np.clip((430-Y)/110,0,1))
rim=bl(((X>418)&(X<437)&(Y>470)&(Y<585)).astype('f4'),3);L[...,0]-=rim*np.clip(L[...,0]-50,0,40)*.75
# levres et yeux moins brillants
lip=np.zeros((H,W),'f4');cv2.ellipse(lip,(568,658),(62,20),0,0,360,1,-1);lip=bl(lip,5);L[...,1]-=lip*np.clip(L[...,1]-15,0,30)*.45;L[...,0]-=lip*2
e=np.zeros((H,W),'f4')
for c in((498,504),(647,507)):cv2.ellipse(e,c,(36,15),3,0,360,1,-1)
L[...,0]-=bl(e,3)*np.clip(L[...,0]-46,0,None)*.55
# meme nettete que le pull
d=L[...,0]-bl(L[...,0],1.3);L[...,0]-=S*d*.3
G=cv2.cvtColor(L,cv2.COLOR_LAB2BGR)
# 4. tete plus petite et legerement penchee avec le corps
s=.915;th=np.radians(2.6);ax,ay=572,742
cx,cy=ax+(578-ax)*s,ay+(478-ay)*s
rho=np.sqrt(((X-cx)/(163*s))**2+((Y-cy)/(262*s))**2);w=np.clip((1.52-rho)/.47,0,1);w=w*w*(3-2*w);c=np.clip((X-376)/46,0,1);w=w*c*c*(3-2*c)
u,v=(X-ax)/s,(Y-ay)/s;sx=ax+np.cos(th)*u+np.sin(th)*v;sy=ay-np.sin(th)*u+np.cos(th)*v
G=cv2.remap(G,(X+w*(sx-X)).astype('f4'),(Y+w*(sy-Y)).astype('f4'),cv2.INTER_CUBIC)
O=np.clip(G*255+(N(.8)*1.5)[...,None],0,255).astype('u1');cv2.imwrite('moi-salon-v5.png',O)
cv2.imwrite('z6.png',np.hstack([cv2.imread('n4.jpg')[200:840,330:850],O[200:840,330:850]]))
