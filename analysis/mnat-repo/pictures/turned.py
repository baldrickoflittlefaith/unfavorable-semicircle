"HARVEST, top left panel: is the second picture (odd rows, odd columns) a turned copy of the first? Run from the project folder."
import numpy as np, resource
from scipy.ndimage import affine_transform, gaussian_filter
resource.setrlimit(resource.RLIMIT_AS,(3<<30,3<<30))
f=np.fft.rfft2; g=np.fft.irfft2
def panel():
    H=np.fromfile("viewer/composites/one-offs/harvest.rgb",np.uint8).reshape(700,750,3)[:,np.arange(750)%15!=8].astype(float)
    P=H[2:320,0:374]                       # row 2 is even, column 0 is even
    c=P.reshape(159,2,187,2,3)
    return (c[:,0,:,0]+c[:,0,:,1]+c[:,1,:,0])/3, c[:,1,:,1]      # first picture (three of four pixels), second picture
def ncc(a,ma,b,mb,least):
    "masked normalised correlation at every shift of a over b"
    s=(a.shape[0]+b.shape[0],a.shape[1]+b.shape[1])
    X=lambda u,v:g(np.conj(f(u,s))*f(v,s),s)
    a=a*ma;b=b*mb
    n=np.maximum(X(ma,mb),1e-6);sa=X(a,mb);sb=X(ma,b)
    num=X(a,b)-sa*sb/n; va=X(a*a,mb)-sa*sa/n; vb=X(ma,b*b)-sb*sb/n
    r=num/np.sqrt(np.maximum(va,1e-9)*np.maximum(vb,1e-9)); r[n<least]=-9
    i=np.unravel_index(r.argmax(),s); dy,dx=[k if k<b.shape[j] else k-s[j] for j,k in enumerate(i)]
    return r[i],dy,dx,n[i]
def turned(a,deg,scale=1,mirror=False):
    if mirror:a=a[:,::-1]
    t=np.deg2rad(deg);M=np.array([[np.cos(t),-np.sin(t)],[np.sin(t),np.cos(t)]])/scale
    N=300;c=np.array(a.shape)/2-.5;o=c-M@np.array([N/2-.5]*2)
    return (affine_transform(a,M,o,(N,N),order=1),(affine_transform(np.ones_like(a),M,o,(N,N),order=1)>.99).astype(float))
if __name__=="__main__":
    A,B=[gaussian_filter(x.mean(2),1) for x in panel()]
    M=np.ones_like(B);L=M.copy();L[:,94:]=0
    def scan(angles,mask,least,**k):
        return max((ncc(*turned(A,d,**k),B,mask,least)+(d,) for d in angles))
    for mir in (0,1):
        s=sorted((ncc(*turned(A,d,mirror=mir),B,M,.4*B.size)+(d,) for d in range(-180,180)),reverse=True)
        print("mirrored" if mir else "as it is","best angles:",[(round(x[0],3),x[4],x[1],x[2]) for x in s[:4]],"best more than 5 degrees off: %.3f at %d"%next((x[0],x[4]) for x in s if abs(x[4]-s[0][4])>5))
        top=s[0][4]
        print("  score with no turn: %.3f"%next(x[0] for x in s if x[4]==0))
        for nm,m in (("left half",L),("right half",1-L)):
            h=scan(range(-180,180),m,.3*m.sum(),mirror=mir);print("  %s alone: %.3f at %d degrees, shift %d %d"%(nm,h[0],h[4],h[1],h[2]))
    best=max((ncc(*turned(A,d,sc),B,M,.4*B.size)+(d,sc) for sc in np.arange(.8,1.26,.05) for d in range(-180,180,3)))
    print("with a change of size, coarse:",best)
    fine=max((ncc(*turned(A,d,sc),B,M,.4*B.size)+(d,sc) for sc in np.arange(best[5]-.05,best[5]+.051,.01) for d in np.arange(best[4]-3,best[4]+3.1,.5)))
    print("fine: score %.3f, shift %d %d, overlap %d cells, angle %.1f, size %.2f"%fine)
