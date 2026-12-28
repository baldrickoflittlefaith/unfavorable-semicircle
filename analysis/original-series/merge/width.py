"""Row width with videos missing. Run: nice python3 -I analysis/original-series/merge/width.py controls|season7 > analysis/original-series/merge/controls.txt|season7.txt
Score: how alike are videos l places apart, against l a little shorter and longer, for dips 5, 11, 21 and 33 places wide.
Each score is put in units of its own spread over shuffles (blocks of 6 and of 30 videos). Best = highest over all distances and dip sizes. A distance l means a row of l / share kept.
controls: nine known pictures, shrunk to rows of W and 12,600 pixels, 56% kept at random, put out of order as much as 7b is, then the same test. Also with no loss, and with no disorder."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); sys.path.insert(0,H+"/../parts")
import numpy as np
KEEP=.564; SC=(2,5,10,16); LO,HI=12,400
def curve(x,top,pos=None):
    x=x.astype(np.float32); v=2*x.var(0).sum()+1e-9
    if pos is None: return np.array([np.nan]+[np.minimum(((x[l:]-x[:-l])**2).sum(1),v).mean() for l in range(1,top+1)])/v
    n=pos[-1]+1; X=np.zeros((n,3),np.float32); k=np.zeros(n,np.float32); X[pos]=x; k[pos]=1; o=[np.nan]
    for l in range(1,top+1): w=k[l:]*k[:-l]; o.append((np.minimum(((X[l:]-X[:-l])**2).sum(1),v)*w).sum()/max(1,w.sum()))
    return np.array(o)/v
def dips(c,lo,hi):
    s=np.r_[0,np.cumsum(np.nan_to_num(c))]; L=np.arange(lo,hi+1); out=[]
    for w in SC:
        a,b=L-w,L+w+1; mid=(s[b]-s[a])/(2*w+1); l0=np.maximum(1,a-w-1); r1=np.minimum(len(c),b+w+1); d=.5*((s[a]-s[l0])/np.maximum(1,a-l0)+(s[r1]-s[b])/np.maximum(1,r1-b))-mid; d[a-l0<max(1,w//2)]=np.nan; out.append(d)
    return L,np.array(out)
def shuf(x,b,rng): q=[x[i:i+b] for i in range(0,len(x),b)]; return np.concatenate([q[i] for i in rng.permutation(len(q))])
def test(x,lo,hi,rng,N=100,cur=None):
    """best distance, its score, the harder luck of the two shuffles, and the scores by distance"""
    cur=cur or (lambda y:curve(y,hi+50)); L,d=dips(cur(x),lo,hi); luck=0; Z=None
    for b in (6,30):
        S=np.array([dips(cur(shuf(x,b,rng)),lo,hi)[1] for _ in range(N)]); m,sd=S.mean(0),S.std(0)+1e-12; z=(d-m)/sd; t=np.nanmax((S-m)/sd,(1,2)); p=np.mean(t>=np.nanmax(z)); Z=z if Z is None else np.fmin(Z,z); luck=max(luck,p)
    q=np.nanmax(np.where(np.isnan(Z),-99,Z),0); return int(L[q.argmax()]),float(q.max()),luck,L,q
def residuals():
    import contextlib,io
    from clock import pairs,K; from overlap import curve as path
    o={}
    for k in ("file time","earlier of the two"): a,b,p=pairs(K[k],K[k]); o[k]=(p[:,1]-path(p)[p[:,0]])*.71
    return o
def disorder(x,res,rng): return x[np.argsort(np.arange(len(x))+rng.choice(res,len(x)),kind="stable")]
def controls():
    from PIL import Image; rng=np.random.default_rng(7); D="viewer/composites/one-offs/"; P={}
    G="analysis/pictures-study/gallery/"
    for n in ("brother-512x512","clean-512x512","dual-769x769","harvest-750x700","lock-relock-250x250","rapid-500","stem-1000x1000","fond-200x228","broad-1000-rows-filled"): P[n]=Image.open(G+n+".png").convert("RGB")
    import io,contextlib
    with contextlib.redirect_stdout(io.StringIO()): res=residuals()["file time"]
    lo,hi=7,226; Ws=(30,50,70,85,100,125,140,170,200,250,300,400); T={}; print("found = best distance within 6% of the true one (and 2 places), luck 1% or less"); tot=0
    for mode in ("whole and in order","lost, in order","lost and out of order"):
        for W in Ws:
            hit=0; o=[]
            for n,im in P.items():
                h=12600//W; w0,h0=im.size; r=W/h   # crop to the shape needed, then shrink
                cw,ch=(w0,int(w0/r)) if w0/r<=h0 else (int(h0*r),h0); x0,y0=(w0-cw)//2,(h0-ch)//2; x=np.asarray(im.crop((x0,y0,x0+cw,y0+ch)).resize((W,h),Image.BOX),float).reshape(-1,3); keep=1 if mode[0]=="w" else KEEP
                x=x[rng.random(len(x))<keep]; 
                if "out" in mode: x=disorder(x,res,rng)
                a,z,p,*_=test(x,lo if keep<1 else 12,hi if keep<1 else 400,rng,N=40) if 1 else 0; ok=p<=.01 and abs(a/keep-W)<=max(2/keep,.06*W); mult=p<=.01 and not ok; hit+=ok; tot+=1; o.append(f"{n.split('-')[0]} {a/keep:.0f}{'*' if ok else '!' if mult else ''}")
            T[mode,W]=hit; print(f"{mode}, rows of {W}: found {hit} of {len(P)}. Best: {', '.join(o)}   (* found, ! clear but wrong)",flush=True)
    print("cases",tot)
def positions(n,keep,rng,pause=None):
    """places in the whole picture, with lost videos drawn at random. With pauses: more are lost where the pause was longer"""
    if pause is None: g=rng.geometric(keep,n)
    else: m=np.minimum(pause,300)/np.minimum(pause,300).mean(); g=1+rng.poisson(m*(1/keep-1))
    return np.cumsum(g)-1
def opening():
    import csv; rng=np.random.default_rng(5); x=np.array([[int(r["colour"][i:i+2],16) for i in (0,2,4)] for r in csv.DictReader(open(H+"/merged.tsv"),delimiter="\t")],float)
    a,z,p,L,q=test(x,10,150,rng,N=400,cur=lambda y:curve(y,200)); i=[j for j in np.argsort(-q) if q[j]==q[max(0,j-4):j+5].max()][:6]
    print(f"merged opening, {len(x)} pixels: best distance {a} (strength {z:.1f}, luck {p:.1%}); next "+", ".join(f"{L[j]} ({q[j]:.1f})" for j in i[1:])+f". About 79% of its pixels are there, so a row would be about a quarter longer")
def season7():
    import io,contextlib
    with contextlib.redirect_stdout(io.StringIO()):
        from common import load; from clock import K
    rng=np.random.default_rng(77); R=[r for r in load()[0] if r["season"]==7][270:]
    for k in ("file time","earlier of the two"):
        Q=sorted(R,key=K[k]); x=np.array([r["rgb"] for r in Q],float); t=np.array([K[k](r) for r in Q],float); pz=np.maximum(0,np.r_[10,np.diff(t)]); half=len(x)//2
        print(f"\n== order: {k}")
        for nm,y in (("all of 7b",x),("first half",x[:half]),("second half",x[half:])):
            a,z,p,L,q=test(y,7,226,rng,N=200); i=[j for j in np.argsort(-q) if q[j]==q[max(0,j-4):j+5].max()][:6]
            print(f"{nm}: best distance {a} (strength {z:.1f}, luck {p:.1%}), a row of {a/KEEP:.0f} ({a/.66:.0f} to {a/.47:.0f}). Next: "+", ".join(f"{L[j]}={L[j]/KEEP:.0f} ({q[j]:.1f})" for j in i[1:]),flush=True)
        for rule,pa in (("random gaps",None),("gaps follow the pauses",pz)):
            for keep in (.47,.564,.66):
                E=[positions(len(x),keep,rng,pa) for _ in range(34)]; c=[curve(x,440,p) for p in E]
                S=np.array([dips(curve(shuf(x,b,rng),440,p),LO,HI)[1] for b in (6,30) for p in E[:20]]); m,sd=S.mean(0),S.std(0)+1e-12; b=[]
                for u in c: L,d=dips(u,LO,HI); q=np.nanmax(np.nan_to_num((d-m)/sd,nan=-9),0); b.append(int(L[q.argmax()]))
                mc=dips(np.mean(c,0),LO,HI)[1]; sb=[]; b=np.array(b); w=max(range(LO,HI+1),key=lambda v:(abs(b-v)<=2).sum()); print(f"{rule}, {keep:.0%} kept: commonest best width {w} within 2 in {(abs(b-w)<=2).mean():.0%} of {len(b)} draws, within 10 in {(abs(b-w)<=10).mean():.0%}; middle half of the draws {np.percentile(b,25):.0f} to {np.percentile(b,75):.0f}",flush=True)
if __name__=="__main__": globals()[sys.argv[1]]()
