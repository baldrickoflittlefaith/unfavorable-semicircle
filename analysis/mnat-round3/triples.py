"""1c, 1d, 1e: does one generator run on through a series?  In .NET's Random each number is the one 55 before minus the one 34 before; in glibc's the sum of those 3 and 31 before.
For numbers read coarsely as angles, e(a)*conj(e(b))*e(c) then points one way at the right distances.  All triples of fields, all distances up to 60 clips.
Use: python3 -B triples.py > triples.txt"""
import sys,numpy as np; sys.path.insert(0,"analysis/mnat-round3"); from net import run,M
g=np.random.default_rng(5); D=60; e=lambda u:np.exp(2j*np.pi*u)
def search(F,name,lab,shifts=D):
    """F: fields x clips of angles (0 where missing).  length of the mean arrow times root n, for every triple"""
    F=np.asarray(F,np.complex64); f,n=F.shape; m=(np.abs(F)>0).astype(np.float32); L=2*int(2**np.ceil(np.log2(n+D))) if n<200000 else 0; L=int(2**np.ceil(np.log2(n+D))); H=np.fft.fft(F,L); Hm=np.fft.rfft(m,L); best=[]; tot=0
    for a in range(f):
        for b in range(f):
            for i in range(shifts+1):
                p=np.zeros(n,np.complex64); p[i:]=F[a,i:]*F[b,:n-i].conj(); pm=np.abs(p).astype(np.float32); X=np.fft.fft(p,L); Xm=np.fft.rfft(pm,L)
                for c in range(f):
                    N=np.fft.irfft(Xm*Hm[c].conj(),L)[:shifts+1].round()
                    for sg in (0,1):               # .NET: a - b + c ; glibc: a - b - c
                        T=np.fft.ifft(X*H[c])[:0] if 0 else (np.fft.ifft(X*np.fft.fft(F[c].conj(),L).conj())[:shifts+1] if sg==0 else np.fft.ifft(X*H[c].conj())[:shifts+1])
                        # correlation sum_t p[t]*w[t-j]: for sg 0 w=F[c] (conj of fft of conj), for sg 1 w=conj F[c]
                        s=np.abs(T)/np.sqrt(np.maximum(N,30))
                        for j in range(shifts+1):
                            if (a==b and i==0) or (sg==1 and a==c and j==0) or (sg==0 and b==c and i==j): continue   # the same number twice
                            tot+=1; best.append((s[j],lab[a],i,lab[b],j,lab[c],".NET" if sg==0 else "glibc",int(N[j])))
                best=sorted(best,key=lambda x:-x[0])[:3]
    print(f"{name}: {n} clips, {tot} triples, luck reaches about {np.sqrt(np.log(tot)):.1f}; highest",[(round(float(x[0]),1),)+x[1:] for x in best[:2]],flush=True); return best[0][0]
def made(n,d,lost,Q,seed=77):                              # a made series: d numbers for each clip, fields 0.., some clips lost
    u=(run(seed,n*d)/M).astype(float).reshape(n,d)[:,:len(Q)]; u=u[g.random(n)>lost]; return e(((u*Q).astype(int)+.5)/Q).T
if __name__=="__main__":
    z=np.load("analysis/layout/tab.npz"); s=z["season"]; al1="0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"; al2="ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
    lab=["title","column","row","letter 0-Z","letter A-9"]
    for d,n,lost in ((4,5000,.2),(7,5000,.2),(13,1000,.1),(25,1000,.1)): search(made(n,d,lost,[1000000,50,50,36]),f"planted, {d} numbers a clip, {lost} lost",lab)
    q=s<26; ang=lambda v,ok:np.where(ok,e(v),0)
    T=ang((z["num"]+.5)/1e6,z["num"]>=0); ok=z["depth"]>12; X=ang((z["dx"]+.5)/50,ok); Y=ang((z["dy"]+.5)/50,ok); ch=z["ch"]
    L1,L2=(ang(np.array([(a.find(c)+.5)/36 if len(c)==1 else 0 for c in ch]),np.array([len(c)==1 for c in ch])) for a in (al1,al2))
    for k in range(1,18):
        i=np.flatnonzero(s==k)
        if len(i)<200: continue
        search(np.array([T,X,Y,L1,L2])[:,i],f"season {k}",lab)
    N="".join(open("transcripts/nil.txt",encoding="utf-8").read().split()); 
    for nm,a in (("0-Z",al1),("A-9",al2)): v=np.array([a.find(c) for c in N]); search([ang((v+.5)/36,v>=0)],f"NIL letters {nm}",["letter"])
    import csv; B={}
    for r in csv.DictReader(open("transcripts/brill.csv",encoding="utf-8")): B[int(r["number"])]=r[[k for k in r if "trans" in k or "char" in k][0]]
    n=max(k for k in B if k<30000)+1
    for nm,a in (("0-Z",al1),("A-9",al2)): v=np.array([a.find(B.get(k,"-") or "-") if len(B.get(k,"-"))==1 else -1 for k in range(n)]); search([ang((v+.5)/36,v>=0)],f"BRILL letters {nm}",["letter"])
