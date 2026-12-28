"""STRAND's lower half: are the likenesses at 49 and 27 pixels more than luck, and are they rows?   $P $R/t2_strand2.py > $R/t2_strand2.txt"""
import sys; sys.argv=["t2_orders.py","none"]; exec(open("analysis/rerun-shapes/t2_orders.py").read().split('if __name__=="__main__":')[0])
a=np.load("analysis/shared-sources/set.npz")["STRAND"].astype(float)[249:].reshape(-1,3); rng=np.random.default_rng(3)
def z(x): y=white(x); return np.array([0]*9+[float((y[:-w]*y[w:]).sum()/(len(y)-w)**.5) for w in range(9,1600)])
v=z(a); print(len(a),"pixels; share of black pixels %.3f"%(a.max(1)<16).mean()); print("around 27:",{w:round(float(v[w]),1) for w in(25,26,27,28,29,54,81,108)}); print("around 49:",{w:round(float(v[w]),1) for w in(47,48,49,50,51,98,147,196)}); print("22, 76 (difference and sum):",round(float(v[22]),1),round(float(v[76]),1))
for L in(27,101):
    m=[]
    for _ in range(100): n=len(a)//L; m.append(z(a[:n*L].reshape(n,L,3)[rng.permutation(n)].reshape(-1,3)).max())
    print(f"100 copies in shuffled pieces of {L}: best width middle {np.median(m):.1f}, 95% {np.quantile(m,.95):.1f}, highest {max(m):.1f}",flush=True)
b=a.copy(); lit=a.max(1)>=16; r=[]
for _ in range(100): c=b.copy(); c[lit]=a[lit][rng.permutation(lit.sum())]; x=z(c); r.append((x[49],x[27],x.max()))
r=np.array(r); print("100 copies, places of the lit pixels kept, their colours shuffled: at 49 middle %.1f highest %.1f; at 27 %.1f, %.1f; best width highest %.1f"%(np.median(r[:,0]),r[:,0].max(),np.median(r[:,1]),r[:,1].max(),r[:,2].max()))
y=white(a)
for w in(1128,847,49,27):
    p=(y[:-w]*y[w:]).sum(1) if y.ndim>1 else y[:-w]*y[w:]; c=np.array([p[i:i+1500].sum() for i in range(0,len(p),1500)]); o=np.argsort(-c)[:4]; print(f"{w}: sum {c.sum():.0f}; clips above zero {(c>0).sum()} of {len(c)}; the four largest clips (counted from the start of the lower half)",[(int(i),round(float(c[i]/c.sum()),2)) for i in o])
