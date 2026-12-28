from pathlib import Path as _Path; PROJECT = str(_Path(__file__).resolve().parents[3])
import csv,numpy as np
from collections import Counter
D=PROJECT + "/transcripts/twitter/"
def g(f,N):
    s=np.full(N,-1);
    for r in csv.DictReader(open(D+f)): s[int(r["number"])]=ord(r["sound"])-65
    return s
c=g("cab-values.csv",1024);m=g("mul-values.csv",4096)
for nm,q in(("fwd",c),("reversed",c[::-1])):
    b=[]
    for o in range(-1023+100,4096-100):
        a=np.arange(1024)+o;k=(a>=0)&(a<4096);x=q[k];y=m[a[k]];w=(x>=0)&(y>=0);b.append(((x[w]==y[w]).sum()/w.sum()-1/19)/np.sqrt(18/361/w.sum()))
    b=np.array(b);print(nm,"best z",b.max(),"expected max about",np.sqrt(2*np.log(len(b))))
# every 2nd / 4th / 2x2 sub-grids
G=m.reshape(64,64)
for r in(0,1):
    for k in(0,1): x=G[r::2,k::2].ravel();w=(x>=0)&(c>=0);print("subgrid",r,k,(x[w]==c[w]).mean(),"chance",1/19)
L="eeeeqcusnnuscesq?es"
for nm,s in(("CAB",c),("MUL",m)):
    t="".join("?" if v<0 else L[v] if v!=16 else "_" for v in s)
    p=np.array([t.count(x) for x in "sequnc_"])/sum(t.count(x) for x in "sequnc_")
    print(nm,"chi2 equal use of 19:",round(float((lambda a:((a-a.mean())**2/a.mean()).sum())(np.bincount(s[s>=0],minlength=19))),1),"df18",Counter(t))
    rng=np.random.default_rng(0);a=np.array(list(t));ok=np.isin(a,list("sequnc_"))
    cnt=lambda t:[t.count(w) for w in("seq","sequ","seque","sequen","sequence","ence","queen","essence","scene")]
    real=cnt(t);sim=[]
    for _ in range(300): b=a.copy();b[ok]=rng.permutation(a[ok]);sim.append(cnt("".join(b)))
    sim=np.array(sim);print("  words",real,"chance",sim.mean(0).round(2),"p",(sim>=real).mean(0))
