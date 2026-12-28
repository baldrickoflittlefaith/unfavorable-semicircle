import sys; sys.path.insert(0,"analysis/point-order")
from faces import *
for n,t0,cell in (("locus-piece",253950,4.94),("dual",585900,1.)):
    Q=load(n)@frame(n).T; c,s=CUBE[n]; V=orient((Q-(np.array(c)-s/2))/s,*WAY[n])-.5; T=V[t0:]*s; R=V[:t0]*s; near=np.abs(T).argmin(1); d=T[np.arange(len(T)),near]
    print(n,"tail",len(T),"| offset from the nearest middle plane, levels: 1,10,50,90,99 percent",np.quantile(d,[.01,.1,.5,.9,.99]).round(2),"| within 1: %.3f, 2: %.3f; rest %.3f, %.3f"%tuple([(np.abs(X).min(1)<w).mean() for X in (T,R) for w in (1,2)]))
    B=np.linspace(0,len(T),25).astype(int); print("   plane by time (share of points nearest plane 0/1/2, in 24 steps):",[ "%d%d%d"%tuple((np.bincount(near[a:b],minlength=3)/(b-a)*9.99).astype(int)) for a,b in zip(B[:-1],B[1:])])
    for a in range(3): print("   plane",a,"body within 2 levels of it: %d points, tail %d"%((np.abs(R[:,a])<2).sum(),(near==a).sum()))
    # smaller boxes: runs of one box at level 1 and 2; is the run's last part near its own middle planes?
    k=morton(V+.5,1); st=np.r_[0,np.cumsum([ (k[:t0]==o).sum() for o in range(8)])]
    for o in range(8):
        a,b=st[o],st[o+1]; bits=np.array([o>>2&1,o>>1&1,o&1]); X=(V[a:b]*s-(bits-.5)*s/2); own=(k[a:b]==o); X=X[own]; k2=(X>0)@[4,2,1]; m=np.array([np.bincount(k2[i:i+20],minlength=8).argmax() for i in range(0,len(k2)-19,20)])
        top=m.max(); i=np.nonzero(m==top)[0]; j=i[0]+(np.nonzero(m[i[0]:]!=top)[0][0] if (m[i[0]:]!=top).any() else len(m)-i[0]); y=X[j*20:]; z=X[:j*20]; print("   box %d: %6d points, order of its boxes %s | own tail %5d, within 2 levels of its planes %.3f; body %.3f"%(o,len(X),"".join(str(m[q]) for q in range(len(m)) if q==0 or m[q]!=m[q-1])[:40],len(y),(np.abs(y).min(1)<2).mean() if len(y) else np.nan,(np.abs(z).min(1)<2).mean()))
