# remodele la bouche d'origine (lumiere, ombres, moustache conservees) vers la forme reelle : plaque mince (TPS)
import cv2,numpy as np
D=cv2.imread('bureau2.png');H,W=D.shape[:2]
src=[(165,232),(635,235),(230,205),(300,185),(345,180),(400,193),(455,180),(520,192),(580,212),(245,236),(320,236),(400,238),(480,240),(560,240),(230,265),(290,300),(350,315),(400,318),(460,318),(530,300),(590,268)]
dst=[(205,230),(597,232),(262,199),(318,177),(353,170),(401,181),(447,170),(500,179),(552,201),(272,233),(335,236),(401,239),(467,239),(532,236),(268,264),(317,301),(361,319),(401,324),(450,322),(499,302),(548,266)]
anc=[(a,b) for a in range(-40,881,115) for b in (-60,70,440,520)]+[(a,b) for a in (-40,50,750,840) for b in (150,230,310,380)]+[(150,390),(270,410),(400,415),(530,410),(650,390),(100,200),(690,200),(240,105),(400,95),(560,105)]
def run(t):
    P=np.array(dst,'f8')*t+np.array(src,'f8')*(1-t);P=np.vstack([P,anc]);Q=np.vstack([src,anc]).astype('f8')
    z=lambda A:A*[.32125,.32143]+[465,820]
    P,Q=z(P),z(Q);n=len(P)
    U=lambda r2:np.where(r2>0,r2*np.log(r2+1e-9),0)
    K=U(((P[:,None]-P[None])**2).sum(-1))+np.eye(n)*30;A=np.hstack([np.ones((n,1)),P])
    w=np.linalg.solve(np.block([[K,A],[A.T,np.zeros((3,3))]]),np.vstack([Q-P,np.zeros((3,2))]))
    x0,x1,y0,y1=440,750,795,990
    Y,X=np.mgrid[y0:y1,x0:x1].astype('f8');G=np.stack([X.ravel(),Y.ravel()],1)
    d=U(((G[:,None]-P[None])**2).sum(-1))@w[:n]+np.hstack([np.ones((len(G),1)),G])@w[n:]
    d=d.reshape(Y.shape+(2,));e=np.minimum.reduce([X-x0,x1-1-X,Y-y0,y1-1-Y])/22;e=np.clip(e,0,1);d*=e[...,None]
    O=D.copy();O[y0:y1,x0:x1]=cv2.remap(D,(X+d[...,0]).astype('f4'),(Y+d[...,1]).astype('f4'),cv2.INTER_LANCZOS4)
    return O
for n,t in (('R1',1.),('R2',.8)): cv2.imwrite(n+'.png',run(t))
