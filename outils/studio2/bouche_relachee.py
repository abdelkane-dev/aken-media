# bouche relachee : levres a peine separees, contour adouci, fines lignes, legere asymetrie
import cv2,numpy as np
bl=lambda I,s:cv2.GaussianBlur(I,(0,0),s)
def run(g0,src='R2.png'):
    D=cv2.imread(src);G=D.astype('f4')/255;H,W=G.shape[:2];Y,X=np.mgrid[0:H,0:W].astype('f4')
    # ligne des levres : creux le plus sombre, colonne par colonne
    L0=bl(cv2.cvtColor(G,cv2.COLOR_BGR2LAB)[...,0],.8);xs=np.arange(535,656);ys=np.array([889+np.argmin(L0[889:903,x]) for x in xs])
    c=np.polyfit(xs-595,ys,4);ln=np.polyval(c,np.clip(X-595,-60,60)).astype('f4');d=Y-ln
    g=g0*np.clip(1-((X-591)/46)**2,0,1)**.8
    fall=np.clip(1-(d-28)/50,0,1);fall=fall*fall*(3-2*fall)
    sh=np.where(d>0,np.minimum(d,g)*fall,0).astype('f4')
    R=cv2.remap(G,X,Y-sh,cv2.INTER_CUBIC);L=cv2.cvtColor(R.astype('f4'),cv2.COLOR_BGR2LAB)
    gap=bl(((d>-.4)&(d<g-.2)&(g>.6)).astype('f4'),.9);dark=np.array([13,9,7],'f4')
    L=L*(1-gap[...,None]*.85)+dark*gap[...,None]*.85
    # contour clair au-dessus de la levre du haut : adouci
    band=bl(((np.abs(X-595)<66)&(d<-9)&(d>-27)).astype('f4'),3);hi=np.clip(L[...,0]-bl(L[...,0],6),0,20);L[...,0]-=band*hi*.6
    # fines lignes verticales irregulieres sur la levre du bas
    r=np.random.default_rng(5);n=cv2.GaussianBlur(r.normal(0,1,(H,W)).astype('f4'),(0,0),sigmaX=.9,sigmaY=4.5);n/=n.std()
    low=bl(((((X-595)/50)**2+((d-13)/11)**2)<1).astype('f4'),3);L[...,0]+=low*n*.9
    O=np.clip(cv2.cvtColor(L.astype('f4'),cv2.COLOR_LAB2BGR)*255+.5,0,255).astype('u1')
    O=np.where((((X-595)/110)**2+((Y-905)/75)**2<1)[...,None],O,D);return O
for n,g in (('S1',2.2),('S2',3.6)):cv2.imwrite(n+'.png',run(g))
