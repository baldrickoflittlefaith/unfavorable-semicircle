import sys,glob,csv,re,collections; sys.path.insert(0,sys.argv[1]); from lib import *
z=np.load(glob.glob(R+"/out/*N_ BRILL*")[0])["ch"]; q=z[(z[:,0]==0)&(z[:,4]>.7)&(z[:,4]-z[:,5]>.05)]; q=q[np.argsort(q[:,2])]
sl=collections.defaultdict(list)
for p in q: sl[int((p[2]+.0)//5)].append((round(float(p[2])%5,2),AL[int(p[3])],round(float(p[4]),2)))
n=5002; s=""; multi=[]; miss=[]
for i in range(n):
    v=sl.get(i,[]); v=[k for k in v]
    if len(v)==1: s+=v[0][1]
    elif not v: s+="-"; miss.append(i)
    else: s+="*"; multi.append((i,"".join(k[1] for k in v)))
open(R+"/n_brill.txt","w").write(s+"\n"); print(len(q),s[:300]); print("tail",s[-60:]); print("missing",miss,"\nmulti",multi)
c=collections.Counter(s); print(sorted(c.items()))
rows=list(csv.DictReader(open(S+"/hunt/videos.csv"))); b=["-"]*29274; u=[]
for r in rows:
    k="*" if r["char"]=="ABC" else r["char"] if len(r["char"])==1 else "*" if len(r["char"])==36 else "-"
    if r["series"]=="brill": b[int(r["number"])]=k
    else: u.append(k)
Tx={"brill":"".join(b),"unnamed":"".join(u)}
import pathlib
P="PROJECT_FOLDER/transcripts/"
for t in("nil","point"): Tx[t]=pathlib.Path(P+t+".txt").read_text().strip()
sym=AL+"*"
for nm,t in Tx.items():
    for d in(1,-1):
        g=t[::d]; N=1<<17; C=0
        for ch in sym:
            a=np.array([x==ch for x in s],float); e=np.array([x==ch for x in g],float); C=C+np.fft.rfft(e,N)*np.conj(np.fft.rfft(a,N))
        r=np.fft.irfft(C,N); i=int(r.argmax()); i=i if i<len(g) else i-N; print(nm,"dir",d,"best agreement",round(r.max()),"at offset",i,"2nd",round(np.sort(r)[-2]),"mean at full overlap",round(np.median(r[:max(1,len(g)-n)]),1))
