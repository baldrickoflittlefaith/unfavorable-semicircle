"""STEP 3 and 4.  PYTHON search.py WORK SO      Needs WORK/lib, WORK/masks.npz. Writes WORK/found.pkl and prints the scores."""
import sys, os; W,so=sys.argv[1:3]; os.environ["OUTLINE_SO"]=so; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, torch, glob, pickle, time; from scipy import ndimage as nd; import svg; from svg import rings, NR, NA, RMAX; from control import pick, extrude, chart, filled; from fendmask import mask as fendmask
torch.set_num_threads(1); dev="cuda" if torch.cuda.is_available() else "cpu"; torch.set_grad_enabled(False); N=128
SETS=sorted(os.path.basename(f)[:-4] for f in glob.glob(W+"/lib/*.tsv") if os.path.getsize(f)); LINE=[]; Rg=[]; name=[]; date=[]; cut=[0]
for s in SETS:
    for l in open(f"{W}/lib/{s}.tsv"): l=l.rstrip("\n"); q=l.split("\t"); LINE.append(l); name.append(sys.intern(q[0]+"|"+q[1])); date.append(q[2].encode()[:10])
    Rg.append(np.fromfile(f"{W}/lib/{s}.ring",np.uint8).reshape(-1,NR*NA//8)); cut.append(len(LINE)); assert len(Rg[-1])==cut[-1]-cut[-2],s
Rg=np.concatenate(Rg); cut=np.array(cut); date=np.array(date,dtype="S10"); name=np.array(name,dtype=object); row=lambda i:LINE[i].split("\t"); print("library: %d outlines of %d drawings and characters, from %d sets"%(len(LINE),len(set(name)),len(SETS)),flush=True)
def masks_of(i):
    r=[]
    for j in i: k=np.searchsorted(cut,j,"right")-1; r.append(np.unpackbits(np.fromfile(f"{W}/lib/{SETS[k]}.mask",np.uint8,N*N//8,offset=int(j-cut[k])*(N*N//8))))
    return np.stack(r).reshape(-1,N,N)
rr=(np.arange(NR)+.5)/NR*RMAX; wt=torch.tensor(2*np.pi*rr*(RMAX/NR)/NA,dtype=torch.float32,device=dev); SC=(.9,1.,1.1)
def to128(m):
    """a mask of any size, framed in 128 x 128 like the library's"""
    y,x=np.nonzero(m); y0,y1,x0,x1=y.min(),y.max()+1,x.min(),x.max()+1; k=122/max(y1-y0,x1-x0); Y,X=np.mgrid[:N,:N]; u=(Y+.5-64)/k+(y0+y1)/2-.5; v=(X+.5-64)/k+(x0+x1)/2-.5; s=max(0,.4*(1/k-1)); return (nd.map_coordinates(nd.gaussian_filter(m.astype(float),s) if s else m.astype(float),[u,v],order=1)>.5).astype(np.uint8)
def scaled(g,s):
    A=g.sum(); y,x=np.nonzero(g); r=rr/s*np.sqrt(A); t=2*np.pi*np.arange(NA)/NA; i=(y.mean()+r[:,None]*np.sin(t)).round().astype(int); j=(x.mean()+r[:,None]*np.cos(t)).round().astype(int); ok=(i>=0)&(j>=0)&(i<N)&(j<N); return np.where(ok,g[i.clip(0,N-1),j.clip(0,N-1)],0)
def first(T,ok,top=300,B=1024):
    """T: list of masks 128 x 128, ok: list of allowed library rows (bool). -> for each target the best rows with score, mirror, size, turn"""
    Q=np.array([scaled(m,s) for g in T for m in (g,g[:,::-1]) for s in SC]).astype(np.float32); F=(torch.fft.rfft(torch.tensor(Q,device=dev),dim=-1)*wt[None,:,None]).permute(2,1,0); a=torch.tensor([s*s for _ in T for _ in (0,1) for s in SC],device=dev,dtype=torch.float32); best=np.zeros((len(T),len(LINE)),np.float32); how=np.zeros((len(T),len(LINE)),np.int16)
    for i in range(0,len(LINE),B):
        L=torch.fft.rfft(torch.tensor(np.unpackbits(Rg[i:i+B],axis=1).reshape(-1,NR,NA).astype(np.float32),device=dev),dim=-1).permute(2,0,1); I=torch.fft.irfft((L.conj()@F).permute(1,2,0),n=NA,dim=-1); I=I/(1+a[None,:,None]-I); I=I.reshape(I.shape[0],len(T),-1); v,k=I.max(-1); best[:,i:i+B]=v.T.cpu().numpy(); how[:,i:i+B]=k.T.cpu().numpy()
    out=[]
    for t in range(len(T)):
        b=np.where(ok[t],best[t],0); o=np.argsort(-b)[:top]; h=how[t][o]; out.append((o,b[o],h//(NA*3),np.array(SC)[h//NA%3],2*np.pi*(h%NA)/NA))
    return out,best
def refine(g,o,mir,sc,ph):
    """turn, size and place refined at 128 x 128 -> overlap, parameters (mirror the target first, then turn, size, place)"""
    c=lambda m:(lambda q:(q[1].mean(),q[0].mean(),np.sqrt(m.sum())))(np.nonzero(m)); L=masks_of(o); cl=np.array([c(m) for m in L]); cl=torch.tensor(cl,device=dev,dtype=torch.float32); G=torch.tensor(np.stack([g,g[:,::-1]]).astype(np.float32),device=dev); ct=torch.tensor([c(g),c(g[:,::-1])],device=dev,dtype=torch.float32); mi=torch.tensor(np.asarray(mir),device=dev).long(); L=torch.tensor(L.astype(np.float32),device=dev)
    Y,X=torch.meshgrid(torch.arange(N,device=dev)-0.,torch.arange(N,device=dev)-0.,indexing="ij"); p=torch.tensor(np.stack([ph,np.log(1/np.asarray(sc)),0*ph,0*ph],1),device=dev,dtype=torch.float32); step=torch.tensor([.045,.05,3.,3.],device=dev)
    def score(p,idx):
        m=mi[idx]; T=ct[m]; l=cl[idx]; k=torch.exp(p[:,1])*T[:,2]/l[:,2]; x=X[None]-(T[:,0]+p[:,2])[:,None,None]; y=Y[None]-(T[:,1]+p[:,3])[:,None,None]; C,S=torch.cos(p[:,0])[:,None,None],torch.sin(p[:,0])[:,None,None]; u=(C*x+S*y)/k[:,None,None]+l[:,0,None,None]; v=(-S*x+C*y)/k[:,None,None]+l[:,1,None,None]
        s=torch.nn.functional.grid_sample(L[idx][:,None],torch.stack([(2*u+1)/N-1,(2*v+1)/N-1],-1),align_corners=False)[:,0]>.5; t=G[m]>.5; i=(s&t).sum((1,2)).float(); full=torch.maximum(s.sum((1,2)).float(),(torch.exp(p[:,1])*T[:,2])**2); return i/(full+t.sum((1,2))-i)
    n=len(o); D=torch.cat([torch.zeros(1,4,device=dev),torch.cat([torch.eye(4,device=dev),-torch.eye(4,device=dev)]),torch.tensor(np.random.default_rng(0).choice([-1.,0.,1.],(40,4)),device=dev,dtype=torch.float32)]); b=torch.zeros(n,device=dev)
    for it in range(16):
        q=(p[:,None]+D[None]*step*(.8**it)*1.2).reshape(-1,4); idx=torch.arange(n,device=dev).repeat_interleave(len(D)); s=torch.cat([score(q[i:i+2000],idx[i:i+2000]) for i in range(0,len(q),2000)]).reshape(n,-1); b,k=s.max(1); p=q.reshape(n,-1,4)[torch.arange(n,device=dev),k]
    return b.cpu().numpy(),p.cpu().numpy()
def lay(row,g,mirror,p):
    """the library's mask laid over the target's frame"""
    m=masks_of([row])[0]; t=g[:,::-1] if mirror else g; c=lambda m:(lambda q:(q[1].mean(),q[0].mean(),np.sqrt(m.sum())))(np.nonzero(m)); T,l=c(t),c(m); k=np.exp(p[1])*T[2]/l[2]; Y,X=np.mgrid[:N,:N]; x=X-T[0]-p[2]; y=Y-T[1]-p[3]; C,S=np.cos(p[0]),np.sin(p[0]); s=nd.map_coordinates(m.astype(float),[(-S*x+C*y)/k+l[1],(C*x+S*y)/k+l[0]],order=1)>.5; return s[:,::-1] if mirror else s
def irregular(m): m=nd.gaussian_filter(np.pad(m.astype(float),4),1); gy,gx=np.gradient(m); return np.hypot(gx,gy).sum()**2/(4*np.pi*m.sum())
def same(ps):
    """library rows identical to one of the drawing's whole outlines"""
    from library import describe
    r=np.zeros(len(LINE),bool)
    for k,i,g in describe(ps)[0]:
        if i<0: r|=(Rg==np.packbits(rings(g)[0])).all(1)
    return r
def gap(a,b):
    e=lambda m:m&~nd.binary_erosion(m); a,b=a>0,b>0; x,y=e(a),e(b); return (nd.distance_transform_edt(~y)[x].mean()+nd.distance_transform_edt(~x)[y].mean())/2/np.sqrt(b.sum())
def full(T,ok):
    F,best=first(T,ok); out=[]
    for g,(o,b,mi,sc,ph) in zip(T,F):
        s,p=refine(g,o,mi,sc,ph); k=np.argsort(-s); out.append(dict(rows=o[k],first=b[k],score=s[k],mirror=mi[k],p=p[k]))
    return out,best
if __name__=="__main__":
    t0=time.time(); z=np.load(W+"/masks.npz"); a=np.load("analysis/dual-faces/chart3.npy")[...,2]; a[-1,-4:]=a[-2,-4:]; fm,_=fendmask(a); from kind_maps import silhouette; T=[to128(silhouette(z["points"])),to128(fm)]; lab=["DUAL","FEND"]; ok=[date<b"2017-03",date<b"2016-05"]; true=[None,None]
    cd=pick(W,30,seed=21,least=6); cf=pick(W,30,seed=22,least=1)
    for i,(k,ps) in enumerate(cd): X,_,_=extrude(ps,seed=300+i); T.append(to128(silhouette(X))); lab.append("as DUAL"); ok.append(ok[0]); true.append((k[0]+"|"+k[1],same(ps)))
    for i,(k,ps) in enumerate(cf): T.append(to128(fendmask(chart(ps,400+i))[0])); lab.append("as FEND"); ok.append(ok[0]); true.append((k[0]+"|"+k[1],same(ps)))
    out,best=full(T,ok); pickle.dump(dict(T=T,lab=lab,true=true,out=out),open(W+"/found.pkl","wb"))
    ir=[irregular(g) for g in T]; print("irregularity: DUAL %.2f, FEND %.2f"%tuple(ir[:2])); C=[]
    for j,(l,t,o) in enumerate(zip(lab,true,out)):
        n=name[o["rows"]]; G=lambda i:gap(lay(o["rows"][i],T[j],o["mirror"][i],o["p"][i]),T[j])
        if t:
            is_=(n==t[0])|t[1][o["rows"]]; r=np.nonzero(is_)[0]; w=np.nonzero(~is_)[0]; w0=o["score"][w[0]]; C.append((l,ir[j],r[0]==0 if len(r) else False,o["score"][r[0]] if len(r) else np.nan,G(r[0]) if len(r) else np.nan,w0,G(w[0]),len(r)>0 and o["score"][r[0]]>=w0-.005))
            print("%s %2d irregular %.2f | true: place %s overlap %.3f gap %.3f (first pass %.3f) | best other %.3f gap %.3f %s | %s"%(l,j,ir[j],r[0]+1 if len(r) else "beyond 300",C[-1][3],C[-1][4],best[j][(name==t[0])|t[1]].max(initial=0),w0,C[-1][6],n[w[0]][-50:],t[0][:50]),flush=True)
        else:
            print(l,"allowed outlines %d of %d drawings"%(ok[j].sum(),len(set(name[ok[j]]))))
            seen=set()
            for i in range(len(n)):
                if n[i] in seen: continue
                seen.add(n[i]); print("   %.3f first %.3f gap %.3f %s %s %s"%(o["score"][i],o["first"][i],gap(lay(o["rows"][i],T[j],o["mirror"][i],o["p"][i]),T[j]),row(o["rows"][i])[3],row(o["rows"][i])[2],n[i][:90]))
                if len(seen)>=12: break
    for l,x in (("as DUAL",ir[0]),("as FEND",ir[1])):
        c=[c for c in C if c[0]==l]
        for h,d in (("all",c),("at least half as irregular",[q for q in c if q[1]>=x/2])): v=np.array([q[3] for q in d if q[2]]); print("%s, %s: %d controls, first %d, first or level with the best other (0.005) %d, among 300 %d; true overlaps of those in first place: lowest %.3f, 5%% point %.3f, middle %.3f, largest gap %.3f; best wrong: 5%% %.3f middle %.3f 95%% %.3f"%(l,h,len(d),sum(q[2] for q in d),sum(q[7] for q in d),sum(q[3]==q[3] for q in d),v.min(),np.quantile(v,.05),np.median(v),max(q[4] for q in d if q[2]),*np.quantile([q[5] for q in d],[.05,.5,.95])))
    import resource; print("%.0fs, most memory %.2f GB"%(time.time()-t0,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6))
