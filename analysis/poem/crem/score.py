"""score.py CREM.npz BROAD.npz VERSEDIR : tests 1 to 4 and the word tests of CHECKS.txt. Needs numba and wordfreq's list as VERSEDIR/words.txt"""
import sys,re,numpy as np,numba as nb
from pathlib import Path
POEM="""By the swing of the square man
the tide of the seawater
seeps beneath the hidden rock
In the murkiness a generation will soon arrive
Violet orange often gives rise to the blue moon of yesteryear
A day in a drop, is an ocean in a monsoon
To generate clouds a storm becomes frightened.
A synchronized system is well distilled.
While, truth is carefully allocated
Such is a message of a simple thing.
A source of lost ancient wishes.
The time of tommorow is the bed of tracks
Hidden best of all is the distortion in flesh
The aggregate is abrasive, the
A time for new ages, comes wind of silence
For the lost past, is a answer to hope
The future has penmanship,
Ink of its work as already been split.""".split("\n")
norm=lambda s:re.sub(r" +"," ",re.sub(r"[^A-Z ]"," ",s.upper().replace("'","").replace("’",""))).strip()
L=[norm(x) for x in POEM]; ids=lambda s:np.array([1 if c==" " else ord(c)-63 for c in s],np.int64); NEG=-1e18
@nb.njit(cache=True)
def vit(E,y,free=False):
    """best path score. free: may start and end anywhere at no cost"""
    T=E.shape[0]; n=len(y); a=np.full(2*n+1,-1e18); b=a.copy(); best=-1e18
    for t in range(T):
        for s in range(2*n+1):
            v=a[s]
            if s>0 and a[s-1]>v: v=a[s-1]
            if s>1 and s%2==1 and y[s//2]!=y[s//2-1] and a[s-2]>v: v=a[s-2]
            if (free and s==1 and v<0) or (t==0 and s<2): v=0. if (free and s==1) or t==0 else v
            b[s]=v+E[t,y[s//2] if s%2 else 0]
        a,b=b,a
        if free and a[2*n-1]>best: best=a[2*n-1]
    return best if free else max(a[2*n],a[2*n-1])
@nb.njit(cache=True)
def path(E,y,free=False):
    T=E.shape[0]; S=2*len(y)+1; a=np.full((T,S),-1e18); k=np.zeros((T,S),np.int64)
    for t in range(T):
        for s in range(S):
            v=a[t-1,s] if t else -1e18; j=0
            if t and s>0 and a[t-1,s-1]>v: v=a[t-1,s-1]; j=1
            if t and s>1 and s%2==1 and y[s//2]!=y[s//2-1] and a[t-1,s-2]>v: v=a[t-1,s-2]; j=2
            if (free and s==1 and v<0) or (t==0 and s<2): v=0.; j=3
            a[t,s]=v+E[t,y[s//2] if s%2 else 0]; k[t,s]=j
    if free: t=int(a[:,S-2].argmax()); s=S-2
    else: t=T-1; s=S-1 if a[t,S-1]>a[t,S-2] else S-2
    first=np.full(len(y),-1); last=first.copy()
    while t>=0:
        if s%2:
            first[s//2]=t
            if last[s//2]<0: last[s//2]=t
        j=k[t,s]
        if j==3: break
        s-=j; t-=1
    return first,last
@nb.njit(cache=True)
def fwd(E,y):
    """pre[t]: best score of frames 0..t having finished the whole of y (last sign or the blank after it)"""
    T=E.shape[0]; n=len(y); a=np.full(2*n+1,-1e18); b=a.copy(); pre=np.empty(T)
    for t in range(T):
        for s in range(2*n+1):
            v=a[s]
            if s>0 and a[s-1]>v: v=a[s-1]
            if s>1 and s%2==1 and y[s//2]!=y[s//2-1] and a[s-2]>v: v=a[s-2]
            if t==0 and s<2: v=0.
            b[s]=v+E[t,y[s//2] if s%2 else 0]
        a,b=b,a; pre[t]=max(a[2*n],a[2*n-1])
    return pre
@nb.njit(cache=True)
def slot(E,pre,suf,y,lo,hi):
    """word y between a finished prefix and a suffix; suf[t]: best score of frames t.. starting exactly on the space after the word"""
    n=len(y); a=np.full(2*n+1,-1e18); b=a.copy(); best=-1e18
    for t in range(lo,hi):
        for s in range(1,2*n+1):
            v=a[s]
            if a[s-1]>v and s>1: v=a[s-1]
            if s>1 and s%2==1 and y[s//2]!=y[s//2-1] and a[s-2]>v: v=a[s-2]
            if s==1: v=max(a[1],pre[t-1] if t else 0.)
            b[s]=v+E[t,y[s//2] if s%2 else 0]
        a,b=b,a; e=max(a[2*n],a[2*n-1])+(suf[t+1] if t+1<len(suf) else 0.)
        if e>best: best=e
    return best
def load(f):
    z=np.load(f); return [np.log(z[k].astype(float)+1e-5) for k in "AB"]
def verse(d):
    out=[]
    for f in("19221.txt","1322.txt"):
        t=(Path(d)/f).read_text(errors="ignore"); t=t[t.index("*** START"):t.index("*** END")].split("\n")[60:]; out.append([norm(x) for x in t if len(norm(x))>12])
    return out
def stretches(V,n,k,rng,tol=0):
    """k stretches of n characters (within tol), each starting at a line start and ending at a word end, half from each book"""
    R=[]
    for B in V:
        got=set(); 
        while len(got)<k//2:
            i=rng.integers(len(B)-60); s=" ".join(B[i:i+60]); c=[m for m in range(n-tol,n+tol+1) if s[m]==" " and s[m-1]!=" "]
            if c: got.add(s[:c[rng.integers(len(c))]])
        R+=sorted(got)
    return R
def both(M,s,free=False): y=ids(s); return [vit(E,y,free) for E in M]
def main():
    M=load(sys.argv[1]); Bd=None if sys.argv[2]=="-" else load(sys.argv[2]); V=verse(sys.argv[3]); rng=np.random.default_rng(20261223); real=" ".join(L[:11]); n=len(real)
    orders=[]
    while len(orders)<1000:
        p=rng.permutation(11)
        if (p!=np.arange(11)).any(): orders.append(" ".join(L[i] for i in p))
    other=stretches(V,n,1000,rng,n//100)
    for name,X in(("TEST 1, CREM",M),("TEST 4, the same on BROAD",Bd)):
        if X is None: continue
        r=both(X,real); print(f"{name}: lines 1-11, {n} characters. A {r[0]:.1f} B {r[1]:.1f} mean {np.mean(r):.1f}")
        for nm,C in(("wrong orders",orders),("other verse",other)):
            c=np.array([both(X,s) for s in C]); m=c.mean(1); print(f"   {nm}: mean {m.mean():.1f} sd {m.std():.1f} best {m.max():.1f} | as good or better: {(m>=np.mean(r)).sum()} of {len(m)} (A {(c[:,0]>=r[0]).sum()}, B {(c[:,1]>=r[1]).sum()})")
    y=ids(real); al=[path(E,y) for E in M]; print("\nTIMES of the words (seconds; model A start-end, model B start-end)"); pos=0; words=[]
    for i,l in enumerate(L[:11]):
        for w in l.split(" "): words.append((i+1,w,pos,pos+len(w))); pos+=len(w)+1
    for i,w,a,b in words: print(f"  {i:2d} {w:13s}"+"".join(f" {f[a]*.02:6.2f}-{q[b-1]*.02+.02:5.2f}" for f,q in al))
    print("\nTESTS 2 and 3. line | start, end (mean of A and B) | test 2: score, rank among 1000, where A and B put it | test 3: score, rank among 1000"); pos=0
    R=[E-E.max(1,keepdims=True) for E in M]; whole=np.mean(both(M,real))
    for i,l in enumerate(L):
        C=stretches(V,len(l),1000,rng); r=both(R,l,True); c=np.array([both(R,s,True) for s in C]).mean(1); wh=[path(E,ids(l),True) for E in R]
        t2=f"{np.mean(r):7.1f} rank {1+(c>=np.mean(r)).sum():4d}  {wh[0][0][0]*.02:5.1f}/{wh[1][0][0]*.02:5.1f}"
        if i<11:
            c3=np.array([np.mean(both(M," ".join(L[:i]+[s]+L[i+1:11]))) for s in C]); a,b=pos,pos+len(l)-1; pos+=len(l)+1
            st=np.mean([f[a] for f,_ in al])*.02; en=np.mean([q[b] for _,q in al])*.02+.02; print(f"{i+1:2d} | {st:5.2f} {en:5.2f} | {t2} | gain over best other {whole-c3.max():6.1f}, over middle {whole-np.median(c3):6.1f}, rank {1+(c3>=whole).sum():4d} | {l}",flush=True)
        else: print(f"{i+1:2d} |             | {t2} | | {l}",flush=True)
    voc=[w for w in (Path(sys.argv[3])/"words.txt").read_text().split()]; print(f"\nWORDS against {len(voc)} common words. rank: mean, A, B | best others with gain over FEND's word (mean)")
    for i,w,a,b in words:
        G=[]
        pool=voc+([w] if w not in voc else [])
        for E,(f,q) in zip(M,al):
            pre=fwd(E,y[:a]) if a else None; T=len(E); lo=max(1 if a else 0,f[a]-100); hi=min(T,q[b-1]+100)
            if a==0: pre=np.concatenate([np.cumsum(E[:,0])]); 
            if b<len(y): rv=fwd(E[::-1],y[b:][::-1].copy()); suf=np.full(T+1,NEG); suf[:T]=rv[::-1]; suf=onspace(E,y[b:],suf)
            else: suf=np.concatenate([np.cumsum(E[::-1,0])[::-1],[0.]])
            G.append([slot(E,pre,suf,ids(v),lo,hi) for v in pool])
        G=np.array(G); m=G.mean(0); j=pool.index(w); o=np.argsort(-m); print(f"  {i:2d} {w:13s} {1+(m>m[j]).sum():5d} {1+(G[0]>G[0][j]).sum():5d} {1+(G[1]>G[1][j]).sum():5d} | "+" ".join(f"{pool[k]}({m[k]-m[j]:+.1f};{1+(G[0]>G[0][k]).sum()},{1+(G[1]>G[1][k]).sum()})" for k in o[:6] if k!=j),flush=True)
    print("\nREADINGS, whole text, FEND's reading minus the other (A, B, mean)")
    for a,b in [("THE TIDE OF","THE TIME OF"),("IN A DROP","IN A DRIP"),("GENERATE CLOUDS","GENERATE CROWDS"),("CLOUDS A STORM","CLOUDS THE STORM"),("CLOUDS A STORM","CLOUDS STORM"),("A MESSAGE","A MASSAGE"),("A MESSAGE","A PASSAGE"),("A MESSAGE","A SAUSAGE"),
        ("IS A MESSAGE","AS A MESSAGE"),("FRIGHTENED","ENLIGHTENED"),("DISTILLED","INSTILLED"),("DISTILLED","STILL"),("WHILE TRUTH IS","WHILE THE TRUTH IS"),("WHILE TRUTH IS","THE TRUTH IS"),("A SYNCHRONIZED SYSTEM","A SECOND SYSTEM"),("OF LOST","OF LAST"),("SEEPS","SLEEPS"),("SEEPS","STEEPS"),
        ("ALLOCATED SUCH","ALLOCATED AND SUCH"),("WILL SOON ARRIVE","SOON WILL ARRIVE"),("ANCIENT WISHES","ANCIENT WITCHES")]:
        assert real.count(a)==1,a; p=both(M,real); q=both(M,real.replace(a,b)); d=[u-v for u,v in zip(p,q)]; print(f"  {a:24s} against {b:24s} {d[0]:7.1f} {d[1]:7.1f} {np.mean(d):7.1f}  {'settled' if d[0]*d[1]>0 and abs(np.mean(d))>=3 else 'not settled'}")
def onspace(E,z,suf):
    """suf from fwd() on the reversed sound allows a blank before the space; keep only paths whose first frame is the space itself"""
    r=E[::-1]; y=z[::-1].copy(); T=len(E); out=np.full(T+1,NEG); out[:T]=fsp(r,y)[::-1]; return out
@nb.njit(cache=True)
def fsp(E,y):
    T=E.shape[0]; n=len(y); a=np.full(2*n+1,-1e18); b=a.copy(); o=np.empty(T)
    for t in range(T):
        for s in range(2*n+1):
            v=a[s]
            if s>0 and a[s-1]>v: v=a[s-1]
            if s>1 and s%2==1 and y[s//2]!=y[s//2-1] and a[s-2]>v: v=a[s-2]
            if t==0 and s<2: v=0.
            b[s]=v+E[t,y[s//2] if s%2 else 0]
        a,b=b,a; o[t]=a[2*n-1]
    return o
if __name__=="__main__": main()
