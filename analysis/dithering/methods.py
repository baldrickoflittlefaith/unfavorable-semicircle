"C: dither the smooth estimate again with each published method, and compare neighbours. D: the same on made pictures.   PY -B methods.py real|made"
from neigh import *
from palette import PAL
import numba as nb, warnings; warnings.filterwarnings("ignore")
ED={ # numerators as (down, across, weight), then the divisor
"Floyd-Steinberg":([(0,1,7),(1,-1,3),(1,0,5),(1,1,1)],16),
"Jarvis-Judice-Ninke":([(0,1,7),(0,2,5),(1,-2,3),(1,-1,5),(1,0,7),(1,1,5),(1,2,3),(2,-2,1),(2,-1,3),(2,0,5),(2,1,3),(2,2,1)],48),
"Stucki":([(0,1,8),(0,2,4),(1,-2,2),(1,-1,4),(1,0,8),(1,1,4),(1,2,2),(2,-2,1),(2,-1,2),(2,0,4),(2,1,2),(2,2,1)],42),
"Burkes":([(0,1,8),(0,2,4),(1,-2,2),(1,-1,4),(1,0,8),(1,1,4),(1,2,2)],32),
"Sierra":([(0,1,5),(0,2,3),(1,-2,2),(1,-1,4),(1,0,5),(1,1,4),(1,2,2),(2,-1,2),(2,0,3),(2,1,2)],32),
"two-row Sierra":([(0,1,4),(0,2,3),(1,-2,1),(1,-1,2),(1,0,3),(1,1,2),(1,2,1)],16),
"Sierra Lite":([(0,1,2),(1,-1,1),(1,0,1)],4),
"Atkinson":([(0,1,1),(0,2,1),(1,-1,1),(1,0,1),(1,1,1),(2,0,1)],8),
"one-way":([(0,1,1)],1)}
@nb.njit
def diffuse(im,pal,K,div,zig):
    h,w=im.shape[:2]; a=im.copy(); o=np.zeros((h,w,3),np.float32)
    for y in range(h):
        rev=zig and y%2==1
        for i in range(w):
            x=w-1-i if rev else i; b=1e18; j=0
            v=np.empty(3,np.float32)
            for c in range(3): v[c]=min(max(a[y,x,c],-255.),510.)
            for p in range(len(pal)):
                d=(v[0]-pal[p,0])**2+(v[1]-pal[p,1])**2+(v[2]-pal[p,2])**2
                if d<b: b=d;j=p
            for c in range(3): o[y,x,c]=pal[j,c]
            for k in range(len(K)):
                yy=y+K[k,0]; xx=x+(-K[k,1] if rev else K[k,1])
                if yy<h and 0<=xx<w:
                    for c in range(3): a[yy,xx,c]+=(v[c]-pal[j,c])*K[k,2]/div
    return o
def nearest(v,pal):
    out=np.empty_like(v)
    for y in range(0,len(v),64): out[y:y+64]=pal[((v[y:y+64,:,None]-pal)**2).sum(3).argmin(2)]
    return out
def bayer(n):
    m=np.zeros((1,1))
    while len(m)<n: m=np.block([[4*m,4*m+2],[4*m+3,4*m+1]])
    return (m+.5)/n/n
def halftone(n):
    y,x=np.mgrid[:n,:n]; d=np.cos(2*np.pi*(x+.5)/n)+np.cos(2*np.pi*(y+.5)/n)+1e-4*(x+n*y); return (d.ravel().argsort()[::-1].argsort().reshape(n,n)+.5)/n/n
def bluenoise(n=64,seed=0):
    "void-and-cluster style: white noise made high-pass by repeated filtering and re-ranking"
    r=np.random.default_rng(seed).random((n,n))
    for _ in range(40):
        r=r-gaussian_filter(r,1.5,mode="wrap"); r=(r.ravel().argsort().argsort().reshape(n,n)+.5)/n/n
    return r
def turn(a,d):
    if d&4: a=a.swapaxes(0,1)
    if d&2: a=a[::-1]
    if d&1: a=a[:,::-1]
    return a
def back(a,d):
    if d&1: a=a[:,::-1]
    if d&2: a=a[::-1]
    if d&4: a=a.swapaxes(0,1)
    return a
def thresh(im,T,pal,step):
    h,w=im.shape[:2]
    if T.ndim==2: T=np.tile(T,(h//len(T)+1,w//len(T)+1))[:h,:w,None]
    return nearest((im+(.5-T)*step).astype(np.float32),pal.astype(np.float32))
def cands(est,pals,seed=0):
    "est: {width:(from dots, from colours)}. Gives name, family, setting, picture"
    r=np.random.default_rng(seed); BN=bluenoise()
    for s,(d,c) in est.items():
        for pn,pal in pals.items():
            im=(d if pn=="8 pure" else c).astype(np.float32); step=255 if pn=="8 pure" else 128; pal=np.ascontiguousarray(pal,dtype=np.float32); h,w=im.shape[:2]; t="%s, %s"%(s,pn)
            yield "random, colours apart","random",t,thresh(im,r.random((h,w,3)),pal,step)
            yield "random, together","random",t,thresh(im,r.random((h,w,1)),pal,step)
            for n in (2,4,8): yield "Bayer %d"%n,"ordered",t,thresh(im,bayer(n),pal,step)
            for n in (4,6,8): yield "halftone %d"%n,"ordered",t,thresh(im,halftone(n),pal,step)
            yield "blue-noise mask","ordered",t,thresh(im,BN,pal,step)
            for n,(K,dv) in ED.items():
                K=np.array(K,np.int64)
                for q in range(8): yield n,"error diffusion",t+", direction %d"%q,back(diffuse(np.ascontiguousarray(turn(im,q)),pal,K,dv,False),q)
            K=np.array(ED["Floyd-Steinberg"][0],np.int64)
            for q in (0,2,4,6): yield "Floyd-Steinberg zigzag","error diffusion",t+", direction %d"%q,back(diffuse(np.ascontiguousarray(turn(im,q)),pal,K,16,True),q)
        for sq in (0,1):
            a=d+r.normal(0,8,d.shape)
            for n in range(1,9):
                b=np.pad(a,((1,1),(1,1),(0,0)),mode="edge"); q=b[:-2,1:-1]+b[2:,1:-1]+b[1:-1,:-2]+b[1:-1,2:]
                if sq: q=q+b[:-2,:-2]+b[2:,2:]+b[2:,:-2]+b[:-2,2:]
                a=np.clip(a*(9 if sq else 5)-q,0,255); l=a.max(2)>40
                if (np.minimum(a[l],255-a[l]).max(1)<=25).mean()<.8: continue
                yield "sharpening","sharpening","%s, %s, %d rounds"%(s,"square" if sq else "plus",n),a
def own(a):
    q=a.reshape(-1,3).astype(int);q=q[q.max(1)>24];k=(q+8)//16;u,i,c=np.unique(k,axis=0,return_inverse=True,return_counts=True);i=i.ravel()
    return np.array([[0,0,0]]+[np.median(q[i==j],0) for j in np.argsort(-c)[:15]],np.float32)
def run(a,few=False):
    m=dots(a);q=squares(*m.shape[:2]);s4=smooth(m,4.);F,T=pairs(m,s4,q),pairs(m,s4,~q)
    pals={"8 pure":PAL["8 pure"],"16 VGA":PAL["16 VGA"],"27":PAL["27"],"own 16":own(a)}
    if few: pals={"8 pure":PAL["8 pure"]}
    est={s:(smooth(m[...,:3],s)*255,smooth(a,s)) for s in (2.5,4.)}
    best={}
    for n,f,t,o in cands(est,pals):
        mm=dots(o); ss=smooth(mm,4.); g=pairs(mm,ss,q); ok=np.isfinite(g)&np.isfinite(F)
        if ok.sum()<.6*np.isfinite(F).sum(): continue
        v=gap(g,F)
        if n not in best or v<best[n][0]: best[n]=(v,gap(pairs(mm,ss,~q),T),f,t)
    return gap(F,T),sorted((b[1],n,b[2],b[3],b[0]) for n,b in best.items())
def report(k,self_,L):
    fam={}
    for g,n,f,t,_ in L: fam.setdefault(f,(g,n,t))
    top=min(fam,key=lambda f:fam[f][0]); others=min(v[0] for f,v in fam.items() if f!=top); g=fam[top][0]
    print("%s | own halves %.3f | %s | fits: %s | clearly best: %s"%(k,self_," ; ".join("%s %.3f (%s; %s)"%(f,*v) for f,v in sorted(fam.items(),key=lambda z:z[1][0])),"yes" if g<=2*self_ else "no","yes" if g<=others/2 else "no"))
    print("      all:"," ; ".join("%s %.3f"%(n,g) for g,n,*_ in L),flush=True); return top
if __name__=="__main__":
    if sys.argv[1]=="real":
        for k,a in P.items(): report(k,*run(a))
    else:
        right=n=0
        for k in ("GOLDEN BL","HARVEST bottom"):
            a=P[k]; e={3.:(smooth(dots(a)[...,:3],3.)*255,)*2}; seen=set()
            for name,f,t,o in cands(e,{"8 pure":PAL["8 pure"]},seed=77):
                if f=="sharpening" and "4 rounds" not in t or "direction" in t and not t.endswith(("0","5")) : continue
                key=(name,t); 
                if key in seen: continue
                seen.add(key); top=report("made from %s with %s (%s)"%(k,name,t),*run(o,True)); n+=1; right+=top==f
        print("right family",right,"of",n)
