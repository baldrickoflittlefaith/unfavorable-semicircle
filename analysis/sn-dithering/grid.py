"Check 3, and the ordered part of 2. python -B analysis/sn-dithering/grid.py"
from load import *
from family import sm,main2
from collections import defaultdict
rng=np.random.default_rng(3)
def maps(n):
    d=S[n];r=d["red"];lo,hi=main2(r);M={"red":r.astype(float),"dark dots":(r<=(lo+hi)/2).astype(float)}
    for k,q in (("green 0","g0"),("blue 0","b0")):
        if d[q].std()>0:M[k]=d[q].astype(float)
    return M
def period(m,ax,b,top):
    h,w=m.shape;d=m-sm(m,4.);sq=np.random.default_rng(1).permutation(-(-h//b)*-(-w//b)).reshape(-(-h//b),-(-w//b))%2==0;D=[]
    for i,y in enumerate(range(0,h,b)):
        for j,x in enumerate(range(0,w,b)):
            c=d[y:y+b,x:x+b];D.append((sq[i,j],x if ax else y,c.sum(1-ax),c.shape[1-ax]))
    def score(p,sh):
        A=np.zeros((2,p));N=np.zeros((2,p))
        for (f,o,c,n),k in zip(D,sh):
            i=(np.arange(len(c))+o+k)%p;np.add.at(A[int(f)],i,c);np.add.at(N[int(f)],i,n)
        A/=np.maximum(N,1);return (A[0]*A[1]).sum()/(np.sqrt((A[0]**2).sum()*(A[1]**2).sum())+1e-12),A.mean(0).std()
    out=[]
    for p in range(2,top+1):
        r,sw=score(p,[0]*len(D))
        if r>.5 and r>max(score(p,rng.integers(0,p,len(D)))[0] for _ in range(200)): out.append((p,round(float(r),2),round(float(sw),3)))
    return sorted(out,key=lambda t:-t[2])
def lags(m):
    d=m-sm(m,4.);H=len(m)//2;R=[]
    for q in (d,d[:H],d[H:]):
        R.append([[(q[:,k:]*q[:,:-k]).mean()/q.var() for k in range(1,17)],[(q[k:]*q[:-k]).mean()/q.var() for k in range(1,17)]])
    return np.array(R)
def spec(c):
    c=c-c.mean();f=np.arange(2049)/4096;F=np.abs(np.fft.rfft(c,4096));F[f<1/70]=0;null=max(np.abs(np.fft.rfft(rng.permutation(c),4096))[f>=1/70].max() for _ in range(200));i=F.argmax();return 1/f[i],F[i]/null
if __name__=="__main__":
    np.set_printoptions(precision=2,suppress=True,linewidth=220)
    for n in S:
        M=maps(n);b,top=(32,64) if n=="BELT" else (16,24);r=S[n]["red"];print("==",n)
        for k,m in M.items():
            v=m/38 if k=="red" else m
            for ax,a in ((1,"across"),(0,"down")): print(f"  {k}, {a}: periods that pass (period, halves agree, swing of the share):",period(v,ax,b,top)[:8])
            L=lags(m)
            for j,a in enumerate(("across","down")): print(f"  {k}, {a}: with itself 1..16 away",L[0,j],"| better than 1 away by 0.02+ in both halves:",[p+1 for p in range(1,16) if (L[1:,j,p]-L[1:,j,0]>=.02).all()])
            d=v-sm(v,4.);h,w=v.shape;g=lambda z:np.array([z[i::2,j::2].mean() for i in(0,1) for j in(0,1)]);e=g(d);Z=[]
            for _ in range(200):
                z=d.copy()
                for y in range(0,h-b+1,b):
                    for x in range(0,w-b+1,b): z[y:y+b,x:x+b]=np.roll(d[y:y+b,x:x+b],tuple(rng.integers(0,2,2)),(0,1))
                Z.append(g(z).std())
            print(f"  {k}: 2 x 2 places, means {g(v).round(3)}, less smooth {e.round(4)}; spread {e.std():.4f}, highest of 200 slides {max(Z):.4f}")
        com=np.bincount(r.ravel()).argmax()
        for ax,a in ((1,"columns"),(0,"rows")):
            A=np.moveaxis(r,ax,0);act=(A[1:]!=com)|(A[:-1]!=com);dif=(A[1:]!=A[:-1]);cnt=act.sum(1);sh=np.where(cnt>=30,(dif&act).sum(1)/np.maximum(cnt,1),np.nan);o=np.argsort(np.where(np.isnan(sh),9,sh))[:6]
            print(f"  {a}: with enough places {np.isfinite(sh).sum()} of {len(sh)}; copies (1% or less differ): {int((sh<=.01).sum())}; most alike:",[(int(i),int(i)+1,round(float(sh[i]),2)) for i in o])
            for t,f in (("step",lambda B:np.abs(np.diff(B,axis=0)).mean(1)),("bend",lambda B:np.abs(B[1:-1]-(B[2:]+B[:-2])/2).mean(1))):
                B=A.astype(float);H=B.shape[1]//2;print(f"     {t}: strongest period, times highest shuffle: whole %.2f (%.2f) | halves %.2f (%.2f), %.2f (%.2f)"%(*spec(f(B)),*spec(f(B[:,:H])),*spec(f(B[:,H:]))))
