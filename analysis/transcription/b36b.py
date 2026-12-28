import csv,re,sys,glob,numpy as np,collections as C
R=sys.argv[1]; AL="ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"; ALT="0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
T={r["youtube_id"]:r for r in csv.DictReader(open(R+"/transcripts/retranscribed.csv",encoding="utf-8"))}
sq=C.defaultdict(list)
for m in csv.reader(l for l in open(R+"/transcripts/original-unnamed-series.csv",encoding="utf-8") if not l.startswith("#")):
    if len(m)>=8: t=T[re.sub(r"(\.f\d+)?\.\w+$","",m[7])[-11:]]["transcript"]; sq["s"+m[1]].append(t if len(t)==1 else "-")
b=["-"]*29274
for r in T.values():
    m=re.search(r"BRILL\s*(\d+)$",r["title"])
    if m: b[int(m[1])]=r["transcript"] if len(r["transcript"])==1 else "-"
D={k:"".join(v) for k,v in sq.items() if sum(c!="-" for c in v)>200}; D["s07"]=D["s07"]; D["BRILL"]="".join(b); D["NIL"]=open(R+"/transcripts/nil.txt").read().strip(); D["POINT"]=open(R+"/transcripts/point.txt").read().strip()
def val(s,al): return np.array([al.index(c) if c in al else -1 for c in s])
def ac(v):
    g=v>=0; x=np.where(g,v,0).astype(float); x[g]-=x[g].mean(); x[g]/=x[g].std(); n=1<<(2*len(x)).bit_length()
    f=np.fft.rfft(x,n); h=np.fft.rfft(g.astype(float),n); a=np.fft.irfft(abs(f)**2,n)[1:len(x)*4//5]; c=np.fft.irfft(abs(h)**2,n)[1:len(x)*4//5]; return a/np.sqrt(np.maximum(c,1))
from math import erfc,sqrt
def thr(n): 
    z=0
    while n*erfc(z/sqrt(2))>.05: z+=.01
    return z

def fold(v,Kmax=120):
    best=(0,);n=0;bias=(0,)
    m0,s0=v[v>=0].mean(),v[v>=0].std()
    for K in range(1,Kmax+1):
        L=len(v)//K
        if L<40: break
        X=v[:L*K].reshape(L,K).T; g=X>=0; x=np.where(g,X,0).astype(float); c=g.sum(1); mu=x.sum(1)/np.maximum(c,1); x=np.where(g,x-mu[:,None],0); sd=np.sqrt((x**2).sum(1)/np.maximum(c,1)); x/=np.maximum(sd,1e-9)[:,None]
        f=1<<(2*L).bit_length(); w=min(L//2,400)
        a=np.fft.irfft(abs(np.fft.rfft(x,f))**2,f)[:,1:w+1]; h=np.fft.irfft(abs(np.fft.rfft(g*1.,f))**2,f)[:,1:w+1]; z=np.where(h>20,a/np.sqrt(np.maximum(h,1)),0); n+=z.size
        i=np.unravel_index(z.argmax(),z.shape); best=max(best,(round(z[i],1),"columns",K,"column",int(i[0])+1,"width/lag",int(i[1])+1))
        b=abs((mu-m0)/s0*np.sqrt(c)); bias=max(bias,(round(b.max(),1),K,int(b.argmax())+1))
    return best,n,bias
bro=np.fromfile(R+"/viewer/composites/columns/brother.col",np.uint8).astype(int); print("brother size",bro.size)
raw=bro.reshape(50,-1); q=np.clip(raw*36//39,0,35); ctl=q.T.ravel()[:30000]
print("CONTROL A real BROTHER, 30,000 values:",fold(ctl)); 
rng=np.random.default_rng(0); r=rng.integers(0,36,(600,50)); r[:,2]=q[2,:600]; print("CONTROL B random with BROTHER column 3 in 1 of 50:",fold(r.ravel()))
print("CONTROL C shuffled:",fold(rng.permutation(ctl)))
jobs=[(nm,k,val(D[k],al)) for al,nm in((AL,"A..9"),(ALT,"0..Z")) for k in D if nm=="A..9" or k not in("s06","s09","s10","s17")]
s7="".join(D["s07"]); i=[m.end() for m in re.finditer("[01-]{100,}",s7)][0]; print("s07 binary prefix ends",i); jobs=[j for j in jobs if j[1]!="s07"]+[(nm,"s07 after 0/1 part",val(s7[i:],al)) for al,nm in((AL,"A..9"),(ALT,"0..Z"))]
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(6) as ex:
    sh=[[np.random.default_rng(t).permutation(j[2]) for t in range(20)] for j in jobs]
    F=[ex.submit(fold,j[2]) for j in jobs]; N=[[ex.submit(fold,v) for v in l] for l in sh]
    for (nm,k,v),f,l in zip(jobs,F,N):
        b,n,bi=f.result(); o=[x.result() for x in l]; print(nm,k,len(v),"picture",b[0],b[1:],"shuffled max",max(x[0][0] for x in o),"beaten by",sum(x[0][0]>=b[0] for x in o),"/20 | column bias",bi,"shuffled max",max(x[2][0] for x in o),flush=True)
print("BITS AS TEXT: best share of printable characters")
bits={k:D[k].replace("-","") for k in("s06","s09","s10")}; bits["s07 start"]=s7[:i].replace("-","")
def score(b,w,o,inv,rev):
    c=[int(b[j:j+w][::-1] if rev else b[j:j+w],2) for j in range(o,len(b)-w+1,w)]; m=(1<<w)-1; c=[m-x for x in c] if inv else c; return sum(x==32 or 65<=x<=90 or 97<=x<=122 for x in c)/len(c)
import itertools
for k,b in bits.items():
    f=lambda b:max((round(score(b,w,o,i,r),3),w,o,i,r) for w in(7,8) for o in range(w) for i in(0,1) for r in(0,1)); rb="".join(rng.permutation(list(b))); print(k,len(b),"best",f(b),"shuffled",f(rb))
