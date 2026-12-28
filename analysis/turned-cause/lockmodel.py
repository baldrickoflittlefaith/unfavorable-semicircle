"""LOCK, half B and models made here   -> lockmodel.txt"""
import sys; sys.path[:0]=["analysis/turned-cause"]
from lib import *
V=video("lock"); gone=~np.isfinite(V[...,0])
def rel(a): return [np.where(surround(a[...,i])>8,np.log((np.maximum(a[...,i],0)+4)/(surround(a[...,i])+4)),np.nan) for i in range(3)],[surround(a[...,i]) for i in range(3)]
def pool(z,s,t,f):
    U=[];W=[];O=[]
    for i in range(3): c=np.rot90(z[i],t); m=f(s[i],np.rot90(s[i],t))&np.isfinite(z[i]*c); u,w=z[i][m],c[m]; U.append(u-u.mean()); W.append(w-w.mean()); O.append(L[m])
    U,W,O=map(np.concatenate,(U,W,O)); g=np.bincount(O,U*W); d=np.sqrt((U*U).sum()*(W*W).sum()); return (U*W).sum()/d,np.sqrt((g*g).sum())/d,len(U)
z,s=rel(V)
for nm,h in(("A (seen)",HALF),("B",~HALF)):
    q=pool(z,s,1,lambda a,b:h); r=pool(z,s,2,lambda a,b:h); cl=[pool(z,s,1,lambda a,b:h&((a>40)==i)&((b>40)==j)) for i in(0,1) for j in(0,1)]; print(nm,"relative grain: quarter %.3f+-%.3f (%d)"%q,"half %.3f+-%.3f (%d)"%r,"| own dark/bright x turned dark/bright",*["%.3f+-%.3f (%d)"%c for c in cl],"| off the common value, errors",*["%.1f"%((c[0]-q[0])/c[1]) for c in cl])
g=[less(V[...,i]) for i in range(3)]; print("own channels alike in one pixel: R-G %.3f G-B %.3f R-B %.3f"%(cor(g[0],g[1]),cor(g[1],g[2]),cor(g[0],g[2])),"| after the turn, other channels, mean %.3f, same channel %.3f"%(np.mean([cor(g[i],np.rot90(g[j])) for i in range(3) for j in range(3) if i!=j]),np.mean([cor(g[i],np.rot90(g[i])) for i in range(3)])))
def leak(a):
    "slope of dark pixels on the turned one, surroundings of both allowed for; turn 1"
    Q=[];Y=[]
    for i in range(3): b=a[...,i]; S=surround(b); C,D_=np.rot90(b),np.rot90(S); m=np.isfinite(b*C)&(S<8)&(D_>60); Q.append(np.stack([np.ones(m.sum()),S[m],C[m]],1)); Y.append(b[m])
    Q,Y=np.concatenate(Q),np.concatenate(Y); k=np.linalg.lstsq(Q,Y,rcond=None)[0]; r=Y-Q@k; return k[2],(np.linalg.inv(Q.T@Q)*r.var())[2,2]**.5
rg=lambda a:(lambda u:cor(u,np.rot90(u)))(less(a[...,0]-a[...,1])); print("LOCK: red minus green %.3f, leak into the dark %.4f+-%.4f"%((rg(V),)+leak(V)))
B0=np.roll(copy2022(),20,1); rng=np.random.default_rng(8); keep=rng.random((N,N,1))<.38; print("base, LOCK moved 20 columns: red minus green %.3f, leak %.4f+-%.4f"%((rg(B0),)+leak(B0)))
def light(a): return np.stack([G(a[...,i],3) for i in range(3)],-1)+1
def way(nm,w):
    if nm.startswith("average"): m=(1-w)*B0+w*np.rot90(B0); r=B0
    else: S=light(B0); t=B0/S; m=((1-w)*t+w*np.rot90(t))*S
    a=np.where(keep,m,B0) if nm.endswith("38%") else m; a=np.clip(a,0,255).round(); a[gone]=np.nan; return a
for nm in("average","average on 38%","texture before the brightness","texture before the brightness on 38%"):
    lo,hi=0.,.5
    for _ in range(12): m=(lo+hi)/2; lo,hi=(m,hi) if rg(way(nm,m))<.079 else (lo,m)
    a=way(nm,lo); l=leak(a); v=leak(V); z,s=rel(a); q=pool(z,s,1,lambda a,b:a>-1); cl=[pool(z,s,1,lambda a,b:((a>40)==i)&((b>40)==j)) for i in(0,1) for j in(0,1)]; print("made: %-38s share %.3f red minus green %.3f"%(nm,lo,rg(a)),"leak %.4f+-%.4f, %.1f errors from LOCK"%(l+(abs(l[0]-v[0])/np.hypot(l[1],v[1]),)),"relative grain %.3f+-%.3f (%d)"%q,"classes",*["%.3f"%c[0] for c in cl])
