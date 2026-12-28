"""Is one run the same picture as another, started again? Looks for the same uncommon colours, exact to the last digit, in the same order.
Run: nice python3 -I analysis/original-series/parts/restart.py > analysis/original-series/parts/restart.txt
Uncommon = used at most 12 times in the whole original series. Score = longest run of such colours found in both stretches in the same order (either may skip some).
Part 1: season 7's first 270 videos (7a) against each stretch of 330 in the rest (7b), every 10 videos.
Part 2: every pair of runs: the uncommon colours they share, and whether these come in the same order (rank correlation of their places)."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
R,_=load(); X=[tuple(r["rgb"]) for r in R]; S=np.array([r["season"] for r in R]); N=C.Counter(X)
def lcs(a,b):
    M=np.zeros((len(a)+1,len(b)+1),int)
    for i,x in enumerate(a):
        for j,y in enumerate(b): M[i+1,j+1]=M[i,j]+1 if x==y else max(M[i,j+1],M[i+1,j])
    i,j=len(a),len(b); p=[]
    while i and j:
        if a[i-1]==b[j-1]: p.append((i-1,j-1)); i-=1;j-=1
        elif M[i-1,j]>=M[i,j-1]: i-=1
        else: j-=1
    return p[::-1]
def rare(j,m=12): return [k for k in j if N[X[k]]<=m]
J=np.flatnonzero(S==7); A,B=J[:270],J[270:]
def score(q,m):
    a,b=rare(A,m),rare(B[q:q+330],m); p=lcs([X[k] for k in a],[X[k] for k in b]); return len(p),[(a[i],b[j]) for i,j in p],len(a),len(b)
for m in (12,40):
    s=[(score(q,m)[0],q) for q in range(0,len(B)-329,10)]; n,p,na,nb=score(0,m)
    print(f"uncommon = at most {m} uses: 7a has {na}, the start of 7b has {nb}. In the same order: {n} at the start of 7b; {len(s)-1} later starts: best {max(x for x,q in s if q>=330)} (at 330 or later), middle {np.median([x for x,q in s if q>=330]):.0f}; backwards {len(lcs([X[k] for k in rare(A,m)][::-1],[X[k] for k in rare(B[:330],m)]))}")
    if m==12: print("  the matches, as (place in 7a, place in 7b, colour, letters):",[(int(a-A[0]+1),int(b-B[0]+1),"%02x%02x%02x"%X[a],R[a]["char"][:1]+">"+R[b]["char"][:1]) for a,b in p])
print("\nEvery pair of runs (7 split in two), uncommon colours used at most 3 times in each run, at least 5 shared. +1 = same order, 0 = unrelated")
runs={str(s):np.flatnonzero(S==s) for s in sorted(set(S))}; runs["7a"],runs["7b"]=A,B; del runs["7"]; K=list(runs); t=0
for x in range(len(K)):
    for y in range(x+1,len(K)):
        a,b=runs[K[x]],runs[K[y]]; ca,cb=C.Counter(X[k] for k in a),C.Counter(X[k] for k in b); t+=1
        both=[c for c in ca if c in cb and ca[c]<=3 and cb[c]<=3]
        if len(both)<5: continue
        pa,pb=({X[k]:i for i,k in reversed(list(enumerate(z)))} for z in (a,b)); u=np.argsort(np.argsort([pa[c] for c in both])); v=np.argsort(np.argsort([pb[c] for c in both]))
        r=np.corrcoef(u,v)[0,1]; z=r*(len(both)-1)**.5
        print(f"  {K[x]} and {K[y]}: {len(both)} shared of {len(ca)} and {len(cb)}, order {r:+.2f}, {z:+.1f} standard errors{'   <--' if z>4 else ''}")
print("pairs tried",t)
