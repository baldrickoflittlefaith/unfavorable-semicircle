"""R3: the move from row to row in rows 46 to 91 of RAPID's bar, from all pairs of rows up to 12 apart.  python -B rapid_step.py > rapid_step.txt  (project folder)"""
import numpy as np
from rapid_edge import pictures,R,rng,glob,Image
O=12; LS=np.arange(77,601)
def table(B,D,kind):
    "evidence[d-1, move + C - O], in units of its spread for that d; row r+d column c lies on row r column c + move"
    n,C=B.shape; S=np.arange(-(C-O),C-O+1); T=np.zeros((D,len(S)))
    Z=B-B.mean(1,keepdims=True)
    for d in range(1,D+1):
        for j,s in enumerate(S):
            A=Z if kind else B; a,b=(A[d:,:C-s],A[:-d,s:]) if s>=0 else (A[d:,-s:],A[:-d,:C+s])
            if kind: a=a-a.mean(1,keepdims=True); b=b-b.mean(1,keepdims=True); T[d-1,j]=(a*b).sum()/np.sqrt((a*a).sum()*(b*b).sum()+1)*np.sqrt(C-abs(s))
            else: T[d-1,j]=np.mean(-np.abs(a-b).mean(1)/(b.std(1).mean()+a.std(1).mean()+1))*np.sqrt(C-abs(s))
    if not kind:
        w=np.sqrt(C-np.abs(S)); T=(T/w-(T/w).mean(1,keepdims=True))*w
    return (T-T.mean(1,keepdims=True))/(T.std(1,keepdims=True)+1e-9),S
def curve(T,S,L):
    "T(L,s) for all s of one L; a cell may lie at several places when L is short"
    D=len(T); m=S[-1]; s=np.arange(L); t=np.zeros(L); w2=np.zeros(L)
    for d in range(1,D+1):
        p=(d*s)%L; w=1/np.sqrt(d)
        for q in (p,p-L): ok=np.abs(q)<=m; t[ok]+=w*T[d-1,q[ok]+m]; w2[ok]+=w*w
    return np.where(w2>0,t/np.sqrt(np.maximum(w2,1e-9)),0)
def allL(T,S): 
    b=(-9,0,0)
    for L in LS: c=curve(T,S,L); k=int(c.argmax()); b=max(b,(float(c[k]),int(L),k))
    return b
def grey(n):
    "one number a pixel, lines of 80 to 444"
    fs=sorted(f for f in glob.glob("sources/community-wiki/docs/*") if f.lower().endswith((".png",".jpg",".jpeg",".webp"))); out=[]
    for f in rng.permutation(np.repeat(fs,3)):
        if len(out)==n: break
        try: im=Image.open(f).convert("L")
        except Exception: continue
        L=int(rng.integers(80,445)); h=round(im.height*L/im.width)
        if im.width<L or im.width*im.height>4e7: continue
        x=np.asarray(im.resize((L,h),Image.LANCZOS)).astype(float).ravel(); s=int(rng.integers(L)); st=int(rng.integers(L))+np.arange(46)*(L+s)
        if st[-1]+75>len(x): continue
        B=np.array([x[i:i+75] for i in st])
        if 8<=B.std(1).mean()<=40: out.append((np.clip(B+rng.normal(0,1,B.shape),0,255),L,s,f))
    return out
if __name__=="__main__":
    P=pictures(60); P55=[]; best=None
    print("choice of figure and reach, on 60 planted color pictures 148 wide (step right within 1 number)")
    for kind in (0,1):
        for D in (4,8,12):
            ok=0; hit=0
            for a,_,s,k,f in P: T,S=table(a,D,kind); c=curve(T,S,444); b=int(c.argmax()); ok+=min((b-s)%444,(s-b)%444)<=1
            print("   figure",["mean difference","likeness"][kind],"rows up to",D,"apart: right",ok); best=max(best or (0,),(ok,kind,D))
    ok,kind,D=best; ln=lambda B,n:[curve(*table(B[rng.permutation(len(B))],D,kind),444).max() for _ in range(n)]
    print("chosen:",["mean difference","likeness"][kind],D)
    sure=right=0
    for a,_,s,k,f in P: c=curve(*table(a,D,kind),444); b=int(c.argmax()); l=np.quantile(ln(a,100),.99); q=min((b-s)%444,(s-b)%444)<=1; sure+=c[b]>l; right+=q and c[b]>l
    print("planted color: beat 99%% of 100 orders: %d of 60, right among them %d"%(sure,right))
    b0=R[:23,:76]; c=curve(*table(b0,D,kind),444); print("rows 0 to 22 at L 444: best steps",[(int(i),round(float(c[i]),2)) for i in np.argsort(-c)[:5]],"99%% of orders %.2f"%np.quantile(ln(b0,300),.99))
    G=grey(60); gs=gr=g0=0
    for a,L,s,f in G:
        T,S=table(a,D,kind); t,l,q=allL(T,S); true=s if s<=L//2 else s-L; e=q if q<=l//2 else q-l; lk=[allL(*table(a[rng.permutation(46)],D,kind))[0] for _ in range(20)]; r=abs(true-e)<=1 and abs(l-L)<=1; g0+=abs(true-e)<=1; gs+=t>max(lk); gr+=r and t>max(lk)
    print("planted grey, all L: beat 20 orders %d of %d, step and line right among them %d; step right at any line %d"%(gs,len(G),gr,g0))
    B=R[46:92,:75]; T,S=table(B,D,kind); c=curve(T,S,444); print("RAPID rows 46 to 91, L 444: best steps",[(int(i),round(float(c[i]),2)) for i in np.argsort(-c)[:6]],"99%% of 500 orders %.2f; step 55: %.2f, rank %d of 444; steps divisible by 3 only: best"%(np.quantile(ln(B,500),.99),c[55],(c>c[55]).sum()+1),[(int(i),round(float(c[i]),2)) for i in np.argsort(-np.where(np.arange(444)%3==0,c,-9))[:3]])
    lk=[allL(*table(B[rng.permutation(46)],D,kind))[0] for _ in range(100)]; print("   all L: best",allL(T,S),"99%% of 100 orders %.2f, median %.2f"%(np.quantile(lk,.99),np.median(lk)))
    z=S[-1]; lk=np.array([table(B[rng.permutation(46)],D,kind)[0][0] for _ in range(500)]); print("   next row directly below (move 0): %.2f, 99%% of orders %.2f; best move for neighbors %d: %.2f, 99%% of orders at the best move %.2f"%(T[0,z],np.quantile(lk[:,z],.99),S[T[0].argmax()],T[0].max(),np.quantile(lk.max(1),.99)))
    # nearest neighbors in brightness: is the order of the rows itself meaningful?
    m=B.mean(1); r=np.corrcoef(m[1:],m[:-1])[0,1]; q=[np.corrcoef(x[1:],x[:-1])[0,1] for x in (rng.permutation(m) for _ in range(2000))]; print("   mean brightness of neighboring rows, likeness %.2f (99%% of orders %.2f)"%(r,np.quantile(q,.99)))
