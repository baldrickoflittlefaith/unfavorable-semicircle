"G and I: does the dot pattern itself repeat, inside a panel, between colours, or between panels?"
from neigh import *
def res(a,s0=4.):
    m=dots(a);s=np.clip(smooth(m,s0),0,1);v=s*(1-s);ok=(s>.03)&(s<.97);return np.where(ok,(m-s)/np.sqrt(np.maximum(v,1e-3)),0).astype(np.float32)
def corr(x,y):
    "z of the sum of products at every distance"
    h=x.shape[0]+y.shape[0];w=x.shape[1]+y.shape[1]
    F=lambda t:np.fft.rfft2(t,(h,w)); c=np.fft.irfft2(np.conj(F(x))*F(y),(h,w)); v=np.fft.irfft2(np.conj(F(x*x))*F(y*y),(h,w)); n=np.fft.irfft2(np.conj(F((x!=0)*1.))*F((y!=0)*1.),(h,w))
    return np.where(n>1500,c/np.sqrt(np.maximum(v,1)),0),c/np.maximum(n,1)
def top(z,r,skip,sym,n=6):
    h,w=z.shape;z=z.copy();out=[]
    yy=np.minimum(np.arange(h),h-np.arange(h))[:,None];xx=np.minimum(np.arange(w),w-np.arange(w))[None]
    if skip: z[(yy<=6)&(xx<=6)]=0
    z0=z.copy()
    if sym: z[h//2+1:]=0
    for i in np.argsort(-z.ravel())[:n]:
        y,x=divmod(int(i),w); ring=max(z0[(y+j)%h,(x+k)%w] for j in range(-4,5) for k in range(-4,5) if max(abs(j),abs(k))>=2)
        out.append("(%d down,%d across: z %.1f, corr %.3f, round it %.1f)"%(y-h*(y>h//2),x-w*(x>w//2),z0[y,x],r[y,x],ring))
    return " ".join(out)
sys.argv[1:] and [P.pop(k) for k in list(P) if not k.startswith(tuple(sys.argv[1:]))]
R={k:res(a) for k,a in P.items()}
for k,v in R.items():
    print("==",k)
    for i,n in enumerate(("red","green","blue","lit")): print("  ",n,top(*corr(v[...,i],v[...,i]),True,True,4))
    for i,j in ((0,1),(1,2),(0,2)): print("   colours",i,j,top(*corr(v[...,i],v[...,j]),False,False,3),flush=True)
print("== panels against each other")
g=[k for k in P if k.startswith("GOLDEN")]+["HARVEST TL odd","HARVEST TL even","HARVEST bottom","HARVEST TR"]
for i,a in enumerate(g):
    for b in g[:i]: print("  ",a,"/",b,top(*corr(R[a][...,3],R[b][...,3]),False,False,2),flush=True)
