#!/usr/bin/env python3
"""Is the order of the sounds random? python3 -I 4_order_tests.py VALUES.csv WIDTH
Monte-Carlo p-values from 2000 shuffles, over a family of tests; the last line corrects for having taken the best of all."""
import sys,csv,numpy as np
W=int(sys.argv[2]);rows=list(csv.DictReader(open(sys.argv[1])))
s=np.full(W*W,-1);c=np.full(W*W,-1); pal={}
for r in rows:
    i=int(r["number"]); s[i]=ord(r["sound"])-65; c[i]=pal.setdefault(r["colour_class"],len(pal))
rng=np.random.default_rng(1);ok=s>=0;K=s.max()+1;C=c.max()+1
letter="eeeeqcusnnuscesq-es"; lid={x:i for i,x in enumerate(sorted(set(letter)))}
let=np.array([lid[x] for x in letter]);
yy,xx=np.divmod(np.arange(W*W),W)
def chi(a,b,A,B):
    t=np.bincount(a*B+b,minlength=A*B).reshape(A,B).astype(float);e=t.sum(1)[:,None]*t.sum(0)/t.sum();return ((t-e)**2/np.maximum(e,1e-9)).sum()
def stats(s):
    o={}
    for name,v,k in(("sound",s,K),("letter",np.where(s>=0,let[s],-1),len(lid))):
        for lag in list(range(1,9))+[W-1,W,W+1,2*W,19,16,32,64]:
            a,b=v[:-lag],v[lag:];m=(a>=0)&(b>=0);o[f"{name} same at lag {lag}"]=abs((a[m]==b[m]).mean()-0)-0
            o[f"{name} pairs at lag {lag}"]=chi(a[m],b[m],k,k)
        m=v>=0
        for nm,f in(("row",yy),("col",xx),("row^col",yy^xx),("row&col",yy&xx),("row+col mod W",(yy+xx)%W),("row-col mod W",(yy-xx)%W),("row*col mod W",yy*xx%W),("ring",np.minimum(np.minimum(yy,xx),W-1-np.maximum(yy,xx)))):
            o[f"{name} vs {nm}"]=chi(v[m],f[m],k,W)
        for md in(2,3,5,7,8,16,19): o[f"{name} vs number mod {md}"]=chi(v[m],np.arange(W*W)[m]%md,k,md)
        o[f"{name} vs colour"]=chi(v[m],c[m],k,C)
        g=v.reshape(W,W)
        for nm,h in(("mirror",g[:,::-1]),("flip",g[::-1]),("transpose",g.T),("rotate180",g[::-1,::-1]),("rotate90",np.rot90(g)),("antitranspose",np.rot90(g,2).T)):
            q=(g>=0)&(h>=0);o[f"{name} symmetry {nm}"]=(g[q]==h[q]).mean()
    return o
base=stats(s);names=list(base);real=np.array([base[k] for k in names]);N=int(sys.argv[3]) if len(sys.argv)>3 else 2000
sim=np.empty((N,len(names)))
for t in range(N):
    q=s.copy();q[ok]=rng.permutation(s[ok]);z=stats(q);sim[t]=[z[k] for k in names]
def p2(x): 
    hi=(sim>=x).mean(0);lo=(sim<=x).mean(0);return np.minimum(1,2*np.minimum(hi,lo)+1/N)
p=p2(real);mn=np.array([p2(sim[t]).min() for t in range(300)])
print(len(names),"tests; ten smallest p:")
for i in np.argsort(p)[:10]: print("  %.4f  %s = %.4g (shuffles %.4g)"%(p[i],names[i],real[i],sim[:,i].mean()))
print("chance that a random order gives a smallest p this small: %.2f"%(mn<=p.min()).mean())
