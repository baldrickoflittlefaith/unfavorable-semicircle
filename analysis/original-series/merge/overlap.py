"""How much of the opening does each run hold? Run: nice python3 -I analysis/original-series/merge/overlap.py > analysis/original-series/merge/overlap.txt
Colours used once in one run's opening are looked up, exactly, in the other. Order only has to agree to within W places, because uploads overtook each other.
Chance is measured by looking in the wrong place (shifted by 60 to 150 places, or later in 7b)."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+"/../parts")
from common import *
R,_=load(); J=[r for r in R if r["season"]==7]; A,B=J[:270],J[270:]; xa=[tuple(r["rgb"]) for r in A]; xb=[tuple(r["rgb"]) for r in B]
ca,cb,all7=C.Counter(xa),C.Counter(xb[:400]),C.Counter(xb)
P=np.array(sorted((xa.index(c),xb.index(c)) for c in ca if ca[c]==1 and cb[c]==1 and all7[c]<=12)); P=P[P[:,1]<300]
def curve(P):   # smooth place map: straight-line fits in a moving window, outliers down-weighted
    g=np.arange(270); y=np.zeros(270)
    for i in g:
        w=np.exp(-.5*((P[:,0]-i)/30)**2); v=w.copy()
        for _ in range(12): c=np.polyfit(P[:,0]-i,P[:,1],1,w=np.sqrt(v)+1e-9); r=P[:,1]-np.polyval(c,P[:,0]-i); v=w/(1+(r/8)**2)
        y[i]=c[1]
    return np.maximum.accumulate(y)
F=curve(P); res=P[:,1]-F[P[:,0]]; end=F[-1]+1
if __name__=="__main__":
    print(f"{len(P)} colours used once in each opening. 7a's 270 videos reach place {end:.0f} of 7b. Distance from the smooth path, in 7b places: half within {np.median(abs(res)):.0f}, 80% within {np.percentile(abs(res),80):.0f}, 90% within {np.percentile(abs(res),90):.0f}")
    G=np.interp(np.arange(int(end)),F,np.arange(270.))
    def share(x,y,M,W,sh=0):   # share of once-only colours of x found in y within W of the mapped place
        c=C.Counter(x); k=[i for i in range(len(x)) if c[x[i]]==1 and all7[x[i]]<=12]; h=[x[i] in y[max(0,int(M[i])+sh-W):max(0,int(M[i])+sh+W+1)] for i in k]; return np.mean(h),len(k)
    xo=xb[:int(end)]
    for W in (5,10,20,40,60):
        f,n=share(xa,xb,F,W); b=np.mean([share(xa,xb,F,W,s)[0] for s in range(400,6500,100)]); g,m=share(xo,xa,G,W)
        fb=(f-b)/(1-b); gb=(g-b)/(1-b); print(f"within {W}: 7b holds {f:.0%} of 7a's {n} once-only colours (chance {b:.1%}); 7a holds {g:.0%} of 7b's {m}. Whole opening, if exact: {270/gb:.0f} from 7b's share, {end/fb:.0f} from 7a's; both lost {(1-fb)*(1-gb):.0%}; whole of 7b {len(xb)/fb:.0f} (95%: {len(xb)/min(1,fb+1.96*(f*(1-f)/n)**.5):.0f} to {len(xb)/(fb-1.96*(f*(1-f)/n)**.5):.0f})")
    # could the same pixel come back slightly changed? near-misses (1 to 4 apart, not themselves in 7a) beside lost colours, against beside found ones
    X=np.array(xb,float); t={}
    for W in (10,20):
        for i in range(270):
            c=xa[i]
            if ca[c]>1 or all7[c]>12: continue
            lo,hi=max(0,int(F[i])-W),int(F[i])+W+1; found=c in xb[lo:hi]; near=[xb[j] for j in range(lo,hi) if 0<np.sqrt(((X[j]-c)**2).sum())<=4 and xb[j] not in ca]; t.setdefault((W,found),[]).append(bool(near))
        a,b=t[W,False],t[W,True]; print(f"near-miss beside a colour that was not found: {sum(a)} of {len(a)}; beside one that was: {sum(b)} of {len(b)} (within {W})")
    s2=[r for r in R if r["season"]==2]; s25=[r for r in R if r["season"]==25]
    for q,w in ((19,s2),(24,s25)):
        z=[r for r in R if r["season"]==q]; print("season",q,"repeats exactly",sum(tuple(r["rgb"]) in {tuple(v["rgb"]) for v in w} for r in z),"of",len(z))
