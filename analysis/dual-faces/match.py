"""X2', X3': FEND's groups against the faces of the old Blender's list.  nice PYTHON -B match.py WORK OLDWORK"""
import sys, itertools, time, numpy as np; from place import groups, rule
W,O=sys.argv[1:3]; D=8; n=256; np.set_printoptions(precision=3,suppress=True,linewidth=180); TR=list(itertools.permutations(range(4),3)); nm=lambda t:"".join(str(i+1) for i in t)
Zb,Zs=np.load(f"{O}/sheet-8-BLOCKS.npz"),np.load(f"{O}/sheet-8-SMOOTH.npz"); P=np.load(O+"/chart3.npy").reshape(-1,3); lo,hi=P.min(0),P.max(0); side=(hi-lo).max()/.9; org=(lo+hi)/2-side/2; box=side/n
B=(Zb["V"][Zb["F"]]-org)/box; print("cube",org,side,"one box",round(box,3),"levels; corners of the Blocks list off the middles of boxes by at most",np.abs(B-np.floor(B)-.5).max())
c=B.mean(1); d=(B.max(1)-B.min(1)).argmin(1); e=np.floor(c+.01).astype(int); e[np.arange(len(e)),d]=np.floor(c[np.arange(len(e)),d]-.5+.01); lin=((d*n+e[:,0])*n+e[:,1])*n+e[:,2]; N=len(lin); print(N,"faces,",len(np.unique(lin)),"different edges")
def table(order=None,lin=lin): R=np.full(3*n**3,-1,np.int32); R[lin]=np.arange(N) if order is None else np.argsort(order,kind="stable").argsort(); return R.reshape(3,n,n,n)
full=rule.rule("remesh",D); r0=full.ravel()[lin]; print("order of the list = the rule's order:",bool((np.diff(r0)>0).all()))
def run(name,m,R,X=None):
    t=time.time(); u=(m-org)/box; b=(-1,None)
    for s in itertools.product((-.25,0,.25),repeat=3) if name=="FEND" else ((0,0,0),):
        k=np.linspace(0,len(u)-1000,20).astype(int); q=np.concatenate([u[a:a+1000] for a in k])+np.array(s); v=rule.chain(q,R,1.,1,1)[1]; b=max(b,(v,s),key=lambda x:x[0])
    out,_=rule.chain(u+np.array(b[1]),R,1.,1,1); ok=out>=0; f=R.ravel()[out[ok]]; dd=np.linalg.norm((X if X is not None else 0*f[:,None]*np.ones(3))-0,axis=1).mean() if 0 else 0
    print("%-44s placed %.4f of %d; last face used %d of %d; shift %s; %.0fs"%(name,ok.mean(),len(m),f.max() if len(f) else -1,N,b[1],time.time()-t),flush=True); return ok,f,b[1]
F=groups(W,"fend"); m=F.mean(1); R=table(); ok,f,s=run("FEND",m,R); np.savez(W+"/match.npz",ok=ok,f=f); S=Zs["V"][Zs["F"]]; print("  faces up to the last one used: %d; FEND has %d groups: %.1f%% apart"%(f.max()+1,len(m),100*((f.max()+1)/len(m)-1)))
g=F[ok]; q=S[f]; x=g-g.mean(1,keepdims=True); L=[]
for h in (slice(None),slice(0,len(f)//2),slice(len(f)//2,None)):
    r=[]
    for t in TR: y=q[h][:,list(t)]; y=y-y.mean(1,keepdims=True); r.append(((x[h]*y).sum()/np.sqrt((x[h]**2).sum()*(y**2).sum()),nm(t)))
    print("  X3' likeness of the three points' places to three corners:"," ".join("%s %.3f"%(b,a) for a,b in sorted(r,reverse=True)[:8]),"... least %.3f"%min(r)[0])
print("rivals"); I=np.array([-1,1,1]); mir=lambda m,a:np.where(np.arange(3)==a,2*(org+side/2)-m,m)
run("(a) FEND mirrored left to right",mir(m,0),R); run("(b) FEND turned a quarter",np.stack([m[:,1],2*(org+side/2)[0]-m[:,0],m[:,2]],1),R); run("(c) brightness reversed",mir(m,2),R)
xyz=np.stack(np.unravel_index(lin,(3,n,n,n))).astype(np.int64); run("(d) same faces, sweep",m,table(((xyz[1]*n+xyz[2])*n+xyz[3])*3+xyz[0])); run("(d) same faces, boxes without holding back",m,table(rule.morton(xyz[1],xyz[2],xyz[3],D)*3+xyz[0])); run("(d) same faces, one axis at a time",m,table(lin))
rr=np.random.default_rng(0); run("groups shuffled in runs of 64",m[np.lexsort((rr.random(len(m)),np.arange(len(m))//64))],R)
