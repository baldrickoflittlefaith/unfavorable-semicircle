"""L2 and L3: sharpening undone in the even and the odd rows, and a search for each half.  python -uB loyal_search.py WORK > loyal_search.txt"""
import sys, multiprocessing as mp
from loyal_lib import *
from scipy.fft import rfft2,irfft2,next_fast_len
rng=np.random.default_rng(5); WORK=sys.argv[1]; t=like(Q)
H=held(); H={k:v for k,v in H.items() if "LOYAL" not in k and min(v.shape[:2])>=60}; D_=docs(128,500); D_={k:v for k,v in D_.items() if "loyal" not in k.lower()}; P={**H,**D_}
big=[k for k in P if min(P[k].shape[:2])>=128]; perm=rng.permutation(len(big)); out_=[big[i] for i in perm[:60]]; A_=[big[i] for i in perm[60:60+(len(big)-60)//2]]; B_=[big[i] for i in perm[60+(len(big)-60)//2:]]
print("pictures: %d composites and panels, %d of the community wiki; %d left out of the list for the luck runs"%(len(H),len(D_),len(out_)),flush=True)
def cases(names,n):
    p={k:P[k] for k in names}; o=[]
    while len(o)<n:
        c=make("two",p,rng)
        if (np.abs(like(c[0])-t)<=.1).all(): o.append(c)
    return o
def parts(a):
    u0,v0=a-a.mean((0,1)),(a-a.mean((0,1)))*(1-2*(np.arange(len(a))%2))[:,None,None]; o=[]
    for m in (u0,v0):
        for sy in (1,2,4):
            for sx in (.7,1.5,3,6): o.append(gaussian_filter(m,(sy,sx,0)))
    return np.stack(o,-1)
true=lambda a:(lambda b:b-b.mean((0,1)))(gaussian_filter(a,(2,2,0)))
sg=np.r_[np.ones(12),-np.ones(12)]
C=cases(A_,80); G=np.zeros((24,24)); h=np.zeros(24)
for w,a,b,_ in C:
    X=parts(w)
    for y,s in ((true(a),1),(true(b),np.r_[np.ones(12),-np.ones(12)])): x=(X*s)[4:-4:2,4:-4:2].reshape(-1,24); z=y[4:-4:2,4:-4:2].reshape(-1)/y.std(); G+=x.T@x; h+=x.T@z
g=np.linalg.solve(G+np.eye(24)*np.trace(G)/24*1e-3,h)
def undo(w): X=parts(w); return (X@g).astype(np.float32),(X@(g*sg)).astype(np.float32)
def plain(w):
    "the even and the odd rows as they are, spread to 128 rows and blurred"
    o=[]
    for k in (0,1):
        m=np.zeros((128,1,1),np.float32); m[k::2]=1; b=gaussian_filter((w-w.mean((0,1)))*m,(2,2,0))/gaussian_filter1d(m,2,axis=0); o.append(b-b.mean((0,1)))
    return o
ncc=lambda a,b:float(((a-a.mean((0,1)))*(b-b.mean((0,1)))).sum()/np.sqrt(((a-a.mean((0,1)))**2).sum()*((b-b.mean((0,1)))**2).sum()))
T=cases(B_,40); r=[]
for w,a,b,_ in T:
    for x,p,o,y in zip(undo(w),plain(w),undo(w)[::-1],(a,b)): r.append((ncc(x,true(y)),ncc(p,true(y)),ncc(o,true(y))))
r=np.array(r); print("L2. 40 made weaves, 80 halves: likeness with the true picture, restored %.2f (middle; 10%% point %.2f), plain rows %.2f, the other half %.2f; higher by 0.05 in %.0f%% of halves"%(np.median(r[:,0]),np.quantile(r[:,0],.1),np.median(r[:,1]),np.median(r[:,2]),100*(r[:,0]-r[:,1]>=.05).mean()),flush=True)
RA,RB=undo(Q); PA,PB=plain(Q); np.savez(WORK+"/halves.npz",RA=RA,RB=RB,PA=PA,PB=PB); print("top left: restored halves with each other %.2f, plain halves with each other %.2f"%(ncc(RA,RB),ncc(PA,PB)))
def bw(a):
    b=np.stack([a.mean(2),(a[...,0]-a[...,2])/2,(a[...,1]-(a[...,0]+a[...,2])/2)/1.5],2); return gaussian_filter(b,(.5,.5,0))-gaussian_filter(b,(5,5,0))  # at half size
def views(h):
    "8 orientations of both shapes: list of (label, small picture)"
    o=[]
    for shape,x in (("128 rows",h),("64 rows",h.reshape(64,2,128,3).mean(1))):
        x=bw(x.reshape(x.shape[0]//2,2,64,2,3).mean((1,3)))
        for tr in (0,1):
            for fy in (1,-1):
                for fx in (1,-1): y=x[::fy,::fx]; y=y.swapaxes(0,1) if tr else y; y=y-y.mean((0,1)); o.append(((shape,tr,fy,fx),(y/np.sqrt((y**2).sum())).astype(np.float32)))
    return o
def sizes(a):
    m=min(a.shape[:2]); s=1.
    while m*s>=100 or s==1.: yield s; s/=1.19
def search(V,refs,detail=False):
    "V: list of view lists; best (score, name, size, view, place) of each"
    best=[(-1,)]*len(V)
    for k,a in refs.items():
        a=a.astype(np.float32)
        for s in sizes(a):
            h,w=round(a.shape[0]*s/2),round(a.shape[1]*s/2)
            if min(h,w)<32 or max(h,w)<64: continue
            b=np.stack([np.asarray(Image.fromarray(a[...,c]).resize((w,h),Image.BOX)) for c in range(3)],2); b=bw(b); S=(next_fast_len(h),next_fast_len(w)); FB=rfft2(b,S,axes=(0,1)); e=(b**2).sum(2); E={}
            ii=np.pad(e.astype(np.float64).cumsum(0).cumsum(1),((1,0),(1,0)))
            for i,vs in enumerate(V):
                for lab,v in vs:
                    vh,vw=v.shape[:2]
                    if vh>h or vw>w: continue
                    if (vh,vw) not in E: q=ii[vh:,vw:]-ii[:-vh,vw:]-ii[vh:,:-vw]+ii[:-vh,:-vw]; E[vh,vw]=np.sqrt(np.maximum(q,.1*e.mean()*vh*vw+1))
                    c=irfft2((FB*np.conj(rfft2(v,S,axes=(0,1)))).sum(2),S)[:h-vh+1,:w-vw+1]/E[vh,vw]; j=int(c.argmax()); m=float(c.flat[j])
                    if m>best[i][0]: best[i]=(m,k,round(s,3),lab,tuple(int(z) for z in np.unravel_index(j,c.shape)))
    return best
def both(V,refs):
    "the same with two processes"
    global job; ks=list(refs); job=(V,[{k:refs[k] for k in ks[i::2]} for i in (0,1)])
    with mp.get_context("fork").Pool(2) as p: r=p.map(one,(0,1))
    return [max(x,key=lambda z:z[0]) for x in zip(*r)]
def one(i): return search(job[0],job[1][i])
def mixed(h): x=h.reshape(8,16,128,3); return x[rng.permutation(8)].reshape(128,128,3)
if __name__=="__main__":
    R={k:v for k,v in P.items() if k not in out_}; N=[];V=[]
    for n,h in (("even rows, restored",RA),("odd rows, restored",RB),("even rows, plain",PA),("odd rows, plain",PB)): N.append(n); V.append(views(h))
    for i in range(2):
        for n,h in (("luck: even, blocks mixed",mixed(RA)),("luck: odd, blocks mixed",mixed(RB))): N.append(n); V.append(views(h))
    for w,a,b,k in cases(out_,2):
        for h in undo(w): N.append("luck: made weave of strangers"); V.append(views(h))
    # upper and lower halves of the four real ones are searched only if one of them leads
    res=both(V,R); luck=max(r[0] for n,r in zip(N,res) if n.startswith("luck"))
    print("L3. whole list, %d pictures"%len(R))
    for n,r_ in zip(N,res): print("   %-32s %.3f  %s"%(n,r_[0],r_[1:]))
    print("   highest luck %.3f"%luck,flush=True)
    ok=n=rt=0; sc=[]
    for w,a,b,k in cases([q for q in big if q not in out_],20):
        for h,y,src in zip(undo(w),(a,b),k.split(" + ")):
            f=search([views(h)],{src:P[src]})[0]; q=search([views(y)],{src:P[src]})[0]; n+=1; sc.append(f[0])  # q: where the true picture itself is found
            right=.8<f[2]/q[2]<1.25 and f[3][1:]==q[3][1:] and max(abs(i-j) for i,j in zip(f[4],q[4]))<=3; ok+=right and f[0]>luck; rt+=right
    print("   planted: %d of %d halves above the highest luck and at the right place (right place alone: %d); scores 10%%, middle, 90%%: %s"%(ok,n,rt,np.round(np.quantile(sc,[.1,.5,.9]),3).tolist()))
