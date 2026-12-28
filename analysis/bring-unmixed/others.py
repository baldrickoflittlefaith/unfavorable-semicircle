"""Other pictures of known size: laid over themselves turned or mirrored about their own middle   -> others.txt, others.tsv"""
import sys; sys.path[:0]=["analysis/bring-unmixed","analysis/turned"]
import numpy as np, pictures; from scipy.ndimage import gaussian_filter as G
A=pictures.pictures(); N=["LEE","SQEN, halves swapped","RESQEN, halves swapped","RELOCK","GEN","COEF","FORM","FMI","REVI","CAB","EL","RIA","MUL","SN BROTHER","SN RATE","SN BELT"]; rng=np.random.default_rng(3)
OPS={"half turn":lambda a:a[::-1,::-1],"left-right":lambda a:a[:,::-1],"up-down":lambda a:a[::-1]}; SQ={"quarter turn":lambda a:np.rot90(a),"diagonal":lambda a:a.swapaxes(0,1),"other diagonal":lambda a:np.rot90(a,2).swapaxes(0,1)}
def less(b,s): ok=np.isfinite(b); f=np.where(ok,b,0); return np.where(ok,b-G(f,s)/np.maximum(G(ok.astype(float),s),1e-3),0),ok.astype(float)
def test(a):
    h,w=a.shape[:2]; s=4 if min(h,w)>=60 else 2; z,k=less(a.max(2) if a.ndim==3 else a,s); q=min(12,max(4,min(h,w)//4)); y,x=np.mgrid[:h,:w].astype(float); best=[]
    for n,f in {**OPS,**(SQ if h==w else {})}.items():
        t,tk,ty,tx=f(z),f(k),f(y),f(x); near=[];far=[]
        for dy in range(-q,q+1):
            for dx in range(-q,q+1):
                m=max(abs(dy),abs(dx))
                if m==2: continue
                S=lambda v:v[max(0,-dy):h-max(0,dy),max(0,-dx):w-max(0,dx)]; T=lambda v:v[max(0,dy):h-max(0,-dy),max(0,dx):w-max(0,-dx)]
                u=(S(k)*T(tk)>0)&(np.maximum(abs(S(y)-T(ty)),abs(S(x)-T(tx)))>2); c=int(u.sum())
                if c<100: continue
                p,r=S(z)[u],T(t)[u]; d=p.std()*r.std(); l=float(((p-p.mean())*(r-r.mean())).mean()/d) if d>0 else 0; (near if m<=1 else far).append((l*c**.5,round(l,3),(dy,dx)))
        if near and far: a1,b1=max(near),max(far); best.append((a1[0]>=4 and a1[0]>=1.25*b1[0],round(a1[0],1),a1[1],a1[2],n,round(b1[0],1)))
    return sorted(best,reverse=True)
out=open("analysis/bring-unmixed/others.tsv","w"); print("picture","size","found","height","likeness","move","kind","highest other move","control 0.81/0.19","control 0.41/0.59","control whole",sep="\t",file=out)
for n in N:
    a=A[n].astype(float); R=test(a); r=R[0]; ops={**OPS,**(SQ if a.shape[0]==a.shape[1] else {})}; C=[]
    for w in (.81,.41,0):
        g=0
        for _ in range(8 if a.size<9e5 else 4):
            kd=list(ops)[rng.integers(len(ops))]; c=ops[kd](a); m=(rng.random(a.shape[:2])<.5)&np.isfinite(c[...,0]); b=a.copy(); b[m]=np.where(np.isfinite(a[m]),w*a[m]+(1-w)*c[m],np.nan); g+=any(q[0] and q[4]==kd for q in test(b))
        C.append(f"{g} of {8 if a.size<9e5 else 4}")
    print(n,"%d x %d"%a.shape[:2],"yes" if r[0] else "no",*r[1:],*C,sep="\t",file=out,flush=True); print(n,a.shape[:2],"found:",[q[1:] for q in R if q[0]],"best",r[1:],"controls",C,flush=True)
