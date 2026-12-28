"Step 3: the recurring marks.   python -B analysis/fond-rows/marks.py PICS.npz WORKDIR   (saves marks.npz to WORKDIR)"
import sys; from base import *; from scipy.ndimage import label
F,m,n,h,B=load(sys.argv[1]); dim=m<=40; own=~B&~dim; H,W=m.shape; R=np.random.default_rng(2); L=30
t=np.full((W,3),np.nan); used=np.zeros(W,bool); off=np.zeros((H,W),bool)
for x in range(W):
    o=own[L:,x]
    if A[x]:
        if o.mean()<=.1: off[L:,x]=o
    else:
        t[x]=np.median(n[L:,x][o],0); d=np.abs(n[L:,x]-t[x]).max(1); used[x]=(d[o]<=.15).mean()>=.8
        if used[x]: off[L:,x]=o&(d>.15)
print("lines' columns used: %d of %d; bands' columns used: %d of %d"%(used.sum(),(~A).sum(),sum(own[L:,x].mean()<=.1 for x in np.where(A)[0]),A.sum())); print("off pixels:",off.sum())
lab=np.zeros((H,W),int); k=0; P=list(zip(*np.where(off))); S=set(map(tuple,P))
for p in P:
    if lab[p]: continue
    k+=1; st=[p]; lab[p]=k
    while st:
        y,x=st.pop()
        for dy in (-1,0,1):
            for dx in (-2,-1,0,1,2):
                q=(y+dy,x+dx)
                if q in S and not lab[q]: lab[q]=k; st.append(q)
M=[np.argwhere(lab==i) for i in range(1,k+1)]; small=sum(len(q)<3 for q in M); M=[q for q in M if len(q)>=3 and q[:,0].min()>L]
nm=lambda p:"RYGCBM"[int(((np.degrees(np.arctan2(np.sqrt(3)*(p[1]-p[2]),2*p[0]-p[1]-p[2]))+30)%360)//60)]
print("marks: %d; groups of 1 or 2 pixels: %d. In each: row, column of the first pixel; size; pixels as (down,across)colour with the first pixel at (0,0). R Y G C B M = nearest of red, yellow, green, cyan, blue, magenta"%(len(M),small))
for q in M: y0,x0=q[0]; print("  row %3d col %3d%s size %2d: "%(y0,x0,"A" if A[x0] else "b",len(q))+" ".join("(%d,%d)%s"%(y-y0,x-x0,nm(n[y,x])) for y,x in q[:22]))
np.savez(sys.argv[2]+"/marks.npz",first=np.array([q[0] for q in M]),lab=lab)
def grid(q,p): y0,x0=q[0]; return {(y-y0,x-x0):c for (y,x),c in zip(q,p)}
def sc(a,b):
    best=0
    for dy in (-2,-1,0,1,2):
        for dx in range(-5,6):
            j=[(k,(k[0]+dy,k[1]+dx)) for k in a if (k[0]+dy,k[1]+dx) in b]
            if len(j)>best*(len(a)+len(b))/2: best=max(best,sum(np.abs(a[u]-b[v]).max()<=.15 for u,v in j)/(len(a)+len(b)-len(j)))
    return best
C=[n[q[:,0],q[:,1]] for q in M]; N=len(M)
def allbest(C):
    G=[grid(q,c) for q,c in zip(M,C)]; s=np.zeros((N,N))
    for i in range(N):
        for j in range(i): s[i,j]=s[j,i]=sc(G[i],G[j])
    return s
s=allbest(C); r=np.median(s.max(1)); u=np.array([np.median(allbest([R.permutation(c) for c in C]).max(1)) for _ in range(200)])
print("3a best partner's score, median %.3f; by size: %s | hues shuffled inside marks: %.2f, highest %.2f"%(r,", ".join("%d-%d: %.2f"%(a,b,np.median(s.max(1)[[a<=len(q)<=b for q in M]])) for a,b in ((3,4),(5,8),(9,99)) if any(a<=len(q)<=b for q in M)),u.mean(),u.max()))
stray=B&~A; near=lambda y,x:stray[max(y-2,0):y,max(x-2,0):x+3].any(); fs=[tuple(q[0]) for q in M]
real=sum(near(*f) for f in fs); T=[[near(y,x) for y in range(L+1,H)] for _,x in fs]; D=np.array([sum(R.choice(z) for z in T) for _ in range(1000)])
print("3b marks with a stray within 2 columns, 1-2 rows above: %d of %d; slid: %.1f, 99th of 100: %d"%(real,N,D.mean(),np.percentile(D,99)))
F0=np.zeros((H,W),bool)
for q in M: F0[q[q[:,0]==q[0,0]][:,0],q[q[:,0]==q[0,0]][:,1]]=True
ys,xs=np.where(stray[L:H-2][:,:]&used); w=np.mean([F0[y+L+1:y+L+3,max(x-2,0):x+3].any() for y,x in zip(ys,xs)]); print("   strays in used columns: %d; followed by the first row of a mark: %.4f"%(len(ys),w))
print("3c 7 pixels above; same hues elsewhere, and how many of those start a mark")
kind=np.where(dim,2,np.where(B,1,0)); tot=hit=0; z=[]
for y,x in fs:
    if not 3<=x<W-3: continue
    v=n[y-1,x-3:x+4]; e=0; g=0
    for X in range(3,W-3):
        ok=(np.abs(n[L-1:H-1,X-3:X+4]-v).max((1,2))<=.1)&(kind[L-1:H-1,X-3:X+4]==kind[y-1,x-3:x+4]).all(1)&own[L:,X]
        for Y in np.where(ok)[0]+L:
            if (Y,X)!=(y,x): e+=1; g+=F0[Y,X]
    z.append((e,int(g)))
print("  ",z,"\n   marks with such a twin place: %d of %d; twin places %d, starting a mark %d"%(sum(a>0 for a,_ in z),len(z),sum(a for a,_ in z),sum(b for _,b in z)))
rk=np.argsort(np.argsort(m[L:],0),0)/(H-L-1); f=[(y,x) for y,x in fs if 3<=x<W-3]
q=np.array([rk[y-1-L,x-3:x+4] for y,x in f]).mean(0); U=np.array([np.mean([rk[R.integers(0,H-L-1),x-3:x+4] for y,x in f],0) for _ in range(5000)]); pv=(np.abs(U-.5).max(1)>=np.abs(q-.5).max()).mean()
print("3d mean brightness rank of the 7 pixels above:",q.round(2).tolist()," chance of one as far from 0.5: %.4f"%pv)
xs=np.array([x for _,x in fs]); pairs=lambda v:sum(c*(c-1)//2 for c in np.unique(v,return_counts=True)[1]); us=np.where(used)[0]
pool=[us[np.abs(t[us]-t[x]).max(1)<=.15] if used[x] else np.where(A)[0] for x in xs]; Q=np.array([pairs([R.choice(p) for p in pool]) for _ in range(5000)])
print("3e pairs of marks starting in the same column: %d; dealt at random %.1f, highest of 5000 %d"%(pairs(xs),Q.mean(),Q.max()))
