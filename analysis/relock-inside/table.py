"""Records of three values: a program's table of functions?  python -B table.py WORK RELOCK.webm"""
import sys
from across import *
W,f=sys.argv[1:3]; R=load(f); kept=np.load(W+"/kept.npy"); n=590; T=SR/2773.; rng=np.random.default_rng(1)
for c in (0,1):
    for a,b in ((598,618),(618,638),(1156,1185)):
        i=(np.array([a,b])*SR/(P-G)).astype(int); s=np.round(E0+kept[i[0]:i[1]]*P+6).astype(int); x=R[s[:,None]+np.arange(n),c].astype(float); tt=np.linspace(-1,1,n); V=np.vander(tt,5); x-=x@np.linalg.pinv(V).T@V.T; w=np.hanning(n)*np.exp(-2j*np.pi*np.arange(n)/(3*T)); ph=np.angle((x*w).sum(1))/2/np.pi*3*T   # the crest of the band, in samples
        best=None
        for sh in np.arange(0,T,1.):                       # where the values stand, against the crest
            t0=(-ph+sh)%(3*T); m=int((n-3*T)/(3*T))-1; t=t0[:,None,None]+3*T*np.arange(m)[None,:,None]+T*np.arange(3); j=t.astype(int); u=t-j; r=np.arange(len(x))[:,None,None]; v=x[r,j]*(1-u)+x[r,np.minimum(j+1,n-1)]*u
            C=np.zeros((2,3,3))
            for q,vv in enumerate((v,v[:,rng.permutation(m)])):
                for p in range(3):
                    for z in range(3): A=vv[:,:-1,p].ravel(); B=vv[:,1:,z].ravel(); C[q,p,z]=np.corrcoef(A,B)[0,1]
            top=np.max(C[0]); 
            if best is None or top>best[0]: best=(top,sh,C,[round(float(v[:,:,p].std()),3) for p in range(3)],[round(float(v[:,:,p].mean()),3) for p in range(3)])
        print("side",c,a,b,"shift",best[1],"spread of the columns",best[3],"means",best[4],"\n  column (row) with column of the next record:",np.round(best[2][0],2).tolist(),"\n  shuffled:",np.round(best[2][1],2).tolist())
