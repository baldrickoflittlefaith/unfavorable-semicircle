"""Z2: DUAL's fingerprint against every chain's list.  PYTHON -B finger.py OLDWORK"""
import sys, os, numpy as np
K=["23=2'1'","31=1'3'","12=3'2'"]
def morton(u,D=8):
    q=(np.clip(u,0,.99999)*2**D).astype(np.int64); k=np.zeros(len(u),np.int64)
    for b in range(D-1,-1,-1):
        for a in range(3): k=k*2+(q[:,a]>>b&1)
    return k
def kinds(T,l):
    a,b=T[:-l],T[l:]; r={}
    for i in range(3):
        for j in range(3): i2,j2=(i+1)%3,(j+1)%3; r["%d%d=%d'%d'"%(i+1,i2+1,j2+1,j+1)]=((a[:,i]==b[:,j2])&(a[:,i2]==b[:,j])).mean(); r["same %d%d=%d'%d'"%(i+1,i2+1,j+1,j2+1)]=((a[:,i]==b[:,j])&(a[:,i2]==b[:,j2])).mean()
    return r
if __name__=="__main__": O=sys.argv[1]
for t in ("old","new") if __name__=="__main__" else ():
    f=f"{O}/{t}-chains.npz"
    if not os.path.exists(f): continue
    z=np.load(f); print("\n"+{"old":"BLENDER 2.79b","new":"BLENDER 4.2.23"}[t],"| shared edges with the next triangle: all, then DUAL's three kinds; the kinds' share of all; with the one after; pairs in the wrong box order")
    for i,n in enumerate(z["names"]):
        V,T=z[f"V{i}"],z[f"T{i}"]; r=kinds(T,1); s=sum(r.values()); three=[r[k] for k in K]; s2=sum(kinds(T,2).values()); c=V[T].mean(1); lo,hi=V.min(0),V.max(0); side=(hi-lo).max()/.9; k=morton((c-(lo+hi)/2)/side+.5); g=np.random.default_rng(0); a,b=np.sort(g.integers(0,len(T),(2,100000)),0); w=((k[a]>k[b])+.5*(k[a]==k[b])).mean()
        ok=s>0 and sum(three)>=.9*s and min(three)>=.15*s and s2<.1*s and w<.05
        print("  %-66s %7d  %.3f | %s | %.2f | %.3f | %.3f %s"%(n,len(T),s," ".join("%.3f"%x for x in three),sum(three)/max(s,1e-9),s2,w,"<-- MARK HELD" if ok else ""))
if __name__=="__main__": print("\nDUAL (groups over 1.2 levels): 0.446 | 0.170 0.155 0.111 | 0.98 | 0.025 (chance alone) | 0.026")
