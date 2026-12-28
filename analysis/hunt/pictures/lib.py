import numpy as np,math
D='WORK_FOLDER/hunt/pictures/'
T={k:v for k,v in np.load(D+'tab.npz').items()}
A='ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
ci=np.array([A.index(c) if len(c)==1 and c in A else -1 for c in T['ch']])
se=T['season'];rgb=np.rint(T['rgb']).astype(int);num=T['num'];dx=T['dx'];dy=T['dy'];dot=(T['depth']>4)&T['ok']&(se<99)
def sf(z):return .5*math.erfc(z/2**.5)
def chi2sf(x,k):
    if k<1:return 1.
    return sf(((x/k)**(1/3)-(1-2/(9*k)))/math.sqrt(2/(9*k)))
def cont(a,b):
    a=np.unique(a,return_inverse=True)[1];b=np.unique(b,return_inverse=True)[1]
    r,c=a.max()+1,b.max()+1;n=len(a)
    if r<2 or c<2:return 0,0,1.
    O=np.bincount(a*c+b,minlength=r*c).reshape(r,c);E=O.sum(1)[:,None]*O.sum(0)[None]/n
    x=((O-E)**2/E).sum();df=(r-1)*(c-1)
    # exact permutation mean/var of chi2 is close to df*n/(n-1), 2df for large n; use sparse-safe normal/WH
    return x,df,chi2sf(x,df)
def rank(v):
    u,inv,ct=np.unique(v,return_inverse=True,return_counts=True);e=np.cumsum(ct);return (e-(ct-1)/2)[inv],ct
def kw(g,v):
    r,ct=rank(v);n=len(v);g=np.unique(g,return_inverse=True)[1];k=g.max()+1
    if k<2 or len(ct)<2:return 0,0,1.
    m=np.bincount(g);s=np.bincount(g,r)
    H=12/(n*(n+1))*(s**2/m).sum()-3*(n+1);H/=1-((ct**3-ct).sum())/(n**3-n)
    return H,k-1,chi2sf(H,k-1)
