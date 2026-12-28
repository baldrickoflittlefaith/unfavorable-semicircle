"""2, second step: longest run of equal distinct colours between every two files, forwards and with the target reversed.  Use: python3 -B runs.py > runs.txt"""
import re,sys; src=open("analysis/mnat-round3/rows.py").read().split("K=[];W=[]")[0]; exec(src)
from collections import defaultdict
z=np.load("analysis/shared-sources/set.npz"); X={}
for f in F: a,_=closed(f); X[f[len(R):-4]]=a
for n in ("DEPTH","FMI","REVI","STRAND"):
    a=z[n].reshape(-1,3).astype(np.int16); a=a[a[:,0]>=0]; k=np.r_[True,np.abs(np.diff(a,axis=0)).max(1)>3]; X["set/"+n]=a[k]
N=[n for n in X if len(X[n])>=9]; q=lambda a,o:((a+o)//12).astype(np.int64)
def grams(a,o,k=5): c=q(a,o); c=c[:,0]*22**2+c[:,1]*22+c[:,2]; h=np.zeros(len(c)-k+1,np.uint64); [h.__iadd__(c[j:len(c)-k+1+j].astype(np.uint64)*np.uint64(pow(1000003,j+1,2**64))) for j in range(k)]; v=np.stack([c[j:len(c)-k+1+j] for j in range(k)]); ok=(np.diff(np.sort(v,0),axis=0)>0).sum(0)>=3; return h,ok     # at least 4 different colours of 5
def longest(a,b,seeds):
    best=(0,0,0); seen=set()
    for i,j in seeds:
        if (i-j,i//40) in seen: continue
        seen.add((i-j,i//40)); l=0
        while i-l-1>=0 and j-l-1>=0 and np.abs(a[i-l-1]-b[j-l-1]).max()<=12: l+=1
        r=0
        while i+r<len(a) and j+r<len(b) and np.abs(a[i+r]-b[j+r]).max()<=12: r+=1
        u=a[i-l:i+r]; s=(np.abs(np.diff(u,axis=0)).max(1)>=12).sum()                      # only steps that can be seen count
        if s>best[0]: best=(int(s),int(i-l),int(j-l))
    return best
G={}
for n in N:
    for d in (1,-1):
        a=X[n][::d]; h,ok=grams(a,0); i=np.flatnonzero(ok)
        if len(i)>400000: i=i[::len(i)//400000+1] if d==9 else i[:]                      # targets are kept whole
        G[n,d]=(h[i],i)
fam2=lambda n:re.sub(r"[-/]?\d+[ab]?$","",n) if "season" not in n else n
g=np.random.default_rng(0); rows=[]
for m in N:
    for d in (1,-1):
        h,i=G[m,d]; o=np.argsort(h); h=h[o]; i=i[o]; b=X[m][::d]
        for n in N:
            if n==m or fam2(n)==fam2(m) or len(X[n])>len(X[m]): continue
            hq,iq=G[n,1]
            if len(hq)>60000: s=np.sort(g.choice(len(hq),60000,replace=False)); hq,iq=hq[s],iq[s]
            l=np.searchsorted(h,hq); e=np.searchsorted(h,hq,"right"); k=np.flatnonzero((e>l)&(e-l<20))
            if len(k)>1500: k=np.sort(g.choice(k,1500,replace=False))
            r=longest(X[n],b,[(int(iq[x]),int(i[y])) for x in k for y in range(l[x],min(e[x],l[x]+4))]); rows.append((n,m,d)+r)
D={(n,m,d):(r,a,b) for n,m,d,r,a,b in rows}
for (n,m,d),(r,a,b) in sorted(D.items(),key=lambda x:-x[1][0]):
    if d==1 and r>=9: print(f"{n:26s} in {m:26s} run {r:5d}  reversed {D[n,m,-1][0]:4d}  from distinct colour {a} at {b}")
