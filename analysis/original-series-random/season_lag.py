"""Lag scan for one season: letter[t] = letter[t-a] -/+ letter[t-b] (or one off) mod N.  Season 16: 37 sounds in EL order; season 17: the 10 digits (N 10).
usage: season_lag.py SEASON N [shuffled SEED]"""
import sys, numpy as np
s,N=int(sys.argv[1]),int(sys.argv[2])
R=[l.split() for l in open('real.txt')]
c=np.array([int(r[1]) for r in R if int(r[0])==s]); c=np.where(c<N,c,-1)
if len(sys.argv)>3: rng=np.random.default_rng(int(sys.argv[4])); k=c>=0; c[k]=rng.permutation(c[k])
for sign in (-1,1):
    res=[]
    for a in range(2,121):
        for b in range(1,a):
            x,y,z=c[a:],c[:-a],c[a-b:-b]; ok=(x>=0)&(y>=0)&(z>=0)
            d=((x-(y+sign*z))%N)[ok]; hit=np.mean((d==0)|(d==(N-1 if sign<0 else 1))); res.append((hit,a,b))
    sh=np.array([r[0] for r in res]); med,sd=np.median(sh),np.std(sh); res.sort(reverse=True)
    print(f"season {s} N {N} {'minus' if sign<0 else 'plus'} {' '.join(sys.argv[3:])}: {np.count_nonzero(c>=0)} videos, median {med:.3f}; (55,34) z {([(h-med)/sd for h,a,b in res if (a,b)==(55,34)][0]):.1f}; top",
          "  ".join(f"({a},{b}) {h:.3f} z {(h-med)/sd:.1f}" for h,a,b in res[:4]))
