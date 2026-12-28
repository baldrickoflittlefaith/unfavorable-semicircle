"""triples.py again without its fault: one alphabet, the mean of each field taken off.  Then the letters of every numbered series."""
import sys; sys.path.insert(0,"analysis/mnat-round3"); from triples import *; from seqs import seqs
c0=lambda F:np.array([np.where(np.abs(f)>0,f-f[np.abs(f)>0].mean() if (np.abs(f)>0).any() else f,0) for f in F]); c=lambda F:np.array([f/np.sqrt((np.abs(f)**2)[np.abs(f)>0].mean()) if np.abs(f).max()>1e-6 else f*0 for f in c0(F)])
for k,v in seqs().items(): search(c([np.where(v>=0,e((v+.5)/36),0)]),k+" letters",["letter"])
z=np.load("analysis/layout/tab.npz"); s=z["season"]; ang=lambda v,ok:np.where(ok,e(v),0); AL="0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
T=ang((z["num"]+.5)/1e6,z["num"]>=0); ok=z["depth"]>12; X=ang((z["dx"]+.5)/50,ok); Y=ang((z["dy"]+.5)/50,ok); w=np.array([AL.find(x) if len(x)==1 else -1 for x in z["ch"]]); L=ang((w+.5)/36,w>=0)
for k in range(1,18):
    i=np.flatnonzero(s==k)
    if len(i)>200: search(c(np.array([T,X,Y,L])[:,i]),f"season {k}, held {int((w[i]>=0).sum())} letters of {len(set(w[i][w[i]>=0]))} kinds",["title","column","row","letter"])
