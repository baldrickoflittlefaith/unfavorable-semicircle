"T9: the exact level, its rivals, and HARVEST.   nice PY -B analysis/woven-rule/t9.py > analysis/woven-rule/t9.txt"
from t2 import *
def lv(a): a=np.round(a); return np.where(a==128,1,np.where(a>=250,2,np.where(a<17,0,3)))
def sh(a,b=32):
    s=a.shape[:2]; y,x=np.mgrid[:s[0],:s[1]]; w=s[1]//b+1; i=(y//b)*w+x//b; c=cls(s); q=lv(a); k=q[...,0]*16+q[...,1]*4+q[...,2]; n=i.max()+1; h=[np.bincount((i*64+k)[m],minlength=n*64).reshape(n,64).astype(float) for m in (c==0,c==3,(c==1)|(c==2),c<3)]; ok=h[1].sum(1)>=60; bl=np.arange(n); return [(v/np.maximum(v.sum(1,keepdims=True),1))[ok] for v in h],((bl//w+bl%w)%2)[ok]
R4=list(itertools.product(range(4),repeat=4)); L=["0","128","255","other"]
def m4(m): M=np.zeros((64,64)); t=np.arange(64); M[t,np.array(m)[t//16]*16+np.array(m)[t//4%4]*4+np.array(m)[t%4]]=1; return M
M4=[m4(m) for m in R4]; say=lambda m:", ".join(f"{L[i]}->{L[j]}" for i,j in enumerate(m) if i!=j) or "nothing changes"
def boot(a,f,n=200):
    s=a.shape[:2]; y,x=np.mgrid[:s[0],:s[1]]; b=(y//32)*100+x//32; c=cls(s); u=np.unique(b); q=f(a); F=np.array([[q[(b==i)&(c<3)].sum(),((b==i)&(c<3)).sum(),q[(b==i)&(c==3)].sum(),((b==i)&(c==3)).sum()] for i in u]); g=lambda F:(F[:,0].sum()/F[:,1].sum(),F[:,2].sum()/F[:,3].sum()); p=g(F); z=np.std([np.subtract(*g(F[rng.integers(0,len(u),len(u))])) for _ in range(n)]); return p[0],p[1],z
if __name__=="__main__":
    T,B,Hv=get("GOLDEN top left"),get("GOLDEN bottom right"),get("HARVEST top left"); part={"top left":T,"top left, rows 0-127":T[:128],"top left, rows 128-375":T[128:],"bottom right, rows 0-159":B[:160],"bottom right, rows 160-287":B[160:],"bottom left":get("GOLDEN bottom left")}
    print("a) EXACT LEVEL, 256 rules")
    for n,a in part.items():
        (A,D,BC,F),k=sh(a); raw,fl=tv(F,D).mean(),tv(BC,A).mean(); e=np.zeros(len(D)); o=[]
        for f in (0,1): s=[tv(F[k==f]@M,D[k==f]).mean() for M in M4]; i=int(np.argmin(s)); o.append(say(R4[i])); e[k!=f]=tv(F[k!=f]@M4[i],D[k!=f])
        print(f"{n} | raw {raw:.4f} | rule {e.mean():.4f} | floor {fl:.4f} | gap closed {(raw-e.mean())/(raw-fl):.2f} | {o[0]} ; {o[1]}")
    print("b) RIVALS: share of channel values in the first, in the second, error of the difference")
    for n,a in part.items():
        if n=="top left": continue
        for ch,cn in enumerate(("red","green","blue")):
            f=[boot(a[...,ch],t) for t in (lambda q:q==128,lambda q:q>=250,lambda q:(q>=48)&(q<128),lambda q:(q>128)&(q<250))]; w=f[0][0]-f[0][1]
            print(f"{n}, {cn} | exactly 128: %.4f %.4f (%.4f) | 250 and over: %.4f %.4f (%.4f), if dithered again it would be %.4f | 48 to 127: %.4f %.4f (%.4f) | 129 to 249: %.4f %.4f (%.4f)"%(*f[0],*f[1],f[1][0]+w*128/255,*f[2],*f[3]))
    print("c) KEPT: pixels with an exact 128 in the second / expected from the first, by block")
    for n,a in (("top left",T),("bottom right",B)):
        q=(a==128).any(2); c=cls(q.shape); print(n)
        for r in range(0,q.shape[0],32): print("  "," ".join("%3d/%-3d"%(q[r:r+32,x:x+32][c[r:r+32,x:x+32]==3].sum(),round(q[r:r+32,x:x+32][c[r:r+32,x:x+32]<3].sum()/3)) for x in range(0,q.shape[1],32)))
        z=[(q[r:r+4][c[r:r+4]==3].sum(),q[r:r+4][c[r:r+4]<3].sum()/3) for r in range(0,q.shape[0],4)]; print("   by 4 rows, kept/expected:"," ".join("%d:%d/%.0f"%(4*i,u,v) for i,(u,v) in enumerate(z)))
    print("d) HARVEST"); nf=noflag(); V=[v[...,3] for v in fields(Hv,3)]; 
    for t,i,j in (("first, second",0,3),("B, C",1,2),("A, B",0,1)): u,v=V[i][nf],V[j][nf]; print(f"{t}: lit in the one, black in the other {((u>.5)&(v<.1)).mean():.4f}; the other way {((v>.5)&(u<.1)).mean():.4f}; both lit {((u>.5)&(v>.5)).mean():.4f}")
    c=cls(Hv.shape[:2]); add=(V[0]<.02)&(V[1]<.02)&(V[2]<.02)&nf; print("where the first is wholly black (all three classes under 0.02 lit): places %d, of them second over 0.5 lit: %.3f"%(add.sum(),(V[3][add]>.5).mean()))
    for mv in (0,8,16,24,32):
        a=Hv.copy(); r=Hv.copy(); r[~nf]=0; a[c==3]=np.roll(r,mv,1)[c==3]; a[(~nf)]=0; t4(f"HARVEST, second moved {mv}",a,nf,trees=False)
    both=(V[0]>.6)&(V[3]>.6)&nf; print("both lit:",both.sum(),"places"); t4("HARVEST where both are lit",Hv,both)
    f=Hv[40:136,38:150]; d=np.abs(f[1::2,1:-2:2]-f[1::2,2:-1:2]).max(2); e=np.abs(f[1::2,0:-2:2]-f[1::2,2::2]).max(2); g=np.abs(f[1::2,1:-2:2]-f[0::2,1:-2:2]).max(2); e2=np.abs(f[0::2,0:-2:2]-f[0::2,1:-1:2]).max(2)
    print("rectangle: middle and 95%% difference, second beside first in the same row %.0f %.0f; first beside first (two apart) %.0f %.0f; first beside first (A, B) %.0f %.0f; second against the row above %.0f %.0f"%sum([(np.median(q),np.percentile(q,95)) for q in (d,e,e2,g)],()))
