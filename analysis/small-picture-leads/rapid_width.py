"""Question 1: width of the picture in rows 0 to 22 of RAPID's bar, from rows two or more apart only.  python -B rapid_width.py > rapid_width.txt   (project folder)"""
import numpy as np, glob
from PIL import Image
rng=np.random.default_rng(11); STEP=55; N=23; C=76
R=np.fromfile("viewer/composites/one-offs/rapid.rgb",np.uint8).reshape(-1,3)[1:].reshape(500,500,3)[...,0].astype(np.float32)
LS=np.arange(77,1601); S=np.arange(-64,65); D=np.arange(2,21)
def table(B):
    "M[d,s], both centered; row r+d column c lies on row r column c+s"
    M=np.full((len(D),len(S)),np.nan)
    for i,d in enumerate(D):
        for j,s in enumerate(S):
            a,b=(B[d:,:C-s],B[:-d,s:]) if s>=0 else (B[d:,-s:],B[:-d,:C+s]); M[i,j]=np.abs(a-b).mean()
    M=M-M.mean(1,keepdims=True); M=M-M.mean(0,keepdims=True); return -M
W=np.array([[(C-abs(s))*(N-d) for s in S] for d in D],float)
def cells(start,L):
    "start[d] = numbers from a row to the row d below, whole lines left out"
    s=start[:,None]%L; o=np.zeros((len(D),len(S)),bool); m=(S[None]-s)%L==0; o|=m; return o
def curve(M,steps):
    t=np.empty(len(LS))
    for k,L in enumerate(LS):
        o=cells(steps,L); w=W[o]; t[k]=(M[o]*w).sum()/w.sum()*np.sqrt(w.sum()) if len(w) else 0
    return t
def fam(a,b): return a%b==0 or b%a==0
def name(M):
    t=curve(M,STEP*D); o=np.argsort(-t); b=LS[o[0]]; nx=next(k for k in o[1:] if not fam(LS[k],b)); return b,t[o[0]],t[o[0]]-t[nx],o,t
if __name__=="__main__":
    B=R[:N,:C]; M=table(B); b,top,lead,o,t=name(M)
    luck=np.array([curve(M,rng.integers(0,1600,len(D))).max() for _ in range(1000)])
    print("RAPID best L:",[(int(LS[k]),round(float(t[k]),1)) for k in o[:12]]); print("  lead over the next unrelated L %.1f; luck: median %.1f, 99%% %.1f; share of luck as high %.3f"%(lead,np.median(luck),np.quantile(luck,.99),(luck>=top).mean()))
    for L in (222,224,444,445,448,888): print("  L %d: T %.1f, rank %d; places (rows apart, move):"%(L,t[LS==L][0],int((t>t[LS==L][0]).sum())+1),[(int(D[i]),int(S[j]),round(float(M[i,j]),1)) for i,j in zip(*np.where(cells(STEP*D,L)))])
    e=cells(STEP*D,222)&~cells(STEP*D,444); f=lambda o:(M[o]*W[o]).sum()/W[o].sum()
    sh=[f(np.array([np.roll(e[i],rng.integers(len(S))) for i in range(len(D))])) for _ in range(1000)]; s2=[f(np.array([np.roll(cells(STEP*D,444)[i],rng.integers(len(S))) for i in range(len(D))])) for _ in range(1000)]
    print("  places of 222 that 444 lacks: %.2f (99%% of random places %.2f); places of 444: %.2f (99%% %.2f)"%(f(e),np.quantile(sh,.99),f(cells(STEP*D,444)),np.quantile(s2,.99)))
    w=[(np.abs(B[:,L:]-B[:,:-L]).mean(),L) for L in range(1,65)]; print("  each row against itself, best moves:",[(L,round(float(v),1)) for v,L in sorted(w)[:8]],"median %.1f"%np.median([v for v,_ in w]))
    # planted
    fs=sorted(glob.glob("sources/community-wiki/docs/*.png")+glob.glob("sources/community-wiki/docs/*.jpg")); ok=0; right=[]; wrong=[]; n=0
    for f_ in rng.permutation(fs):
        if n==40: break
        try: im=Image.open(f_).convert("RGB")
        except Exception: continue
        w=int(rng.choice([74,100,128,148,200])); k=int(rng.integers(1,3)); h=round(im.height*w/im.width)
        if h<k*N+6 or im.width<w: continue
        a=np.asarray(im.resize((w,h),Image.LANCZOS)).astype(float); y=int(rng.integers(0,h-k*N-5)); x=a[y:].ravel(); L=3*w; p=int(rng.integers(L)); st=p+np.arange(N)*(k*L+STEP)
        if st[-1]+C>len(x): continue
        P=np.array([x[i:i+C] for i in st]); 
        if P.std()<12: continue
        P=np.clip(P+rng.normal(0,1,P.shape),1,254).astype(np.float32); d1=[(np.abs(P[1:,:C-s]-P[:-1,s:]).mean() if s>=0 else np.abs(P[1:,-s:]-P[:-1,:C+s]).mean()) for s in range(-64,65)]
        bb,tt,ld,_,cu=name(table(P)); g=bb==L; ok+=g; n+=1; (right if g else wrong).append(ld); print("  planted %-44s width %3d, %d line(s) a row: named %d (%.1f, lead %.1f), true L is rank %d; step 55 rank %d of 129%s"%(f_.split("/")[-1][:44],w,k,bb,tt,ld,(cu>cu[LS==L][0]).sum()+1,(np.array(d1)<d1[119]).sum()+1," RIGHT" if g else ""))
    print("planted: right %d of %d; leads when right %s; when wrong %s"%(ok,n,np.round(np.sort(right),1).tolist(),np.round(np.sort(wrong),1).tolist()))
