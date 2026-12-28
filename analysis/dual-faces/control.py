"""D1's control: our layered solid through Remesh and Triangulate, first pass, sent as DUAL was.  nice PYTHON -B control.py WORK OLDWORK DEPTH [blocks N]"""
import sys, numpy as np; from decode import rgb; from ourvideo import send; from place import groups, BOX
W,O,D=sys.argv[1],sys.argv[2],int(sys.argv[3]); c,a,f=BOX["dual"]; c,f=np.array(c),np.array(f)
cut=lambda n:np.concatenate([np.arange(t,t+1000) for t in np.linspace(0,n-1000,20).astype(int)])
z=np.load(f"{O}/old-remesh-{D}-SMOOTH.npz"); F=z["F"]; n=len(F); i=cut(n)
T=z["T"][i] if "T" in z else F[i][:,[1,3,0]]                             # Triangulate's first pass: corners 2 4 1 (seen in tri.py); checked below
if "T" in z: print("first pass: triangle k lies in square k for %d of %d"%(sum(set(t)<=set(q) for t,q in zip(z["T"][:n].tolist(),F.tolist())),n))
V=z["V"]; X=V[T]*100*f+c; print("depth",D,n,"faces, sides (levels)",np.sqrt(((X-np.roll(X,-1,1))**2).sum(2).mean(0)).round(2)); np.save(f"{W}/dual-true{D}.npy",X)
q,kb=send(f"{W}/ctl{D}.webm",np.repeat(X.reshape(-1,3),2,0),13.4); P=rgb(q).reshape(-1,2,3).mean(1).reshape(-1,3,3); np.save(f"{W}/dual-ctl{D}.npy",P); print("%.0f kbit/s; miss of single points %.2f, of middles %.2f levels (rms); mean squared sides"%(kb,np.sqrt(((P-X)**2).sum(2).mean()),np.sqrt(((P-X).mean(1)**2).sum(1).mean())),((P-np.roll(P,-1,1))**2).sum(2).mean(0).round(2),"true",((X-np.roll(X,-1,1))**2).sum(2).mean(0).round(2))
g=groups(W,"dual"); g=g[cut(len(g))]; np.save(f"{W}/dual-cut.npy",g); print("DUAL, same cut: mean squared sides",((g-np.roll(g,-1,1))**2).sum(2).mean(0).round(2))
