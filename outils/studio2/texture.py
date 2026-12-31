# Energie de texture par finesse de detail, zone par zone (images ramenees a 768 px de large)
import sys,numpy as np
from PIL import Image,ImageFilter
def bandes(im):
    im=im.convert('L'); im=im.resize((768,round(im.height*768/im.width)),Image.LANCZOS)
    B=[np.asarray(im).astype(float)]+[np.asarray(im.filter(ImageFilter.GaussianBlur(s))).astype(float) for s in(.7,1.5,3,6)]
    D=[B[i]-B[i+1] for i in range(4)]; n=32; r=[]
    for d in D:
        h,w=d.shape; h-=h%n; w-=w%n
        r.append(d[:h,:w].reshape(h//n,n,w//n,n).std((1,3)).ravel())
    return np.array(r)
for f in sys.argv[1:]:
    r=bandes(Image.open(f)); print("%-34s"%f[-34:]," ".join("%5.2f"%x for x in np.median(r,1)),"| zones lisses (10e pct)"," ".join("%5.2f"%x for x in np.percentile(r,10,axis=1)))
