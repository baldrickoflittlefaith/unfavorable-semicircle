"""Question 2: what kind of speckle does each picture have? Measures a to g in CHECKS.txt.   python3 -I analysis/speckle/kinds.py PICS.npz OUT.tsv"""
import numpy as np, sys
Z=np.load(sys.argv[1]); out=open(sys.argv[2],"w"); nn=np.nanmean
def med3(a):
    p=np.pad(a,((1,1),(1,1),(0,0)),mode="reflect"); return np.nanmedian(np.stack([p[1+i:p.shape[0]-1+i,1+j:p.shape[1]-1+j] for i in (-1,0,1) for j in (-1,0,1)]),0)
def corr(a,b): ok=~np.isnan(a)&~np.isnan(b); a,b=a[ok],b[ok]; return np.corrcoef(a,b)[0,1] if len(a)>50 and a.std()>0 and b.std()>0 else np.nan
def grid(y):
    r=[]
    for ax in (1,0):
        d=np.abs(np.diff(y,axis=ax)); d=nn(d,axis=1-ax); v=np.array([nn(d[i::8]) for i in range(8)]); k=v.argmax(); o=np.delete(v,k); r.append((v[k]-o.mean())/max(o.std(ddof=1),1e-9)); r.append(k)
    return r
H="picture odd% noise pure% steps95 rg_gb_rb squares along below spread_vs_on/off spread_by_brightness jpeg_across at jpeg_down at".split(); print(*H,sep="\t",file=out)
import warnings; warnings.simplefilter("ignore")
for k in Z.files:
    if k[0]=="~" and k!="~SLIM" and k!="~FEND": continue
    a=Z[k].astype(np.float32); a[a<0]=np.nan; h,w=a.shape[:2]; y=a@np.array([.299,.587,.114],np.float32); have=~np.isnan(y)
    un=(np.abs(a-med3(a)).max(2)>40)&have; odd=100*un.sum()/have.sum()
    q=y[:-2]-2*y[1:-1]+y[2:]; q=q[:,:-2]-2*q[:,1:-1]+q[:,2:]; noise=np.sqrt(nn(q**2))/6
    f=a[have]; lit=f.max(1)>=25; pure=((f<=25)|(f>=230)).all(1); c=np.unique((f[lit]//16)@np.array([256,16,1]),return_counts=True)[1]; c=np.sort(c)[::-1]; steps=int(np.searchsorted(np.cumsum(c),.95*c.sum())+1) if len(c) else 0
    n=10; u=un[:h//n*n,:w//n*n].reshape(h//n,n,w//n,n).sum((1,3)); ys,xs=np.nonzero(u>=10); m=len(ys); row=[k,f"{odd:.1f}",f"{noise:.1f}",f"{100*pure[lit].mean():.0f}" if lit.any() else "-",steps]
    if m>=20:
        S=np.stack([a[i*n:i*n+n,j*n:j*n+n] for i,j in zip(ys,xs)]) # m,10,10,3
        t=np.arange(n)-4.5; X=np.stack([np.ones(100),np.repeat(t,n),np.tile(t,n)],1); R=np.full_like(S,np.nan)
        whole=~np.isnan(S).any((1,2,3))
        if whole.sum()>=20: F=S[whole].reshape(-1,100,3); R[whole]=(F-np.einsum("ij,mjc->mic",X@np.linalg.pinv(X),F)).reshape(-1,n,n,3)
        else: R=S-np.nanmean(S,(1,2),keepdims=True)
        g=S[:,:,1:-1]-(S[:,:,:-2]+S[:,:,2:])/2; cc=[corr(g[...,i],g[...,j]) for i,j in ((0,1),(1,2),(0,2))]
        al=nn([corr(R[:,:,:-1,i],R[:,:,1:,i]) for i in range(3)]); be=nn([corr(R[:,:-1,:,i],R[:,1:,:,i]) for i in range(3)])
        mu=np.nanmean(S,(1,2)); sd=np.sqrt(np.nanmean(R**2,(1,2))); top=np.sqrt(np.clip(mu*(255-mu),1,None)); ra=np.nanmedian(sd/top)
        by=[np.nanmedian(sd[(mu>=l)&(mu<l+51)]) if ((mu>=l)&(mu<l+51)).sum()>=10 else np.nan for l in range(0,255,51)]
        row+=["/".join(f"{v:.2f}" for v in cc),m,f"{al:+.2f}",f"{be:+.2f}",f"{ra:.2f}"," ".join("-" if np.isnan(v) else f"{v:.0f}" for v in by)]
    else: row+=["-",m,"-","-","-","-"]
    J=grid(y); row+=[f"{J[0]:.1f}",J[1],f"{J[2]:.1f}",J[3]]; print(*row,sep="\t",file=out); print(*row,sep=" | ",flush=True)
print("f. saved frames that show the same original pixel: how far apart?")
r=lambda n: np.fromfile("viewer/composites/"+n+".rgb",np.uint8).reshape(-1,3).astype(int)
for n,sp in (("series/dual-0",15),("series/dual-5",15),("series/brother-3",23),("series/fond-0",4),("series/fend-5",20),("one-offs/port",25),("one-offs/run",25),("one-offs/node",25),("one-offs/cfo",25),("one-offs/gen",25),("one-offs/form-0",25)):
    d=np.abs(np.diff(r(n),axis=0)).max(1); best=min((d[np.diff(np.floor(np.arange(len(d)+1)*sp/30+p+1e-9))==0].mean(),p) for p in np.arange(0,1,1/60)); e=d[np.diff(np.floor(np.arange(len(d)+1)*sp/30+best[1]+1e-9))==0]; print(f"   {n}: repeats {len(e)}, mean {e.mean():.2f}, 99 in 100 up to {np.percentile(e,99):.0f}, largest {e.max()}; other steps mean {d.mean():.1f}")
