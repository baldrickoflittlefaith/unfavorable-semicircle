"""1k: does one .NET generator run on through a season of which videos were lost?  Use: python3 -B lossy.py > lossy.txt"""
import sys; sys.path.insert(0,"analysis/mnat-round3"); from triples import *; from scipy.stats import binom
I0,J0=56,35; QS=(0,.05,.1,.15,.2,.25,.3,.35,.4,.45,.5,.6); AL="0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
WT=[];KEY=[]
for q in QS:                                                # chance that a true distance (I,J), J nearer, is seen as (i,j)
    pm=np.array([[binom.pmf(k,n-1,1-q) if n else 0 for k in range(57)] for n in range(57)])   # n numbers back: k held between
    for I in range(1,I0):
        for J in range(0,min(I,J0)):
            w=np.zeros((I0,I0)); a=pm[J] if J else None; b=pm[I-J]
            if J==0: w[1:I0,0]=pm[I][:I0-1]
            else:
                for j in range(1,J+1): w[j+1:I0,j]=a[j-1]*b[:I0-j-1]
            WT.append(w[:,:J0].ravel().astype(np.float32)); KEY.append((q,I,J))
WT=np.array(WT); NR=np.sqrt((WT**2).sum(1)); WT/=np.maximum(NR,1e-9)[:,None]; WT[NR<1e-6]=0; print("weights",WT.shape)
def cen(F): return np.array([np.where(np.abs(f)>0,f-f[np.abs(f)>0].mean(),0)/np.sqrt((np.abs(f)**2).sum()/max((np.abs(f)>0).sum(),1)) if (np.abs(f)>0).any() else f for f in F])
def look(F,name,lab,quiet=False):
    F=cen(F); f,n=F.shape; out=[]
    for a in range(f):
        for b in range(f):
            for c in range(f):
                P=np.zeros((I0,J0),np.float32)
                for i in range(I0):
                    p=F[a,i:]*F[b,:n-i].conj()
                    for j in range(J0):
                        if (a==b and i==0) or (b==c and i==j) or (a==c and j==0): P[i,j]=1; continue
                        k=max(i,j); x=p[k-i:]*F[c,k-j:n-j]; m=(np.abs(x)>0).sum(); P[i,j]=abs(x.sum())**2/max(m,30)
                S=WT@(P.ravel()-1); h=int(S.argmax()); out.append((float(S[h]),lab[a],lab[b],lab[c])+KEY[h])
    out.sort(reverse=True)
    if not quiet: print(f"{name}: {n} videos; highest",[(round(x[0],1),)+x[1:] for x in out[:2]],flush=True)
    return out[0][0]
def made(n,d,lost,Q,seed): u=(run(seed,n*d)/M).astype(float).reshape(n,d)[:,:len(Q)]; u=u[g.random(n)>lost]; return e(((u*Q).astype(int)+.5)/Q).T
def shuf(F):
    o=np.arange(F.shape[1])
    for i in range(0,len(o),100): o[i:i+100]=g.permutation(o[i:i+100])
    return F[:,o]
if __name__=="__main__":
    for d,q in ((1,.15),(1,.3),(1,.45)): look(made(7000,d,q,[36],99+d),f"planted, letter only, {q} lost",["letter"])
    look(made(7000,4,.3,[1000000,36],7),"planted, 4 numbers, title and letter, 0.3 lost",["title","letter"])
    z=np.load("analysis/layout/tab.npz"); s=z["season"]; w=np.array([AL.find(x) if len(x)==1 else -1 for x in z["ch"]]); an=lambda v,ok:np.where(ok,e(v),0)
    T=an((z["num"]+.5)/1e6,z["num"]>=0); L=an((w+.5)/36,w>=0); ok=z["depth"]>12; X=an((z["dx"]+.5)/50,ok); Y=an((z["dy"]+.5)/50,ok)
    for k in (3,4,5,7,8,11,13,14,16,6,9,10,17,1):
        i=np.flatnonzero(s==k)
        if k==7: r=w[i]; big=np.flatnonzero(r>1); i=i[big[0]:]; print("season 7 from its video",int(big[0]))
        lab=["title","column","row","letter"] if k!=1 else ["title","column","row"]; F=np.array([T,X,Y,L][:len(lab)])[:,i]
        r=look(F,f"season {k}",lab)
        if k in (4,5,7,16): print("     exchanged:",round(look(shuf(F),"",lab,True),1),flush=True)
