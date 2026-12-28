"""Do the three 4.96-level peaks belong to the object? Marks a, b, e-h of CHECKS.txt. Writes work/piece.npy (averaged piece, one row per held colour, nan = missing)."""
import sys; sys.path.insert(0,"analysis/locus-grid")
from grid import *
os.makedirs("analysis/locus-grid/work",exist_ok=True); V="viewer/composites/"
rd=lambda p:np.fromfile(p,np.uint8).reshape(-1,3).astype(float)
def full(i):
    """one video, averaged over each held colour (frames 1-6, 7-12, ...); black frames left out"""
    a=rd(V+"series/locus-%d.rgb"%i); n=len(a)//6*6+1; a=np.concatenate([a,a[-1:]*0])[1:]; a=a[:len(a)//6*6].reshape(-1,6,3); ok=a.max(2)>60
    return np.where(ok.sum(1)[:,None]>0,(a*ok[...,None]).sum(1)/np.maximum(ok.sum(1),1)[:,None],np.nan)
C=[[full(2*k),full(2*k+1)] for k in range(8)]; n=min(len(x) for c in C for x in c); C=[np.concatenate([c[0][:n],c[1][:n]]) for c in C]
print("held colours per video",n,"per piece",2*n); A=C[0]; good=lambda x:~np.isnan(x[:,0])
Ms=[]
for k in range(8):
    B=C[k]; ok=good(A)&good(B); X=np.c_[B[ok],np.ones(ok.sum())]
    for _ in range(3):
        M=np.linalg.lstsq(X,A[ok][-len(X):] if 0 else A[ok],rcond=None)[0]
    e=A[ok]-X@M; print("copy",k,"misfit %.2f"%e.std(0).mean(),"scale",np.linalg.svd(M[:3])[1].round(3)); Ms.append(M)
    U=M[:3]; w,v=np.linalg.eigh((U+U.T)/2); print("     own directions (each kept or flipped):",[(int(round(a)),v[:,i].round(3).tolist()) for i,a in enumerate(w)])
P0=[distinct_ for distinct_ in [np.unique(np.concatenate([rd(V+"series/locus-%d.rgb"%i) for i in (2*k,2*k+1)]),axis=0) for k in range(8)]]; P0=[p[p.max(1)>60] for p in P0]
G=np.array([refine(P0[0],k)[0] for k in ([.0753,-.1875,0],[.0291,.0111,.199],[-.1849,-.0739,.0326])])
# directions better from all copies together
G=np.mean([[refine(p,g)[0] for g in G] for p in P0],0); r=np.linalg.norm(G,axis=1); D=G/r[:,None]
print("\na. GRID repeats",(1/r).round(3),"directions",D.round(3).tolist(),"angles between",[round(float(np.degrees(np.arccos(abs(D[i]@D[j])))),2) for i,j in((0,1),(0,2),(1,2))]); np.save("analysis/locus-grid/work/G.npy",G)
rng=np.random.default_rng(1); print("b. copy 0 strengths against scrambles")
S=spec(P0[0]); S1=spec(P0[0]+rng.uniform(-2,2,P0[0].shape)); S2=spec(P0[0]+rng.uniform(-1,1,P0[0].shape)*(1/r).max())
for g in G:
    q=np.linalg.norm(g); s=exact(P0[0],g)[0]; print("   repeat %.2f: strength %.0f | strongest at that repeat length, any direction: S1 %.1f, S2 %.1f | ratio to S2 %.0f"%(1/q,s,shell(S1,q).max(),shell(S2,q).max(),s/shell(S2,q).max()))
# e
ax={}
for k in range(1,7):
    U=Ms[k][:3]; w,v=np.linalg.eigh((U+U.T)/2); o=np.argmax(np.abs(w-np.median(w))); d=v[:,o]; a=np.degrees(np.arccos(np.clip(np.abs(D@d),0,1))); print("e. copy",k,"mirror/half-turn axis",d.round(4),"nearest grid direction",int(a.argmin()),"off by %.2f degrees"%a.min())
ctr=Ms[7][3]/2; print("   point all copies turn about",ctr.round(2))
KY,KU,KV=np.array([[.299*219/255,.587*219/255,.114*219/255],[-.1482,-.2910,.4392],[.4392,-.3678,-.0714]])
Vid={"video (1,0,1)":KY+KV,"video (1,-1,-1)":KY-KU-KV,"video (1,0,2)":KY+2*KV}; Vid={n:k-np.round(k) for n,k in Vid.items()}
def ph(P,k): return np.angle(np.exp(2j*np.pi*(P@k)).sum())/2/np.pi
B=[np.c_[P0[k],np.ones(len(P0[k]))]@Ms[k] for k in range(8)]
print("f. offset from copy 0's planes, in repeats (rows: copies 1-7; columns: three grid directions)")
for k in range(1,8): print("  ",k,[round(float((ph(B[k],g)-ph(B[0],g)+.5)%1-.5),3) for g in G])
print("g. strength per point: own copies (mean) -> carried back and added")
for nm,k in [("grid %d"%i,g) for i,g in enumerate(G)]+list(Vid.items()):
    own=np.mean([exact(p,k)[0]/len(p) for p in P0]); T=abs(sum(np.exp(2j*np.pi*(b@k)).sum() for b in B)/sum(map(len,B)))**2; print("   %-16s %.5f -> %.5f  ratio %.3f"%(nm,own,T,T/own))
print("h. other videos, strength per point at the grid's places (strongest within one step)")
for nm,fs in {"locus 0+1":["series/locus-0","series/locus-1"],"dual":["series/dual-%d"%i for i in range(10)],"fend":["series/fend-%d"%i for i in range(20)],"golden":["one-offs/golden"]}.items():
    p=np.unique(np.concatenate([rd(V+f+".rgb") for f in fs]),axis=0); p=p[p.max(1)>60]; print("  ",nm,len(p),[round(float(refine(p,g)[1]/len(p)),6) for g in G])
W=np.stack([np.c_[C[k],np.ones(len(C[k]))]@Ms[k] for k in range(8)]); m=np.nanmean(W,0); np.save("analysis/locus-grid/work/piece.npy",m); np.save("analysis/locus-grid/work/ctr.npy",ctr)
print("averaged piece",good(m).sum(),"spread of the eight copies round their mean",np.nanstd(W,0).mean(0).round(2)); q=m[good(m)]
print("   strength per point in it:",[round(float(refine(q,g)[1]/len(q)),4) for g in G])
