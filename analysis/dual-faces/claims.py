"""Step 3: lists made by the old Blender against 4.2.23's, CULLET and STEM.  PYTHON -B claims.py OLDWORK CAGES.json     (CAGES: analysis/cullet-blender/cages.py)"""
import sys, json, glob, os, numpy as np; O,CJ=sys.argv[1:3]; np.set_printoptions(precision=3,suppress=True)
print("3b. SAME INPUT, OLD AGAINST 4.2.23")
for f in sorted(q for q in glob.glob(O+"/old-*.npz") if not q.endswith(("chains.npz","unsub.npz"))):
    a,b=np.load(f),np.load(f.replace("old-","new-")); n=os.path.basename(f)[4:-4]; F,G=a["F"],b["F"]; same=F.shape==G.shape
    print("  %-22s faces %7d %7d | corners listed the same %s | places apart at most %.1e%s"%(n,len(F),len(G),"%d of %d"%((F==G).sum(),F.size) if same else "-",np.abs(a["V"]-b["V"]).max() if a["V"].shape==b["V"].shape else np.nan," | triangles the same %d of %d"%((a["T"]==b["T"]).all(1).sum(),len(a["T"])) if "T" in a else ""),end="")
    if same and not (F==G).all():
        s=lambda Z:np.array([sorted(q) for q in Z.tolist()]); print(" | same corners, any start: %d faces"%(s(F)==s(G)).all(1).sum(),end="")
        # by places, not names
        A,B=a["V"][F].mean(1),b["V"][G].mean(1); A2,B2=np.round(A,4),np.round(B,4); print(" | middles at the same place of the list %d; same set of middles %s"%((np.abs(A-B).max(1)<1e-3).sum(),np.allclose(A2[np.lexsort(A2.T)],B2[np.lexsort(B2.T)],atol=1e-3)),end="")
    print()
def turnfit(B,A):
    """share of the spread of A explained by B after one turn (mirror allowed), one shift, one scale; and rms miss"""
    b,a=B-B.mean(0),A-A.mean(0); u,s,v=np.linalg.svd(b.T@a); k=s.sum()/(b**2).sum(); r=a-b@(u@v)*k; return 1-(r**2).sum()/(a**2).sum(),np.sqrt((r**2).sum(1).mean())
print("3a. CULLET, part 29 (a cube subdivided three times, 384 faces): its own colours against each list, all four corners in order, an own scale for each direction")
C=np.fromfile("viewer/composites/one-offs/cullet.rgb",np.uint8).reshape(-1,3).astype(float); J=json.load(open(CJ)); at=0
for i,(p,c,w) in enumerate(J):
    if p==29: break
    at+=16*len(c)
D={}
for t in ("old","new"):
    z=np.load(f"{O}/{t}-subsurf-cube-3.npz"); D[t]=z["V"][z["F"]]
best={}
N=len(C)//6; A4=C[:6*N].reshape(-1,6,3)[:,[0,1,2,4]].reshape(-1,3)               # every start in CULLET is tried, not only the place expected
for t,B in D.items():
    Q=np.linalg.qr(np.c_[B.reshape(-1,3),np.ones(1536)])[0]; e=np.full(N-383,-9.)
    for s in range(N-383): X=A4[4*s:4*s+1536]; v=((X-X.mean(0))**2).sum(); e[s]=1-((X**2).sum()-((Q.T@X)**2).sum())/max(v,1.)
    s=int(e.argmax()); X=A4[4*s:4*s+1536]; best[t]=(e[s],s,float(np.sqrt(((X-Q@(Q.T@X))**2).sum(1).mean()))); f=np.sort(np.delete(e,np.arange(max(0,s-384),min(len(e),s+384))))[-1]
    print("  %s: best of %d starts: explained %.4f, miss %.2f levels, at face %d (expected %d); best elsewhere %.4f"%(t,len(e),best[t][0],best[t][2],s,at,f))
s=best["old"][1]; X=np.stack([C[6*s:6*s+6*384].reshape(-1,6,3)[:,j] for j in (0,1,2,4)],1); r=np.random.default_rng(0)
for nm,B in (("old, corners one step round",np.roll(D["old"],1,1)),("old, blocks of 16 shuffled",D["old"].reshape(24,16,4,3)[r.permutation(24)].reshape(384,4,3)),("old, faces slid by one",np.roll(D["old"],1,0))): Q=np.c_[B.reshape(-1,3),np.ones(1536)]; Y=X.reshape(-1,3); e=Y-Q@np.linalg.lstsq(Q,Y,rcond=None)[0]; print("  rival, %s: explained %.4f, miss %.2f"%(nm,1-(e**2).sum()/((Y-Y.mean(0))**2).sum(),np.sqrt((e**2).sum(1).mean())))
print("3a. STEM's discs: the square subdivided five times, 1,024 faces in the program's own order; three rounds averaged")
sys.path.insert(0,"analysis/stem-blender"); from data import rounds; M=np.nanmean(rounds().mean(2)[:3],0); L=[7,11226,13402,15578,16986,19162,21338,23514]
for t in ("old","new"):
    z=np.load(f"{O}/{t}-subsurf-square-5.npz"); B=z["V"][z["F"]].mean(1)
    for k,a in zip("ABDEF",(11226,13402,16986,19162,23514)):
        R=max((turnfit(B,M[q:q+1024])+(q,) for q in range(a-60,a+300)),key=lambda x:x[0]); print("  %s, disc %s: explained %.4f, miss %.3f levels, start %d"%(t,k,*R))
print("3a. Inside one coarse face: 64 small faces, 256 corners by name, CULLET's list (from analysis/cullet-shape/rings.txt, as in cullet-blender/inside.py)")
def net(S,x,y): c=[(4,0),(8,4),(4,8),(0,4)]; m,n=c[S],c[S-1]; return (4+x*(m[0]-4)//4+y*(n[0]-4)//4,4+x*(m[1]-4)//4+y*(n[1]-4)//4)
cul=[[net(S,x+a,y+b) for a,b in ((0,0),(0,1),(1,1),(1,0))] for S in range(4) for y in range(4) for x in range(4)]
def name(F): r={}; return [r.setdefault(x,len(r)) for f in F for x in f]
for t in ("old","new"): F=np.load(f"{O}/{t}-subsurf-cube-3.npz")["F"].tolist(); a=name(cul); print("  %s: corners in place in each of the 6 coarse faces of a cube, of 256:"%t,[sum(x==y for x,y in zip(name(F[64*k:64*k+64]),a)) for k in range(6)])
