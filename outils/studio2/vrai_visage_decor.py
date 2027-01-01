# Detoure une vraie photo et change seulement le decor : aucun pixel du visage n est redessine.
# Coordonnees reglees a la main pour une photo donnee (non fournie, donnee personnelle).
import cv2, numpy as np, onnxruntime as ort
P=cv2.imread('tshirt.jpg'); h,w=P.shape[:2]
x=cv2.resize(cv2.cvtColor(P,cv2.COLOR_BGR2RGB),(1024,1024),interpolation=cv2.INTER_AREA).astype('f4')
x=(x/x.max()-0.5).transpose(2,0,1)[None]
s=ort.InferenceSession('modele/isnet.onnx',providers=['CPUExecutionProvider'])
a=s.run(None,{s.get_inputs()[0].name:x})[0][0,0]; a=(a-a.min())/(a.max()-a.min())
a=cv2.resize(a,(w,h),interpolation=cv2.INTER_CUBIC).clip(0,1)
# adoucir le contour en suivant les vrais bords (filtre guide)
g=cv2.cvtColor(P,cv2.COLOR_BGR2GRAY).astype('f4')/255; r=(13,13)
b=lambda z:cv2.blur(z,r)
mg,ma=b(g),b(a); A=(b(g*a)-mg*ma)/(b(g*g)-mg*mg+1e-4); q=(b(A)*g+b(ma-A*mg)).clip(0,1)
near=cv2.dilate(((a>.03)&(a<.97)).astype('u1'),np.ones((9,9)))
al=np.where(near,q,a); al=((al-.08)/.84).clip(0,1)
T=lambda pts,oy,dy:np.array([[390+.75*x,oy+.75*(y-dy)] for x,y in pts],'f4').round().astype('i4')
hair=[(-60,420),(14,400),(18,330),(38,284),(76,226),(113,180),(160,133),(208,90),(270,55),(340,40),(420,38),(482,49),(542,69),(598,100),(650,141),(698,186),(728,240),(748,310),(756,400),(860,420)]
mk=np.zeros((h,w),'u1'); cv2.fillPoly(mk,[np.vstack([T(hair,310,0),[[w+800,310+310],[w+800,h],[-800,h],[-800,620]]]).astype('i4')],255)
mk=cv2.GaussianBlur(mk,(0,0),3.2).astype('f4')/255
neck=[(-500,560),(48,560),(56,600),(68,650),(88,735),(121,812),(153,874),(182,924),(194,960),(200,1008),(150,1040),(110,1068),(-500,1068)]
nk=np.zeros((h,w),'u1'); cv2.fillPoly(nk,[T(neck,760,413)],255); nk=1-cv2.GaussianBlur(nk,(0,0),1.3).astype('f4')/255
al=np.minimum(al,np.minimum(mk,nk))
cv2.imwrite('alpha.png',(al*255).astype('u1'))
# plaque du salon sans personne
S=cv2.imread('decor.jpg')
print(S.shape,P.shape)
B=S.copy()
y0,y1=540,866; L=B[y0:y1,400:480].astype('f4').mean(1,keepdims=True);R=B[y0:y1,840:920].astype('f4').mean(1,keepdims=True)
t=np.linspace(0,1,880-460)[None,:,None]; rng=np.random.default_rng(1)
fill=cv2.GaussianBlur(L,(1,41),0).reshape(-1,1,3)*(1-t)+cv2.GaussianBlur(R,(1,41),0).reshape(-1,1,3)*t
B[y0:y1,460:880]=(fill+rng.normal(0,2.5,fill.shape)).clip(0,255)
# mur uni puis canape refait a partir de sa vraie couleur
B[500:866,385:930]=0
L=S[300:500,385:930].astype('f4'); col=S[300:866,385:420].astype('f4').mean(1); 
wall=cv2.resize(L.mean(0)[None],(545,1))[0]; d=cv2.GaussianBlur(S[500:866,385:425].astype('f4').mean(1)[:,None],(1,61),0)-S[440:500,385:425].reshape(-1,3).mean(0)
f2=wall[None]+d; f2+=rng.normal(0,3,f2.shape[:2])[...,None]; B[500:866,385:930]=f2.clip(0,255)
yy=np.arange(856,1500); sofa=S[880:960,300:430].reshape(-1,3).mean(0)*1.28
n1=cv2.resize(rng.normal(0,1,(16,14)).astype('f4'),(S.shape[1],len(yy)),interpolation=cv2.INTER_CUBIC)*5
n2=cv2.GaussianBlur(rng.normal(0,1,(len(yy),S.shape[1])).astype('f4'),(0,0),1.6)*22
sh=np.interp(yy,[856,866,885,930,1100,1300,1500],[.80,.98,1.08,1.10,.98,.84,.70])[:,None]
xs_=np.arange(S.shape[1]); seam=1-.26*np.exp(-((xs_-250)/9.)**2)-.0*xs_; seam=seam-.14*np.exp(-((xs_-250)/60.)**2)
lum=sh*seam[None]; bord=(856+26*np.exp(-((xs_-250)/45.)**2)+5*np.sin(xs_/170.)).astype(int); old=B[856:1500].astype('f4'); mur=np.repeat(B[846:856].astype('f4').mean(0)[None],644,0); new=(sofa[None,None]*lum[...,None]+(n1+n2)[...,None]).clip(0,255); msk=(yy[:,None]>=bord[None])[...,None]; B[856:1500]=np.where(msk,new,mur).clip(0,255)
cv2.imwrite('plaque.png',B)
# montage : aucune retouche du sujet, seulement un redimensionnement uniforme
W,H=1080,1920; k=.92; f=cv2.resize(P,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); aa=cv2.resize(al,(f.shape[1],f.shape[0]),interpolation=cv2.INTER_AREA)
top=612-int(345*k); left=(W//2)-int(683*k)
bg=cv2.resize(B,None,fx=1.12,fy=1.12); ox=(bg.shape[1]-W)//2; bg=bg[0:H,ox:ox+W].astype('f4'); bg=cv2.GaussianBlur(bg,(0,0),6)
bg+=rng.normal(0,2.2,bg.shape[:2])[...,None]
fg=np.zeros((H,W,3),'f4'); am=np.zeros((H,W),'f4')
ys,xs=max(0,top),max(0,left); ye,xe=min(H,top+f.shape[0]),min(W,left+f.shape[1])
fg[ys:ye,xs:xe]=f[ys-top:ye-top,xs-left:xe-left]; am[ys:ye,xs:xe]=aa[ys-top:ye-top,xs-left:xe-left]
print('place',top,left,f.shape)
o=fg*am[...,None]+bg*(1-am[...,None]); cv2.imwrite('vrai-moi-salon.png',o.clip(0,255).astype('u1'))
