"""The lag scan of lag_scan.py on the Twitter series, whose sounds are proven .NET draws, one a clip.
Held clips are put in a row as in the original series, the missing numbers erased.  EXTRA drops a further share at random.
usage: twitter_lag.py SERIES EXTRA SEED     (SERIES: NIL POINT LEE EL RIA, from analysis/nil-seed/SERIES.txt)"""
import sys, numpy as np
k,extra,seed=sys.argv[1],float(sys.argv[2]),int(sys.argv[3])
A="0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"; N=36 if k in ("NIL","POINT","LEE") else 37; al=A if N==36 else A[:26]+"?"+A[26:]
t=open(f"analysis/nil-seed/{k}.txt").read().strip()
rng=np.random.default_rng(seed)
held=[c for c in t if c!="-" and rng.random()>=extra]
code=np.array([al.index(c) for c in held])
lost=1-len(held)/len(t)
res=[]
for a in range(2,91):
    for b in range(1,a):
        d=(code[a:]-(code[:-a]-code[a-b:-b]))%N; s=np.mean((d==0)|(d==N-1)); res.append((s,a,b))
sh=np.array([r[0] for r in res]); med,sd=np.median(sh),np.std(sh)
res.sort(reverse=True)
s55=[r[0] for r in res if r[1:]==(55,34)][0]
print(f"{k}: {len(t)} numbers, {len(held)} in the row ({lost:.0%} missing); (55,34) share {s55:.3f} z {(s55-med)/sd:.1f}; median {med:.3f}; top:",
      "  ".join(f"({a},{b}) {s:.3f} z {(s-med)/sd:.1f}" for s,a,b in res[:4]))
