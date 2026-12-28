"""BRING: every mixed pixel read as own colour P and mixed-in colour C -> used by the others; prints half A -> decode.txt"""
import sys; sys.path[:0]=["analysis/bring-unmixed"]
from lib import *
n=147; X=lay((rgb()-3.3)/248.7); ok=np.isfinite(X[...,0]); ST=np.array([0,.18,.42,.58,.82,1])
def model():
    "all colours that a mix can give: value, P, C, kind (0 plain, 1 weight .18, 2 weight .58)"
    R=[]
    for p in np.ndindex(2,2,2):
        p=np.array(p); R.append((p*1.,p,p,0)); w,k=(.18,1) if p.min()==p.max() else (.58,2)
        for c in np.ndindex(2,2,2):
            c=np.array(c)
            if (c!=p).any(): R.append(((1-w)*p+w*c,p,c,k))
    return R
M=model(); MV=np.array([m[0] for m in M]); MP=np.array([m[1] for m in M]); MC=np.array([m[2] for m in M]); MK=np.array([m[3] for m in M])
def decode(X):
    f=np.nan_to_num(X).reshape(-1,3); d=abs(f[:,None]-MV[None]).max(2); j=d.argmin(1); b=d[np.arange(len(f)),j]; j[b>.1]=-1; j=np.where(np.isfinite(X[...,0].ravel()),j,-2); s=X.shape[:-1]
    P=np.where(j[:,None]>=0,MP[j],-1).reshape(s+(3,)); C=np.where(j[:,None]>=0,MC[j],-1).reshape(s+(3,)); K=np.where(j>=0,MK[j],j).reshape(s); return P,C,K
P,C,K=decode(X); lab=np.minimum.reduce([np.rot90(np.arange(n*n).reshape(n,n),k) for k in range(4)])
o,w=orbits(np.where(ok[...,None],X,np.nan)); hh=halves(len(w)); A=np.isin(lab,lab[w[hh][:,0]+73,w[hh][:,1]+73])&ok; Bh=ok&~A; Bh[73,73]=False
y,x=np.mgrid[:n,:n]; BLK=(y>=16)&(y<=93)&(x>=55)&(x<=133)|(y>=62)&(y<=92)&(x<55)
code=lambda q:(q*np.array([4,2,1])).sum(-1)
cls=lambda q:np.where(q.min(-1)<0,9,np.where(q.max(-1)==0,0,np.where(q.min(-1)==1,2,1)))     # black, coloured, white
if __name__=="__main__":
    np.set_printoptions(linewidth=180,suppress=True,precision=2)
    print("half A: not read",(K[A]==-1).sum(),"plain",(K[A]==0).sum(),"weight .18",(K[A]==1).sum(),"weight .58",(K[A]==2).sum())
    TK,TP,TX,TB=np.rot90(K),np.rot90(P),np.rot90(X),np.rot90(BLK)
    for t in range(4):
        q=np.rot90(P,t); m=A&(K>0)&(q.min(-1)>=0); print("turn",t,"C equal to the turned place's own colour in all three channels: %.3f, channels %.3f (%d)"%((C==q).all(-1)[m].mean(),(C==q)[m].mean(),m.sum()))
    for nm,zone in(("turned place outside block and band",~TB),("inside",TB)):
        for k in(0,1,2): m=A&(K>0)&(TK==k)&zone; print(nm,"| turned place of kind",k,"n",m.sum(),"C is the place's own colour %.3f"%(C==TP)[m].all(-1).mean() if m.any() else "","channels C (row 0/1) by own (column 0/1)",np.array([[((C[m]==i)&(TP[m]==j)).sum() for j in(0,1)] for i in(0,1)]).tolist())
        m=A&(K>0)&(TK==0)&zone; print("   plain places: C black/coloured/white (rows) by shown black/coloured/white\n",np.array([[((cls(C)==i)&(cls(TP)==j)&m).sum() for j in range(3)] for i in range(3)]))
        for k in(1,2): m=A&(K>0)&(TK==k)&zone; print("   places of kind",k,": C by own colour\n",np.array([[((cls(C)==i)&(cls(TP)==j)&m).sum() for j in range(3)] for i in range(3)]))
