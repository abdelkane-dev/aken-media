# Reprend la tete validee (fichier non fourni, donnee personnelle) sur un corps debout du meme salon.
import cv2,numpy as np,sys
S=float(sys.argv[1]) if len(sys.argv)>1 else 1.11; ROT=float(sys.argv[2]) if len(sys.argv)>2 else 7.5; SL=float(sys.argv[3]) if len(sys.argv)>3 else .035
G=cv2.imread('salon-debout.jpg').astype('f4')/255;H,W=G.shape[:2]
C=cv2.imread('tete-canape.png').astype('f4')/255;hc,wc=C.shape[:2]
lab=lambda I:cv2.cvtColor(I,cv2.COLOR_BGR2LAB)
bl=lambda I,s:cv2.GaussianBlur(I,(0,0),s)
yy,xx=np.mgrid[0:hc,0:wc].astype('f4')
# 1. affinage leger des joues (axe du visage incline de ROT)
ax=238+(yy-262)*np.tan(np.radians(ROT));dx=xx-ax
wy=np.where(yy<400,np.exp(-((yy-400)/75)**2),np.exp(-((yy-400)/70)**2));wx=np.clip(1-(np.abs(dx)-150)/60,0,1)
C=cv2.remap(C,(xx+dx*SL*wy*wx).astype("f4"),yy,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
# 2. detourage de la tete
gc=np.full((hc,wc),cv2.GC_BGD,'u1')
poly=lambda P,v:cv2.fillPoly(gc,[np.int32(P)],v)
poly([[75,20],[400,20],[400,330],[374,345],[356,378],[338,412],[314,440],[286,466],[252,478],[215,474],[182,446],[154,408],[126,360],[85,330]],cv2.GC_PR_FGD)
poly([[110,90],[200,50],[300,55],[360,110],[365,210],[350,330],[320,420],[270,455],[215,445],[165,380],[125,300],[108,200]],cv2.GC_FGD)
cv2.grabCut((C*255).clip(0,255).astype('u1'),gc,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK)
m=((gc==1)|(gc==3)).astype('u1');n,l,st,_=cv2.connectedComponentsWithStats(m);m=(l==1+st[1:,4].argmax()).astype('f4')
cv2.imwrite('matte.png',m*255)
# 3. pose : meme transformation pour toute la tete
t=np.radians(ROT);c,s=np.cos(t)*S,np.sin(t)*S;ox,oy=233.5,262;tx,ty=573,481
M=np.float32([[c,-s,tx-c*ox+s*oy],[s,c,ty-s*ox-c*oy]])
R=cv2.warpAffine(C,M,(W,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE)
m=cv2.warpAffine(m,M,(W,H),flags=cv2.INTER_LINEAR);m0=m
Y,X=np.mgrid[0:H,0:W].astype('f4')
hard=np.clip((bl(m0,1.3)-.45)/.5,0,1);soft=np.clip((bl(m0,3.2)-.3)/.62,0,1)
k=np.clip((Y-600)/40,0,1);m=hard*(1-k)+soft*k
# bord naturel des cheveux : le mur est assombri par les vraies meches, rien n'est decoupe
sm=cv2.resize((np.clip(R,0,1)*255).astype('u1'),(W//4,H//4),interpolation=cv2.INTER_AREA)
mk=(cv2.dilate(cv2.resize(m0,(W//4,H//4)),np.ones((7,7)))>.05).astype('u1')
rw=cv2.resize(cv2.inpaint(sm,mk,9,cv2.INPAINT_TELEA),(W,H),interpolation=cv2.INTER_CUBIC).astype('f4')/255
near=bl(cv2.dilate(m0,np.ones((29,29))),4)*np.clip((545-Y)/30,0,1)
hair=np.clip((470-Y)/30,0,1);er=cv2.erode(m0,np.ones((7,7)));m=m*(1-hair)+np.clip(bl(er,2.2)*1.15-.05,0,1)*hair
ratio=np.clip(R/np.clip(rw,.05,1),0,1.02);ratio=1+(ratio-1)*near[...,None]
# 4. mur propre derriere l'ancienne tete
Y,X=np.mgrid[0:H,0:W].astype('f4')
old=np.zeros((H,W),'u1');cv2.fillPoly(old,[np.int32([[395,400],[395,300],[430,235],[520,195],[640,195],[735,250],[760,330],[750,440],[735,560],[725,572],[690,590],[475,660],[428,615],[405,560],[395,545]])],1)
small=cv2.resize((G*255).astype('u1'),(W//4,H//4),interpolation=cv2.INTER_AREA);om=cv2.resize(old,(W//4,H//4),interpolation=cv2.INTER_NEAREST)
body=(small.max(2)<75)&(np.mgrid[0:H//4,0:W//4][0]>135);om2=((cv2.dilate(om,np.ones((3,3)))>0)|body).astype('u1')
pl=cv2.resize(cv2.inpaint(small,om2,9,cv2.INPAINT_TELEA),(W,H),interpolation=cv2.INTER_CUBIC).astype('f4')/255
LG=lab(G);wall=np.clip((LG[...,0]-45)/8,0,1)
ob=bl(old.astype('f4'),3)[...,None]
# la capuche et le cou d'origine restent ; seule l'ancienne tete disparait au-dessus
skin=np.clip((LG[...,1]-7)/5,0,1);hood=(1-np.clip((LG[...,0]-22)/8,0,1))*(Y>565)*((X>690)|(Y>600))
keep=np.clip(bl(hood.astype('f4'),1.2),0,1)[...,None];B=G*(1-ob*(1-keep))+bl(pl,4)*ob*(1-keep)
neck=np.zeros((H,W),'u1');cv2.fillPoly(neck,[np.int32([[462,625],[520,600],[690,600],[690,650],[640,745],[545,815],[500,770],[470,700]])],1);nb=bl(neck.astype('f4'),2)[...,None];B=B*(1-nb)+G*nb;B=B*ratio
# 5. couleurs : tete / cou / mains ensemble
LR,LB=lab(R),lab(B)
sk=(m>.95)&(LR[...,1]>9)&(Y>540)&(Y<650);hs=(LG[...,1]>9)&(Y>1330)&(Y<1520)&(X>200)&(X<440)
ns=(nb[...,0]>.9)&(LG[...,1]>7)&(Y>730)
mr,mh,mn=[np.median(a[b],0) for a,b in((LR,sk),(LG,hs),(LG,ns))];print('visage',mr,'mains',mh,'cou',mn)
SK=np.clip((LR[...,1]-7)/6,0,1)*np.clip((LR[...,0]-12)/12,0,1)
LR+=SK[...,None]*(mh-mr)*np.float32([.35,.45,.45])
mr2=np.median(LR[sk],0);nk2=np.zeros((H,W),'u1');cv2.fillPoly(nk2,[np.int32([[440,640],[690,620],[690,670],[640,770],[545,840],[490,800],[445,740]])],1)
SB=bl(np.clip((LB[...,1]-5)/4,0,1)*np.clip((LB[...,0]-10)/8,0,1)*bl(nk2.astype('f4'),2),1)
LB+=SB[...,None]*((mr2-mn)*np.float32([.25,.7,.7]))
# ombre du menton
sh=np.clip(bl(np.roll(m0,14,0),13),0,1)*nb[...,0];LB[...,0]-=sh*13*np.clip((LB[...,0]-18)/15,0,1)
# nettete et contraste proches du corps
d=LR[...,0]-bl(LR[...,0],1.6);LR[...,0]+=d*.5
R,B=[cv2.cvtColor(a,cv2.COLOR_LAB2BGR) for a in(LR,LB)]
O=(B*(1-m[...,None])+R*m[...,None])*255
rg=np.random.default_rng(4);g=bl(rg.normal(0,1,(H,W)).astype('f4'),.8);g2=bl(rg.normal(0,1,(H,W)).astype('f4'),1.3)
O+=(g*2.6)[...,None]+((g2/g2.std()*1.6)*m)[...,None]
O=np.clip(O,0,255).astype('u1');cv2.imwrite('moi-debout-v3.png',O)
cv2.imwrite('z-debout.png',np.hstack([O[170:870,330:890],cv2.resize(cv2.imread('tete-canape.png'),None,fx=1.11,fy=1.11)[:666].copy() if 0 else np.pad(cv2.resize(cv2.imread('tete-canape.png'),None,fx=1.11,fy=1.11),((0,34),(0,0),(0,0)))]))
