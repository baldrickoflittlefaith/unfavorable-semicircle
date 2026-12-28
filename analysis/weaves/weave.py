"A and B: weave measures and copied rows/columns for every picture.   python3 -B analysis/weaves/weave.py PICS.npz > analysis/weaves/weave.txt"
import numpy as np, sys
Z=np.load(sys.argv[1]); rng=np.random.default_rng(7); O="viewer/composites/one-offs/"
P={k:Z[k].astype(np.float32) for k in Z if Z[k].shape[1]<5000}; P["GOLDEN"]=P.pop("GOLDEN-2022"); P.pop("DEPTH")
from PIL import Image
t=np.asarray(Image.open("sources/web-finds/tomasf.se/20180926145529_DEPTH_composite.png").convert("RGBA")).astype(np.float32); P["DEPTH"]=np.where(t[...,3:]>0,t[...,:3],-999)
r=np.fromfile(O+"redloc.rgb",np.uint8); P["REDLOC"]=r[:90*90*3].reshape(90,90,3).astype(np.float32)
H=P["HARVEST"]; H7=H[:,np.arange(750)%15!=8]; P["HARVEST"]=H7
KIND={"rows 2":(2,1),"rows 3":(3,1),"rows 4":(4,1),"columns 2":(1,2),"columns 3":(1,3),"columns 4":(1,4),"both 2":(2,2),"both 3":(3,3),"both 4":(4,4),"checker":None}
def cls(kind,h,w,oy=0,ox=0):
    y=np.arange(h)[:,None]+oy; x=np.arange(w)[None]+ox
    if KIND[kind] is None: return (y+x)%2,2
    a,b=KIND[kind]; return (y%a)*b+x%b,a*b
def sh(a,dy,dx,fill):
    b=np.full_like(a,fill); h,w=a.shape[:2]
    b[max(0,-dy):h-max(0,dy),max(0,-dx):w-max(0,dx)]=a[max(0,dy):h-max(0,-dy),max(0,dx):w-max(0,-dx)]; return b
def fields(a):
    ok=a[...,0]>=0; v=np.where(ok[...,None],a,0); nb=[(sh(v,y,x,0),sh(ok,y,x,False)) for y in (-1,0,1) for x in (-1,0,1) if y or x]
    n=sum(o for _,o in nb); lit=(np.where(ok,v.max(2),0)>40)|np.any([(q.max(2)>40)&o for q,o in nb],0)
    m=sum(q*o[...,None] for q,o in nb)/np.maximum(n,1)[...,None]; R=np.abs(v-m).mean(2); g=ok&lit&(n>=4)
    D={}
    for d in (1,2,3,4):
        for ax in (0,1):
            s=f=0
            for k in (d,-d):
                q,o=sh(v,*((k,0) if ax==0 else (0,k)),0),sh(ok,*((k,0) if ax==0 else (0,k)),False); s=s+np.abs(v-q).mean(2)*(o&g); f=f+(o&g)
            D[d,ax]=(s,f)
    al=np.all([o for _,o in nb],0)&ok; Q=np.stack([q for q,_ in nb]); lone=al&(np.abs(Q-v).max(3).min(0)>=60)&((Q.max(0)-Q.min(0)).max(2)<=30)
    return R,g,D,lone
def sums(F,kind):
    "sums per 16 x 16 square and class, so that sliding the class numbers in a square is only a change of order"
    R,g,D,_=F; h,w=g.shape; c,n=cls(kind,h,w); gw=-(-w//16); sq=(np.arange(h)[:,None]//16)*gw+np.arange(w)[None]//16; m=(-(-h//16))*gw; ix=(sq*n+c).ravel()
    b=lambda x:np.bincount(ix,x.ravel().astype(np.float64),m*n).reshape(m,n)
    mr,mc=KIND[kind] or (2,2); ax=[0] if mc==1 else [1] if mr==1 else [0,1]; p=max(mr,mc)
    return np.stack([b(g),b(R*g),sum(b(D[p,k][0]) for k in ax),sum(b(D[p,k][1]) for k in ax),sum(b(D[1,k][0]) for k in ax),sum(b(D[1,k][1]) for k in ax)],2)
def ratios(T):
    N,r,fs,ff,ns,nf=T.T; return (fs/np.maximum(ff,1))/np.maximum(ns/np.maximum(nf,1),1e-3),r/np.maximum(N,1),N
def rest(x,i): return np.delete(x,i).mean()
def crop(F,y,x): return F[0][y,x],F[1][y,x],{k:(s[y,x],f[y,x]) for k,(s,f) in F[2].items()},F[3][y,x]
def score(F,kind,n0=200):
    T=sums(F,kind); m,n,_=T.shape; a1,a2,N=ratios(T.sum(0))
    if N.min()<60: return None
    e1=lambda a:max(1-a[i]/rest(a,i) for i in range(n)); e2=lambda a:max(a[i]/rest(a,i)-1 for i in range(n)); i1=min(range(n),key=lambda i:a1[i]/rest(a1,i)); i2=int(a2.argmax()); z=[]
    mr,mc=KIND[kind] or (1,2); k=np.arange(n)[None]
    for _ in range(n0):
        oy,ox=rng.integers(0,12,(2,m,1)); q=((k//mc+oy)%mr)*mc+(k%mc+ox)%mc; u,v,_=ratios(np.take_along_axis(T,q[...,None],1).sum(0)); z.append((e1(u),e2(v)))
    z=np.array(z); return dict(kind=kind,c1=i1,like=a1[i1],others=rest(a1,i1),e1=e1(a1),m1=z[:,0].max(),c2=i2,e2=e2(a2),m2=z[:,1].max())
fmt=lambda s:"%-9s A1 class %2d: %.2f, others %.2f, gain %.3f (chance to %.3f)%s | A2 class %2d stands out %.3f (chance to %.3f)%s"%(s["kind"],s["c1"],s["like"],s["others"],s["e1"],s["m1"]," *" if s["e1"]>s["m1"] else "",s["c2"],s["e2"],s["m2"]," *" if s["e2"]>s["m2"] else "")
S={"GOLDEN":dict(TL=(0,376,0,384),TR=(0,376,386,769),BL=(386,674,0,384),BR=(386,674,386,769),strip=(676,769,0,769)),"HARVEST":dict(TL=(138,320,0,373),TR=(2,288,376,700),bottom=(330,626,0,631),bottomright=(330,626,633,700),flag=(2,138,0,373))}
def copies(k,a):
    ok=a[...,0]>=0; out=[]
    for ax,name in ((1,"columns"),(0,"rows")):
        q=sh(a,*((0,1) if ax else (1,0)),-999); o=ok&(q[...,0]>=0)&(np.maximum(a.max(2),q.max(2))>40); d=(np.abs(a-q).max(2)>12)&o; n=o.sum(1-ax); s=np.where(n>=12,d.sum(1-ax)/np.maximum(n,1),np.nan)
        if np.isfinite(s).sum()<20: out.append(name+": too few pairs shown"); continue
        c=np.flatnonzero(s<.02); st=np.diff(c); med=np.nanmedian(s); per=[]
        for p in range(2,61):
            m=[np.nanmean(s[i::p]) for i in range(p) if np.isfinite(s[i::p]).sum()>=3]
            if len(m)>1: per.append((min(m)/max(np.mean(m),1e-6),p,int(np.argmin([np.nanmean(s[i::p]) if np.isfinite(s[i::p]).sum()>=3 else 9 for i in range(p)]))))
        b=min(per); out.append("%s: middle pair differs in %.3f of places, least %.3f; %d copied pairs%s; most alike by period: every %d (place %d) at %.2f of the average"%(name,med,np.nanmin(s),len(c)," (too flat to judge)" if med<.2 else (", at %s%s"%(c[:8].tolist()," steps %d to %d"%(st.min(),st.max()) if len(st) else "") if len(c) else ""),b[1],b[2],b[0]))
    return out
P["HARVEST as saved"]=H
for k,a in P.items():
    print("==",k,a.shape[1],"x",a.shape[0],"shown %.3f"%(a[...,0]>=0).mean()); print("   copies:","\n           ".join(copies(k,a)))
    if k=="HARVEST as saved": continue
    F=fields(a); h,w=F[1].shape; parts={"whole":(0,h,0,w)}; parts.update(S.get(k,{f"tile {i}{j}":(h*i//3,h*(i+1)//3,w*j//3,w*(j+1)//3) for i in range(3) for j in range(3)}))
    for n,(y0,y1,x0,x1) in parts.items():
        G=crop(F,slice(y0,y1),slice(x0,x1)); y,x=np.where(G[3]); y=y+y0;x=x+x0; L=np.bincount((y%2)*2+x%2,minlength=4)
        G=crop(F,slice(y0,y1),slice(x0,x1)); res=[]
        for kind in KIND:
            s=score(G,kind)
            if s: 
                mr,mc=KIND[kind] or (2,2)
                f=lambda c:(((c//mc+y0)%mr)*mc+(c%mc+x0)%mc) if KIND[kind] else (c+y0+x0)%2   # class numbers of the whole picture
                s["c1"],s["c2"]=f(s["c1"]),f(s["c2"]); res.append(s)
        res=[s for s in res if s["e1"]>s["m1"] or s["e2"]>s["m2"]]; res.sort(key=lambda s:-max(s["e1"]-s["m1"],s["e2"]-s["m2"]))
        print("  ",n,"| lone points by (row, column) even-even, even-odd, odd-even, odd-odd:",L.tolist(),"" if res else "| nothing above chance",flush=True)
        for s in res: print("      ",fmt(s))
