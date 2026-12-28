"FOND pulled apart by its slips.   nice python -B analysis/woven-halves/pull.py PICS.npz OUTDIR WORKDIR   (pictures to OUTDIR, halves.npz to WORKDIR)"
import numpy as np, sys
from PIL import Image
R=np.random.default_rng(3); F=np.load(sys.argv[1])["FOND"].astype(float); O,Wk=sys.argv[2:]; H,W=F.shape[:2]
f=np.where(F<=2,0,F); n=f/np.maximum(f.max(2,keepdims=True),1); M=np.arange(30,220)
r=F[30:220]-F[30:220].mean(0); band=np.array([np.median(i,0) for i in r]); start=np.array([np.corrcoef(r[:,x].ravel(),band.ravel())[0,1] for x in range(W)])>.5
def bandhue(A):   # hue of the bands at each place, from the 11 nearest band columns
    xs=np.where(A)[0]; return np.stack([np.median(n[:,xs[np.argsort(abs(xs-x),kind="stable")[:11]]],1) for x in range(W)],1)
def miss(A,rows): h=bandhue(A); t=np.median(n[rows],0); return np.abs(n-h).max(2)>=.15, np.abs(n-t).max(2)>=.10   # not the bands' hue; not the column's own hue
def path(ea,eb,price):   # cheapest way along the row; states 1 = bands, 0 = lines; same state twice = a slip
    c=np.array([eb[0],ea[0]]); back=[]
    for x in range(1,W): s=np.array([[c[0]+price,c[1]],[c[0],c[1]+price]]); b=s.argmin(1); back.append(b); c=s.min(1)+np.array([eb[x],ea[x]])
    k=[int(c.argmin())]
    for b in back[::-1]: k.append(int(b[k[-1]]))
    return np.array(k[::-1],bool)
def solve(rows,price):
    A=start.copy()
    for _ in range(6):
        a,b=miss(A,rows); q=path(a[rows].mean(0),b[rows].mean(0),price)
        if (q==A).all(): break
        A=q
    return A
print("SHARED SLIPS (a slip: two of a kind side by side)")
for name,rows in (("all rows 30-219",M),("odd rows",M[1::2]),("even rows",M[::2])):
    for p in (.1,.2,.3,.45,.6): A=solve(rows,p); sl=np.where(A[1:]==A[:-1])[0]; print("  %-16s price %.2f: bands %d, lines %d, slips %d %s"%(name,p,A.sum(),(~A).sum(),len(sl),sl.tolist() if p in(.3,.6) else ""))
A=solve(M,.3); Ao=solve(M[1::2],.3); print("odd rows alone give the same split:",bool((A==Ao).all()),", columns that differ",np.where(A!=Ao)[0].tolist()); print("".join("A" if a else "b" for a in A))
t=np.median(n[M],0); h=bandhue(A); isA=np.abs(n-h).max(2)<.15; isB=np.abs(n-t).max(2)<.10
def agree(A,rows,lab):
    sl=np.where(A[1:]==A[:-1])[0]+.5; ds=lambda x:abs(sl-x).min() if len(sl) else 99
    for nm,sel in (("bands",A),("lines",~A)):
        xs=np.where(sel)[0]; g={"far":[],"near":[],"at a line or change of colour":[]}
        for u,v in zip(xs[:-1],xs[1:]):
            line=nm=="lines" and np.abs(t[u]-t[v]).max()>.1; k="at a line or change of colour" if line else ("near" if min(ds(u),ds(v))<6 else "far"); g[k].append((np.abs(F[rows,u]-F[rows,v]).mean(),np.abs(n[rows,u]-n[rows,v]).mean(),np.corrcoef(F[rows,u].ravel(),F[rows,v].ravel())[0,1]))
        m={k:np.mean(v,0) if v else np.full(3,np.nan) for k,v in g.items()}; print("  %-10s %-5s "%(lab,nm)+" | ".join("%s (%d pairs) colour %.1f hue %.3f likeness %.2f"%(k,len(g[k]),*m[k]) for k in g)+" | near over far: colour %.2f hue %.2f"%tuple(m["near"][:2]/m["far"][:2]))
print("\nAGREEMENT of neighbouring columns inside each half (mean difference; far = 6 or more from a slip = columns two apart now)"); agree(A,M,"all rows"); agree(Ao,M[::2],"left out")
w=np.arange(W); two=lambda d:np.mean([np.abs(F[M,x]-F[M,x+d]).mean() for x in w[:-d]]); print("  the whole picture, no pulling apart: one apart %.1f, two apart %.1f"%(two(1),two(2)))
print("\nEACH ROW ITS OWN SLIPS (price per slip against 1 for a pixel of the wrong hue)")
for p in (.3,.75,1.5,3):
    K=np.array([path((~isA)[y].astype(float),(~isB)[y].astype(float),p) for y in M]); c=K.sum(1); s=(K[:,1:]==K[:,:-1]).sum(1); print("  price %.2f: bands pixels per row %d-%d (spread %.1f), slips per row %.1f, same as the shared split %.3f of pixels"%(p,c.min(),c.max(),c.std(),s.mean(),(K==A).mean()))
G=(isA&~isB&~A)[M]; X=np.where(~A)[0]; g=G[:,X]; print("\nGAPS: in the lines' columns, pixels of the bands' hue: %.3f; own hue %.3f; neither %.3f. In the bands' columns: bands' hue %.3f; a neighbour column's line hue %.3f"%(g.mean(),isB[M][:,X].mean(),(~isA&~isB)[M][:,X].mean(),isA[M][:,A].mean(),
    np.mean([(np.abs(n[M,x]-t[z]).max(1)<.1).mean() for x in np.where(A)[0] for z in (x-1,x+1) if 0<=z<W and not A[z]])))
L=lambda g:np.array([(g[:,d:]&g[:,:-d]).mean()/g.mean()**2 for d in range(1,25)]+[(g[d:]&g[:-d]).mean()/g.mean()**2 for d in range(1,25)])
S=np.array([L(R.permuted(g,axis=0)) for _ in range(200)]); q=L(g); out=(q>S.max(0))|(q<S.min(0)); print("  a gap d away, over plain rate (1 = scattered). across, d in the lines' own columns 1-24:",np.round(q[:24],2).tolist(),"\n  down 1-24:",np.round(q[24:],2).tolist(),"\n  outside all 200 shuffles: %d of 48; of those, further than a fifth beyond them: %d"%(out.sum(),((q>S.max(0)+.2)|(q<S.min(0)-.2)).sum()))
v=F.max(2)[M]; pc=lambda s:np.percentile(v[s],[10,50,90]).round().tolist(); am=np.broadcast_to(A,G.shape); print("  brightness (10, 50, 90 in 100): bands' columns",pc(am&isA[M]),"lines' columns",pc(~am&isB[M]),"gaps",pc(G))
u=np.clip(F,0,255).astype(np.uint8); hue=(n*255).round().astype(np.uint8)
for nm,s in (("bands",A),("lines",~A)): Image.fromarray(u[:,s]).save(O+"/fond-%s-best-effort.png"%nm); Image.fromarray(hue[:,s]).save(O+"/fond-%s-hue-best-effort.png"%nm)
np.savez(Wk+"/halves.npz",A=F[:,A],B=F[:,~A],ia=A,gap=(isA&~isB&~A)[:,~A])
z=3; im=Image.new("RGB",(200*z*2+20+0,228*z*2+20),(40,40,40))
for j,q in enumerate((u,hue)):
    for i,s in enumerate((A,~A)): im.paste(Image.fromarray(q[:,s]).resize((200*z,228*z),0),(i*(200*z+20),j*(228*z+20)))
im.save(O+"/fig-fond-hue.png")
