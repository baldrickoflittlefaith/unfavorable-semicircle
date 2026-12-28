# Compares the old order (real.txt) with the new (real_best.txt, order_key.txt) per season: neighbours, shared runs, near ties, likely gaps.
# usage: order_compare.py > order_compare.txt   (run in this folder)
import collections,statistics as S
key=collections.defaultdict(list)
for l in open('order_key.txt'):
    s,n,tf,tl,k,_=l.split(); key[s].append((int(n),float(tf),float(tl),float(k)))
old=collections.defaultdict(list)
for l in open('real.txt'):
    s,c,n=l.split(); old[s].append(int(n))
def ident(seq):  # number -> occurrence-tagged id, so that repeated titles stay distinct
    seen=collections.Counter(); out=[]
    for n in seq: out.append((n,seen[n])); seen[n]+=1
    return out
def runs(breaks,n):  # lengths of maximal runs between break points (break i = between i and i+1)
    L=[];a=0
    for i in range(n-1):
        if breaks[i]: L.append(i+1-a); a=i+1
    L.append(n-a); return L
def intact(L,w): return sum(max(0,x-w+1) for x in L)/max(1,sum(L)-w+1)
print("season n | old/new: next-neighbour agree%, shared run mean, old 5-windows intact in new% | new: ties 0s% <=1s% <=2s%,"
      " neighbours agree% with back-1/back+1, likely gaps% (interval > 1.5 x median), run mean without tie<=1s or gap, 5-windows intact%")
back=lambda s:4 if s in('15','16','17') else 6
for s in map(str,range(1,26)):
    K=key[s]; n=len(K)
    if n<6: continue
    new=ident([x[0] for x in K]); od=ident(old[s]); pos={v:i for i,v in enumerate(new)}
    po=[pos[v] for v in od]                        # old order expressed as positions in the new order
    br_old=[po[i+1]!=po[i]+1 for i in range(n-1)]
    agree=100*(1-sum(br_old)/(n-1)); Lo=runs(br_old,n)
    d=[K[i+1][3]-K[i][3] for i in range(n-1)]
    t0=100*sum(x==0 for x in d)/(n-1); t1=100*sum(x<=1 for x in d)/(n-1); t2=100*sum(x<=2 for x in d)/(n-1)
    alt=[]
    for b in (back(s)-1,back(s)+1):
        o=sorted(range(n),key=lambda i:(min(K[i][1],K[i][2]-b),K[i][1],K[i][2]))
        alt.append(100*sum(o[i+1]==o[i]+1 for i in range(n-1))/(n-1))
    st=sorted(K[i][3] for i in range(n)); iv=[st[i+1]-st[i] for i in range(n-1)]; med=max(1,S.median(iv))
    gap=[x>1.5*med for x in d]
    br_new=[d[i]<=1 or gap[i] for i in range(n-1)]; Ln=runs(br_new,n)
    print(f"{s:>3} {n:5d} | {agree:5.1f} {S.mean(Lo):6.1f} {100*intact(Lo,5):5.1f} | {t0:4.1f} {t1:4.1f} {t2:4.1f}  {alt[0]:5.1f} {alt[1]:5.1f}"
          f"  {100*sum(gap)/(n-1):4.1f}  {S.mean(Ln):5.1f} {100*intact(Ln,5):5.1f}  (median interval {med:g} s)")
print("\nnew order, breaks at near ties only (gaps not counted): season, run mean and 5-windows intact% with ties <=1 s, then <=2 s")
for s in map(str,range(2,18)):
    K=key[s]; n=len(K); d=[K[i+1][3]-K[i][3] for i in range(n-1)]
    r=[]
    for t in (1,2): L=runs([x<=t for x in d],n); r+= [S.mean(L),100*intact(L,5)]
    print(f"{s:>3} {r[0]:6.1f} {r[1]:5.1f}   {r[2]:6.1f} {r[3]:5.1f}")
