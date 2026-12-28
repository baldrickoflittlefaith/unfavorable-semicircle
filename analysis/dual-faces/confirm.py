"""U1 to U5.  PYTHON -B confirm.py WORK OLDWORK"""
import sys, os, numpy as np; from place import groups, BOX; from swing import q as Q; from finger import morton
W,O=sys.argv[1:3]; np.set_printoptions(precision=3,suppress=True,linewidth=230); Y=np.array([.299,.587,.114]); f=np.array(BOX["dual"][2])
def swing(T,r): x,ok=Q(T,r); m=x[ok].mean(); z=np.where(ok,x-m,0); return m,np.array([(z[k:]*z[:len(z)-k]).sum()/max((ok[k:]&ok[:len(ok)-k]).sum(),1) for k in range(1,11)])
def held(T,r):
    y=T@Y; y=y-y.mean(1,keepdims=True); s=np.sqrt((y**2).sum(1)); y=y/np.maximum(s,1e-9)[:,None]; ok=s>r; o=[]
    for n in range(1,7): w=ok[:-n]&ok[n:]; c=y[:-n][w].T@y[n:][w]/w.sum(); o+=[c[1,1],c[0,0]-c[2,2],c[0,2]-c[2,0]]
    return np.array(o)
like=lambda a,b:float(a@b/np.sqrt((a@a)*(b@b))); D=groups(W,"dual"); m0,s0=swing(D,.3); h0=held(D,.3); h1,h2=held(D[:98560],.3),held(D[98560:],.3); print("DUAL: mean q %.3f, swing"%m0,s0,"\n   the 18 held-out numbers",h0,"\n   likeness of its two halves %.3f"%like(h1,h2)); L=held(np.load(W+"/dual-loose.npy"),.3); print("   loose points after the video: likeness %.2f"%like(h0,L)); res=[]
for t in ("old","new"):
    p=f"{O}/{t}-unsub.npz"
    if not os.path.exists(p): continue
    z=np.load(p); print({"old":"2.79b","new":"4.2.23"}[t])
    for i,n in enumerate(z["names"]):
        V,T=z[f"V{i}"]*100,z[f"T{i}"]; X=(V*f)[T].astype(float); m,s=swing(X,.05); h=held(X,.05); a=(s@s0)/(s@s); off=np.abs(a*s-s0)/np.abs(s0).clip(.01); lo,hi=V.min(0),V.max(0); k=morton((V[T].mean(1)-(lo+hi)/2)/((hi-lo).max()/.9)+.5); g=np.random.default_rng(0); u,v=np.sort(g.integers(0,len(T),(2,200000)),0); w=((k[u]>k[v])+.5*(k[u]==k[v])).mean(); d=((X-np.roll(X,-1,1))**2).sum(2).mean(0)
        print("  %-28s %7d triangles | q %.3f | swing likeness %.3f, off by at most %.0f%% at n = 1 to 4 | HELD-OUT likeness %.3f (halves %.2f %.2f) | wrong pairs %.3f | mean squared sides"%(n,len(T),m,like(s,s0),100*off[:4].max(),like(h,h0),like(h,h1),like(h,h2),w),d.round(2),s[:6])
