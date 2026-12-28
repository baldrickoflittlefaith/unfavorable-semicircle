"""R1 and R2: does the white column at the end make the shared pixel start, and are there color pixels in rows 46 to 91?  python -B rapid_edge.py > rapid_edge.txt  (project folder)"""
import numpy as np, glob
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
rng=np.random.default_rng(4)
R=np.fromfile("viewer/composites/one-offs/rapid.rgb",np.uint8).reshape(-1,3)[1:].reshape(500,500,3)[...,0].astype(float)
def phase(x):
    "the earlier test, unchanged"
    E=np.abs(x[3:]-x[:-3]); q=[]
    for p in range(3): e=E[p:]; e=e[:len(e)//3*3].reshape(-1,3).sum(1); q.append((e**2).sum())
    o=np.argsort(q)[::-1]; return int(o[0]),q[o[0]]/max(q[o[1]],1),E.max()
def tally(rows):
    p=[phase(x) for x in rows]; return np.bincount([a for a,m,e in p if m>=1.3 and e>15],minlength=3)
def dips(B):
    d=np.array([np.abs(B[:,k:]-B[:,:-k]).mean(1) for k in range(1,10)]); f=lambda m:np.array([(m[1]+m[3])/2-m[2],(m[4]+m[6])/2-m[5]])/m.mean(0)
    pt=f(d.mean(1)); i=rng.integers(0,len(B),(5000,len(B))); bs=f(d[:,i].mean(2)); return pt,np.quantile(bs,[.005,.01,.99,.995],axis=1),d.mean(1)
def pictures(n,w=148,rows=46,cols=75,lo=8,hi=40):
    "cuts of held pictures: (rows x cols of the run of numbers, the same in grey, step, lines a row)"
    fs=sorted(f for f in glob.glob("sources/community-wiki/docs/*") if f.lower().endswith((".png",".jpg",".jpeg",".webp"))); out=[]
    for f in rng.permutation(np.repeat(fs,3)):
        if len(out)==n: break
        try: im=Image.open(f).convert("RGB")
        except Exception: continue
        h=round(im.height*w/im.width); k=int(rng.integers(1,4))
        if im.width<w or h<rows+4 or im.width*im.height>4e7: continue
        L=3*w; a=np.asarray(im.resize((w,h),Image.LANCZOS)).astype(float); s=3*int(rng.integers(0,w)); st=int(rng.integers(L))+np.arange(rows)*(k*L+s); 
        if st[-1]+cols>a.size: k=1; st=st[0]+np.arange(rows)*(L+s)
        if st[-1]+cols>a.size:
            if h<2*rows: continue
            s=int(s//6*3) ; st=st[0]+np.arange(rows)*(L+s)
            if st[-1]+cols>a.size: continue
        g=np.repeat(a.mean(2,keepdims=True),3,2); q=[np.array([x[i:i+cols] for i in st]) for x in (a.ravel(),g.ravel())]
        # color must be there at all, and the rows as varied as in the bar
        if not lo<=q[1].std(1).mean()<=hi: continue
        c=np.abs(a-g).mean()
        if c<4: continue
        out.append((np.clip(q[0]+rng.normal(0,1,q[0].shape),0,255),np.clip(q[1]+rng.normal(0,1,q[1].shape),0,255),s,k,f.split("/")[-1]))
    return out
if __name__=="__main__":
    B=R[46:92]
    print("R1. rows 46 to 91, rows with a margin at phase 0, 1, 2"); print("   columns 0 to 75 (as before):",tally(B[:,:76])); a=tally(B[:,:75]); print("   columns 0 to 74:",a); n=a.sum(); print("   99%% of random phases: at most %d of %d at one phase"%(np.quantile([np.bincount(rng.integers(0,3,n),minlength=3).max() for _ in range(9999)],.99),n) if n else "")
    for nm,f in (("read backwards",lambda b:b[:,::-1]),("columns in random order",lambda b:np.array([x[rng.permutation(75)] for x in b]))):
        t=np.zeros(3,int); u=np.zeros(3,int)
        for _ in range(1 if nm[0]=="r" else 50): x=f(B[:,:75]); u+=tally(x); t+=tally(np.c_[x,np.full(len(x),254.)])
        print("   control, %s: with a white column at 75: %s; without: %s"%(nm,t,u))
    print("   white (250 up) in column 74: %d, 75: %d, 76: %d of 46 rows"%tuple((B[:,c]>=250).sum() for c in (74,75,76)))
    print("R2. dips at 3 and 6, 1% and 99% points, D(1..9)")
    for nm,x in (("rows 46 to 91",B[:,:75]),("rows 0 to 22",R[:23,:76])): p,q,d=dips(x); print("  ",nm,np.round(p,3),"1%",np.round(q[1],3),"99%",np.round(q[2],3),"color" if (q[1]>0).all() else "not by the mark",np.round(d,1))
    P=pictures(60); c=[];g=[]
    for a,b,*_ in P:
        for x,l in ((a,c),(b,g)): p,q,_d=dips(x); l.append((p[0],p[1],(q[1]>0).all()))
    c,g=np.array(c),np.array(g); print("   planted %d: color called color %d, grey called color %d; median dip at 3: color %.3f, grey %.3f; quarter of it %.3f; 5%% point of color %.3f"%(len(P),c[:,2].sum(),g[:,2].sum(),np.median(c[:,0]),np.median(g[:,0]),np.median(c[:,0])/4,np.quantile(c[:,0],.05)))
