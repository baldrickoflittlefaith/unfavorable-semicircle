"""STEM's groups 25,727 to 29,054 against the thickened half of a subdivided cube; rivals and controls.   nice PYTHON -B analysis/stem-ball/test.py WORK > analysis/stem-ball/test.txt"""
import sys; sys.path[:0]=["analysis/stem-ball","analysis/stem-blender"]; from joins import *; from data import *; from lag import mend
W=sys.argv[1]; rng=np.random.default_rng(5); Z=np.load(W+"/lists.npz"); c=corners(groups()); rounds3=lambda a,n: align([c[k*R+a:k*R+a+n] for k in range(3)])
def miss(D,m): f,d=turn(D,m); return float(np.sqrt(((f(m)-D)**2).sum(1).mean()))
noise=lambda X: float(np.sqrt(X.mean(2).var(0,ddof=1).sum(1).mean()/len(X)))
X=rounds3(25727,3328); np.save(W+"/ball8.npy",X); M=X.mean((0,2)); MM=mend(X).mean((0,2)); s=noise(X); sp=lambda D: float(np.sqrt(((D-D.mean(0))**2).sum(1).mean())); L={k:Z[k].mean(1) for k in Z.files}
print(f"noise of the average {s:.3f} levels, spread {sp(M):.2f}"); H=sorted((miss(MM,L[k]),miss(M,L[k]),k) for k in L if k[0]=="H"); print("H, by thickness (miss after mending the shortfall, as recorded):",[(k[2:],round(a,3),round(b,3)) for a,b,k in sorted(H,key=lambda x:x[2])][::2])
b=min(H,key=lambda x:x[1]); best=b[2]; m=L[best]; print(f"best {best}: miss {b[1]:.3f} = {b[1]/s:.2f} x noise as recorded, {miss(MM,m):.3f} = {miss(MM,m)/s:.2f} x after mending; explained {1-(b[1]/sp(M))**2:.3f}"); f,d=turn(M,m); print(f"one unit (half the cube's side) = {d['k']:.3f} levels; mirrored {bool(d['mirror'])}")
rv={}
for k in L:
    if "|" in k: n=k.split("|")[0]; rv[n]=min(rv.get(n,99),miss(M,L[k]))
u=m.reshape(8,416,3); rv["units in the order 0 1 2 3 4 5 6 7 of single steps (0 1 1 1 2 2 2 3)"]=miss(M,u[[0,1,2,4,3,5,6,7]].reshape(-1,3)); q=m.reshape(-1,64,3)
rv["inside each 16, 2 x 2 nets"]=miss(M,m.reshape(-1,16,3)[:,[0,1,4,5,2,3,6,7,8,9,12,13,10,11,14,15]].reshape(-1,3)); rv["inside each 16, rows as columns"]=miss(M,m.reshape(-1,4,4,3).transpose(0,2,1,3).reshape(-1,3)); rv["blocks of 16 shuffled inside a unit"]=min(miss(M,u.reshape(8,26,16,3)[:,rng.permutation(26)].reshape(-1,3)) for _ in range(20)); rv["all faces shuffled"]=min(miss(M,rng.permutation(m)) for _ in range(20))
print("rivals (times the miss of H):"); [print(f"   {k}: {v:.2f} ({v/b[1]:.2f} x)") for k,v in rv.items()]; print("   list slid:",{j:round(miss(M,np.roll(m,j,0)),2) for j in (-416,-208,-32,-16,-4,-2,-1,1,2,4,16,32,208,416)})
tr=np.arange(3328)<1664; o=[]
for A,Bk in ((tr,~tr),(~tr,tr)):
    k=min((k for k in L if k[0]=="H"),key=lambda k: miss(M[A],L[k][A])); f,_=turn(M[A],L[k][A]); e=np.sqrt(((f(L[k][Bk])-M[Bk])**2).sum(1).mean()); o.append((k,round(float(e),3),round(float(1-e**2/((M[Bk]-M[A].mean(0))**2).sum(1).mean()),3)))
print("thickness and turn from one half of the list, tested on the other (thickness, miss, explained):",o)
f,_=turn(M,m); e=((f(m)-M)**2).sum(1); print("miss by unit:",np.sqrt(e.reshape(8,416).mean(1)).round(2).tolist()); print("noise by unit:",[round(float(np.sqrt(X.mean(2).var(0,ddof=1).sum(1)[416*i:416*i+416].mean()/3)),2) for i in range(8)])
# rims
r=np.r_[384:416]; U=np.array([1,2,4]); D=M.reshape(8,416,3)[U][:,r].mean(0); G=f(m).reshape(8,416,3)[1][r]; C2=((D[:,None]-G[None])**2).sum(2); v=lambda o: float(np.sqrt(C2[np.arange(32),o].mean())); from scipy.optimize import linear_sum_assignment as lsa
ring=np.argsort(np.arctan2(*(((G-G.mean(0))@np.linalg.svd(G-G.mean(0))[2].T)[:,:2].T))); I=v(np.arange(32)); print(f"rim of units 2, 3, 5: modifier's own order {I:.3f}, free one-to-one {v(lsa(C2)[1]):.3f}, round the ring from any place {min(v(np.roll(ring[::z],k)) for z in (1,-1) for k in range(32)):.3f}, 100,000 random orders: best {min(v(rng.permutation(32)) for _ in range(100000)):.3f}")
h=[]
for p in (53,67,97,131,257):
    for a in range(p):
        for z in (1,-1): o_=np.argsort((a+z*5*np.arange(32))%p); h.append((v(o_),p,a,z)); 
print("   editor's rule 5 mod table size, best of all starts, numbered as in the edge list:",tuple(round(x,3) for x in min(h)))
# corners: which corner is first and which way round, first and second side
F4=f(Z[best].reshape(-1,3)).reshape(-1,4,3); P=X.mean(0); W8=[[(a+z*j)%4 for j in range(4)] for z in (1,-1) for a in range(4)]
for n,i in (("first side of the first unit",np.r_[0:192]),("second side",np.r_[192:384]),("all",np.arange(3328))): t=sorted((float(np.sqrt(((P[i]-F4[i][:,w])**2).sum(2).mean())),w) for w in W8); print("corners,",n,":",[(round(x,3),[j+1 for j in w]) for x,w in t[:3]])
# controls
T=np.linalg.qr(rng.normal(size=(3,3)))[0]; nr=float(np.sqrt(((X-X.mean(0))**2).sum(0).mean()/2)); Y=align([np.round(F4@np.linalg.qr(rng.normal(size=(3,3)))[0]+rng.normal(0,nr,F4.shape)+120) for _ in range(3)]) if 0 else None
k0="H 1.40"; Fk=Z[k0]*d["k"]; V=[]
for _ in range(3):
    q_=np.linalg.qr(rng.normal(size=(3,3)))[0]; q_*=np.sign(np.linalg.det(q_)); V.append(np.round((Fk+rng.normal(0,.58,(3328,1,3))+rng.normal(0,.5,Fk.shape))@q_+120))
Y=align(V); y=Y.mean((0,2)); t=sorted((miss(y,L[k]),k) for k in L); print(f"YES-CONTROL, our own object at thickness 1.40, noise {noise(Y):.2f}: best {t[0][1]} at {t[0][0]/noise(Y):.2f} x noise; best that is not H {min(x for x in t if x[1][0]!='H')}")
E1=lambda D: 1-(miss(D,m)/sp(D))**2; print("NO-CONTROLS, share explained by H (in place %.3f):"%E1(M),"faces shuffled",round(max(E1(rng.permutation(M)) for _ in range(20)),3)); g=c[:,:].mean(1)
print("   other stretches of STEM of 3,328, every 50th start outside 25,400 to 29,400:",round(max(E1(g[a:a+3328]) for a in range(7,45000,50) if not 22000<a<29400),3)); b1=raw("one-offs/breadth-1") if __import__("os").path.exists("viewer/composites/one-offs/breadth-1.rgb") else None
import glob; bp=[p for p in glob.glob("viewer/composites/**/*readth*1*.rgb",recursive=True)]; 
if bp: b1=np.fromfile(sorted(bp)[0],np.uint8).reshape(-1,3).astype(float); n=len(b1)//6; b1=b1[:n*6].reshape(n,6,3).mean(1); print("   BREADTH 1, every 50th start:",round(max(E1(b1[a:a+3328]) for a in range(0,n-3328,50)),3))
np.save(W+"/model8.npy",F4)
