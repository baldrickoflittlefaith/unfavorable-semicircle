"""How wide are the rows of each run? If rows are W long, a video should look like the one W places before it.
Run: nice python3 -I analysis/original-series/parts/widths.py > analysis/original-series/parts/widths.txt
A. Plain: the average colour difference (squared, capped at the run's own spread) at every distance 12 to 250 (at most half the run; from 3 for runs under 200 videos).
   Shorter ones only show that neighbours look alike. A width shows as
   a dip against its neighbours (7 each side). Dip strength is in units of the scatter of all the dips. The same is done on 200 shuffles of the
   run's own videos, moved about in blocks of 6 so that short likenesses stay: 'luck' is how often a shuffle has a dip as strong anywhere.
B. In pieces, for runs of 1,000 or more, because lost videos move the rows: in windows of 200 videos (step 50), the distance (30 to 200) with the
   clearest dip. Shows the commonest distances among the clear windows (dip over 5 scatters).
C. The width the community drew it at, and how strong a dip there is there.
Lost videos make a measured distance too SHORT, never too long, so the true width is at or a little above the commonest distance."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
R,_=load(); X=np.array([r["rgb"] for r in R],float); S=np.array([r["season"] for r in R]); rng=np.random.default_rng(7)
COM={1:43,2:30,3:27,4:69,5:68,6:70,7:78,8:29,9:65,10:72,11:59,12:38,13:34,14:40,15:15,16:95,17:93,20:15}
runs=[(str(s),np.flatnonzero(S==s)) for s in range(1,26)]; j7=dict(runs)["7"]; runs[6:7]=[("7a",j7[:270]),("7b",j7[270:])]
def dips(x,lo,hi):
    v=2*x.var(0).sum()+1e-9; L=np.arange(max(1,lo-7),hi+8); L=L[L<len(x)-4]; c=np.array([np.minimum(((x[l:]-x[:-l])**2).sum(1),v).mean() for l in L])/v
    m=np.array([np.median(np.r_[c[max(0,i-7):i],c[i+1:i+8]]) for i in range(len(c))]); d=m-c; k=(L>=lo)&(L<=hi); d,L=d[k],L[k]
    e=np.array([1/np.sqrt(len(x)-l) for l in L]); z=d/e; z/=1.4826*np.median(np.abs(z-np.median(z)))+1e-9; return L,z,d
out={}
for name,j in runs:
    x=X[j]; n=len(x)
    if n<20: print(f"run {name}: {n} videos, too few to measure"); continue
    hi=min(250,n//2); lo=12 if n>=200 else 3; L,z,d=dips(x,lo,hi); o=np.argsort(-z)[:6]; b=6; N=60 if n>3000 else 200; top=[]
    for _ in range(N):
        q=[x[i:i+b] for i in range(0,n,b)]; y=np.concatenate([q[i] for i in rng.permutation(len(q))]); top.append(dips(y,lo,hi)[1].max())
    luck=np.mean(np.array(top)>=z[o[0]]); w=COM.get(int(name.rstrip("ab")))
    print(f"run {name}: {n} videos. Clearest distances (dip strength): "+", ".join(f"{L[i]} ({z[i]:.1f})" for i in o)+f"; luck {luck:.0%} (shuffles' median best {np.median(top):.1f})"+(f"; community width {w}: {z[L==w][0]:.1f}, rank {int((z>z[L==w][0]).sum())+1} of {len(L)}" if w and lo<=w<=hi else ""))
    out[name]=dict(top=[int(L[i]) for i in o],luck=round(float(luck),2),community=w,community_rank=int((z>z[L==w][0]).sum())+1 if w and lo<=w<=hi else None)
    if n>=1000:
        H=C.Counter(); t=0; end=C.Counter()
        for p in range(0,n-199,50):
            l,zz,_=dips(x[p:p+200],30,150) if 1 else 0; t+=1; k=int(np.argmax(zz))
            if zz[k]>5: H[int(l[k])]+=1; end[int(l[k])]+=(p>n*.7)
        print(f"    in pieces: {sum(H.values())} of {t} windows clear; commonest {H.most_common(8)}; in the last 30%: {end.most_common(5)}")
a,b=dict(runs)["23"],10; L,z,d=dips(X[a],3,50); print(f"run 23 at 10 wide, the size the nameless video gives: strength {z[L==10][0]:.1f}, rank {int((z>z[L==10][0]).sum())+1} of {len(L)}")
# 7a and 7b are one picture, each with different videos missing: merge the start of both and measure again
def tol(a,b,skip=.35):
    c=np.minimum(((a[:,None]-b[None])**2).sum(2)/900,1); n,m=c.shape; M=np.zeros((n+1,m+1)); M[0]=np.arange(m+1)*skip; M[:,0]=np.arange(n+1)*skip; T=np.zeros((n+1,m+1),int)
    for i in range(1,n+1):
        for k in range(1,m+1): v=(M[i-1,k-1]+c[i-1,k-1],M[i-1,k]+skip,M[i,k-1]+skip); T[i,k]=int(np.argmin(v)); M[i,k]=v[T[i,k]]
    k=int(np.argmin(M[n])); i=n; out=[]
    while i or k:
        t=T[i,k] if i and k else (1 if i else 2); out.append(a[i-1] if t!=2 else b[k-1]); i-=t!=2; k-=t!=1
    return np.array(out[::-1])
y=tol(X[j7[:270]],X[j7[270:600]]); L,z,d=dips(y,12,min(150,len(y)//2)); o=np.argsort(-z)[:6]; print(f"7a and the start of 7b merged: {len(y)} videos from 270 and about 230; clearest distances",[(int(L[i]),round(float(z[i]),1)) for i in o])
print("Divisors, a hint only:",{nm:[f"{a}x{len(j)//a}" for a in range(3,int(len(j)**.5)+1) if len(j)%a==0] for nm,j in runs})
import json; json.dump(out,open(os.path.dirname(os.path.abspath(__file__))+"/widths.json","w"),indent=0)
