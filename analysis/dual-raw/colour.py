# dual-layers/colour.py on the raw colours. Only the input and the four ink slabs differ.  usage: python colour.py OUT.png > colour.txt
import sys,numpy as np
from PIL import Image
from scipy.spatial import cKDTree
from scipy import ndimage as nd
from matplotlib.colors import rgb_to_hsv
P=np.array(Image.open("analysis/dual-layers/dual-raw-769x769.png").convert("RGB")).reshape(-1,3).astype(float); U=np.unique(P[P.max(1)>6],axis=0); rng=np.random.default_rng(0); V=U+rng.uniform(-.5,.5,U.shape); V=V.clip(0,255); u=V/255
k=1-u.max(1,keepdims=True); cmyk=(1-u-k)/np.maximum(1-k,1e-6)*255; ycc=np.stack([V@[.299,.587,.114],128+V@[-.1687,-.3313,.5],128+V@[.5,-.4187,-.0813]],1)
l=np.where(u<=.04045,u/12.92,((u+.055)/1.055)**2.4)@np.array([[.4124,.3576,.1805],[.2126,.7152,.0722],[.0193,.1192,.9505]]).T/np.array([.9505,1,1.089]); f=np.where(l>.008856,np.cbrt(l),7.787*l+16/116); lab=np.stack([116*f[:,1]-16,500*(f[:,0]-f[:,1]),200*(f[:,1]-f[:,2])],1)*2.55
def score(X):
    T=cKDTree(X); r=np.random.default_rng(1).choice(len(X),12000,replace=False); n=[]
    d=np.median(T.query(X[r[:2000]],60)[0][:,-1]) if True else 7
    for p,i in zip(X[r],T.query_ball_point(X[r],d)):
        if len(i)<25: continue
        q=X[i]-X[i].mean(0); w,e=np.linalg.eigh(q.T@q/len(i))
        if w[0]<.25*w[1]: n.append(np.abs(e[:,0]))
    n=np.array(n); return [round(float((n[:,a]<np.sin(np.radians(15))).mean()),2) for a in range(3)],len(n)
for n,X in(("RGB",V),("CMY",255-V),("CMYK: C M Y",cmyk),("HSV",rgb_to_hsv(u)*255),("YCbCr",ycc),("Lab",lab)): print("%-12s share side-on to each axis %s  (clear patches %d of 12000)"%((n,)+score(X)))
def fill(lo,hi):
    q=U[(U[:,2]>=lo)&(U[:,2]<hi)].astype(int); g=np.zeros((276,276),bool); g[10+255-q[:,1],10+q[:,0]]=1; g=nd.binary_closing(g,np.ones((3,3)),iterations=3); g=nd.binary_fill_holes(g); g=nd.binary_opening(g,iterations=2); return nd.gaussian_filter(nd.zoom(g[10:266,10:266].astype(float),1,order=0),.7)
L=[fill(21,30),fill(47,57),fill(56,68),fill(81,95)]
import itertools
W=Image.new("RGB",(6*262,5*262),"#888")
for j,g in enumerate(L): W.paste(Image.fromarray(((1-g)*255).astype("u1")),(j*262,0))
for n,o in enumerate(itertools.permutations(range(4))):
    c,m,y,kk=[L[i] for i in o]; im=np.stack([(1-c)*(1-kk),(1-m)*(1-kk),(1-y)*(1-kk)],2); W.paste(Image.fromarray((im*255).astype("u1")),((n%6)*262,(n//6+1)*262))
W.save(sys.argv[1]); print("picture: top row the four layers, then the 24 orders. Layers used for cyan, magenta, yellow, black, left to right and down:",["".join(str(i+1) for i in o) for o in itertools.permutations(range(4))])
