"""hull_second.py HULL.mp4 OUT.npy VOCAB.pkl EN.tsv : the second, louder piece of HULL (from 16.0 s). Marks: CHECKS.txt, 2g. Method after mnat (src/verify/hull_ue4.rs, MIT licence, Copyright (c) 2026 MaheshNat)."""
import sys, numpy as np
A = sys.argv[:]; sys.argv = [A[0], A[2], A[1]]; exec(open("analysis/mnat-round2/methods/hull_read.py").read().rsplit("main()", 1)[0])
x, r = load(A[1]); T0 = 5480.85 / 44100; i0 = int((16.0 - T0) * RATE); total = int((len(x) / r - 16.0) * RATE) - 40; print("bytes", total, "highest and lowest", x[16 * r:].max().round(3), x[16 * r:].min().round(3))
def grid(d, a, m): return at(x, (T0 + (i0 + a + d + np.arange(m * OS) / OS) / RATE) * r) * 128 + 128
def solve3(z, g, c, it=300, pull=.02):
    """height = c + g * byte"""
    m = len(z) // OS; b = np.clip((z[::OS] - c) / g, 0, 255); y = b.copy(); t = 1.
    def mod(b): s = np.zeros(n); s[:m * OS:OS] = g * b + c - 128; return F(s)[:m * OS] + 128
    for _ in range(it):
        e = err(mod(y) - z, z); G = g * F(np.r_[e, np.zeros(n - len(e))])[:m * OS:OS]; nw = np.clip(y - (G + pull) / (1.1 * OS * g * g), 0, 255); t2 = .5 * (1 + np.sqrt(1 + 4 * t * t)); y = nw + (t - 1) / t2 * (nw - b); b = nw; t = t2
    return b, float(np.sqrt((err(mod(b) - z, z) ** 2).mean()))

import pickle,collections,re
def main2():
    m=3000;best=sorted((solve3(grid(d,2000,m),g,128-128*g,100)[1]/g,round(d,2),g) for d in np.arange(0,1,.05) for g in (2.7,2.8,2.9,3.0));print("start, strength",best[:5]);_,d,g=best[0]
    b,e=solve3(grid(d,0,total),g,128-128*g,500);print("misfit in bytes %.2f"%(e/g));np.save(A[2],b)
    W=collections.defaultdict(set)
    add=lambda w:W[len(w)].add(w) if all(83<ord(c)<125 for c in w) else None
    for x in pickle.load(open(A[3],"rb"))[1]:
        for q in re.findall(r"[a-z]{5,}",x):add(q)
    for l in open(A[4]):
        w=l.split("\t")[0];add(w);add(w[1:])
    for h in (0,1):
        v=b[::-1] if h else b;i=0;k=0;tot=0
        while i<len(v):
            j=i
            while j<len(v) and 83.5<v[j]<124:j+=1
            L=j-i
            if L>=6 and L in W:
                tot+=1;c=list(W[L]);M_=np.array([list(w.encode()) for w in c],float);D=v[i:j]-M_;alt=np.where(np.arange(L)%2,-1.,1.);D=D-np.clip((D@alt)/L,-1.5,1.5)[:,None]*alt;e=np.sqrt((D**2).mean(1));o=np.argsort(e)[:3]
                if e[o[0]]<1.5 and e[o[0]]<.5*e[o[1]]:
                    k+=1
                    if not h:print("%6d %6.2f s  %-16s %.2f   next %s %.2f"%(i,16+i/RATE,c[o[0]],e[o[0]],c[o[1]],e[o[1]]))
            i=max(j,i+1)
        print("backwards" if h else "forwards","runs",tot,"words that pass",k)
main2()
