"""Do videos go missing in long pauses? Run: nice python3 -I analysis/original-series/merge/pauses.py > analysis/original-series/merge/pauses.txt
Each once-only colour of 7a is either in 7b near its place or lost from it. If pauses mean losses, 7b should be slower around the lost ones; the same the other way round.
Luck: the run's times slid round by a random amount, 4,000 times."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); sys.path.insert(0,H+"/../parts")
from overlap import *
rng=np.random.default_rng(2); e=int(end); G=np.interp(np.arange(e),F,np.arange(270.)); n=0
def test(name,x,y,Yr,M,L):
    global n; c=C.Counter(x); k=[i for i in range(len(x)) if c[x[i]]==1 and all7[x[i]]<=12]; h=np.array([x[i] in y[max(0,int(M[i])-40):int(M[i])+41] for i in k]); at=np.array([int(M[i]) for i in k])
    for clock in ("file","up"):
        t=np.sort([r[clock] for r in Yr[:L+30]]).astype(float); d=np.minimum(np.diff(t),300)[:L]
        for w in (2,5,10):
            s=np.convolve(np.pad(d,w,"reflect"),np.ones(2*w+1)/(2*w+1),"valid"); f=lambda z:z[np.minimum(at,L-1)][~h].mean()-z[np.minimum(at,L-1)][h].mean()
            v=f(s); luck=np.mean([f(np.roll(s,rng.integers(L)))>=v for _ in range(4000)]); n+=1; g=s[np.minimum(at,L-1)]
            print(f"{name}, {clock} time, {2*w+1} pauses round the place: {g[~h].mean():.1f} s a video beside {int((~h).sum())} lost, {g[h].mean():.1f} beside {int(h.sum())} found; luck {luck:.0%}")
test("lost from 7b",xa,xb,B,F,e); test("lost from 7a",xb[:e],xa,A,G,269); print("comparisons",n)
