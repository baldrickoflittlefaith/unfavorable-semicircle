"GOLDEN: do the scattered points of DUAL avoid the place from which GOLDEN's rectangle was taken? Run from the project folder."
import numpy as np, glob, re, resource
resource.setrlimit(resource.RLIMIT_AS,(3<<30,3<<30))
from PIL import Image
G=np.asarray(Image.open("sources/community-wiki/docs/june_22_GOLDEN_version.png").convert("RGB")).astype(int)      # the copy of 2022: the same picture with less loss of colour
F=sorted((f for f in glob.glob("viewer/composites/series/dual-*.rgb") if re.search(r"dual-\d+\.rgb",f)),key=lambda f:int(re.findall(r"\d+",f)[-1]))
D=np.concatenate([np.fromfile(f,np.uint8).reshape(-1,3) for f in F]);print(len(F),"files of DUAL,",len(D),"pixels");D=D[::2][:769*769].reshape(769,769,3).astype(int)
q=(G//4)@np.array([4096,64,1]);u,i,n=np.unique(q,return_inverse=True,return_counts=True);rare=n[i].reshape(769,769)<=5
hit=(np.abs(G-D).max(2)<=4)&rare&(G.max(2)>40)
y,x=np.nonzero(hit);print(len(y),"points; odd rows and odd columns:",((y%2==1)&(x%2==1)).sum())
g=hit.copy();g[::2]=0;g[:,::2]=0
b=np.zeros_like(hit);b[19:122,489:615]=1                      # rectangle of GOLDEN (rows 0-102, columns 643-768) is DUAL from 19 rows lower and 154 columns to the left
own=np.zeros_like(hit);own[0:103,643:769]=1
print("points in the place the rectangle comes from: %d, expected from the share of the area %.1f; in the place where it stands: %d"%(g[b].sum(),g.sum()*b.mean(),g[own].sum()))
c=[int(g[r:r+103,k:k+126].sum()) for r in range(0,667,8) for k in range(0,644,8)];print("windows of the same size: %d of %d hold none, median %.0f"%((np.array(c)==0).sum(),len(c),np.median(c)))
# largest empty upright rectangle that contains the middle of that place
P=np.argwhere(g);cy,cx=70,552;t,l,bo,r=-1,-1,769,769
near=P[(np.abs(P[:,0]-cy)<140)&(np.abs(P[:,1]-cx)<160)];print("points nearest to it, rows and columns:",sorted(near.tolist(),key=lambda p:max(max(19-p[0],p[0]-121,0),max(489-p[1],p[1]-614,0)))[:8])
