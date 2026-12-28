"""Picture for test 1: the best place of a piece of POINT in DUAL, and in a known case.   PY -B analysis/mnat-round15/figure.py  -> point-in-dual.png"""
import sys; sys.path.insert(0,"analysis/mnat-round15"); from solids import *; import solids as Q; import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
plt.rcParams.update({"axes.facecolor":"#0c0c0c","savefig.facecolor":"#0c0c0c","legend.facecolor":"#0c0c0c","text.color":"#eee","axes.labelcolor":"#ddd","axes.edgecolor":"#555"})
S,U=load(); As=pieces(even(S["POINT"])); old=Q.score; log=[]
def rec(A,M,t,P,tree): v=old(A,M,t,P,tree); log.append((v,A,M,t,P)); return v
Q.score=rec; X,z=known(S["POINT"],U,8,5.,113.); rows=[]
for name,P in(("DUAL",S["DUAL"]),("Known case: contains half of POINT",X)):
    best=None
    for A in As[:8]:
        log.clear(); fine(A,Shape(P),coarse(A,Shape(P),SZ,ST)); b=max(log,key=lambda q:q[0]); best=b if best is None or b[0]>best[0] else best
    rows.append((name,best))
f,ax=plt.subplots(2,4,figsize=(13,6.8),facecolor="#0c0c0c")
for r,(name,(v,A,M,t,P)) in enumerate(rows):
    B=(P-t)@np.linalg.inv(M).T; b=B[(B**2).sum(1)<50**2]; a=A.P; ax[r,0].set_ylabel(name,fontsize=11)
    for c,h in enumerate((-20,-5,10,25)):
        x=ax[r,c]; q=np.abs(b[:,2]-h)<2.5; p=np.abs(a[:,2]-h)<2.5; x.scatter(b[q,0],b[q,1],s=9,c="#4a90e2",lw=0,label="the other shape"); x.scatter(a[p,0],a[p,1],s=5,c="#e07b1a",lw=0,label="piece of POINT"); x.set_aspect("equal"); x.set_xlim(-52,52); x.set_ylim(-52,52); x.set_xticks([]); x.set_yticks([]); x.set_title(f"slice at {h:+d}"+(f"; agreement {v:.2f}" if c==0 else ""),fontsize=10)
ax[0,3].legend(fontsize=9,loc="lower right",markerscale=2); f.tight_layout(); f.savefig("analysis/mnat-round15/point-in-dual.png",dpi=110); print([(n,round(b[0],3)) for n,b in rows])
