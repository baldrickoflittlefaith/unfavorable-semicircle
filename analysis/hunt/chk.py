import csv,sys,numpy as np,collections as C,itertools,subprocess,hashlib
H=sys.argv[1]; z=np.load(H+"/pictures/tab.npz",allow_pickle=True); print({k:z[k].shape for k in z.files})
R=[r for r in csv.DictReader(open(H+"/videos.csv",encoding="utf-8")) if r["series"]=="unnamed"]
# independent: decode one frame per video myself for season 9, compare raw frames exactly
S=[r for r in R if r["season"]=="9"]
def one(r):
    a=np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-threads","1","-i",r["path"],"-map","0:v:0","-frames:v","1","-vf","scale=50:50","-pix_fmt","rgb24","-f","rawvideo","-"],capture_output=True).stdout,np.uint8)
    return a.reshape(50,50,3) if a.size==7500 else None
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(4) as ex: F=list(ex.map(one,S))
print("undecodable",[(r["title"],r["path"][-20:]) for f,r in zip(F,S) if f is None][:9])
S=[r for f,r in zip(F,S) if f is not None]; F=np.stack([f for f in F if f is not None]); g=C.defaultdict(list)
for f,r in zip(F,S): g[hashlib.md5(f.tobytes()).hexdigest()].append(r)
print("season 9 videos",len(S),"distinct frames",len(g),"group sizes",C.Counter(map(len,g.values())))
same=diff=0
for v in g.values():
    for a,b in itertools.combinations(v,2): same+=a["char"]==b["char"]; diff+=a["char"]!=b["char"]
print("identical-frame pairs: same char",same,"different char",diff)
ex=[v for v in g.values() if len(v)>1][:6]; [print([(r["title"],r["char"],r["order"],r["r"]+","+r["g"]+","+r["b"]) for r in v]) for v in ex]
t=[int(r["time_utc_epoch"]) for r in S]
for lim in (6,):
    P=[(abs(a["r"]==b["r"]),a,b) for v in g.values() for a,b in itertools.combinations(v,2)]
    print("time between pair members (s), median/min/max",np.percentile([abs(int(a["time_utc_epoch"])-int(b["time_utc_epoch"])) for _,a,b in P],[50,0,100]))
from math import comb
n=same+diff; print("chance of <=%d same of %d at 1/2: 1e%.1f"%(same,n,np.log10(float(sum(comb(n,k) for k in range(same+1))))-n*np.log10(2)))
sz=[len(v) for v in g.values()]; print("groups larger than 2 (impossible if each of 0/1 is kept once):",sum(s>2 for s in sz))
one=sum(s==1 for s in sz); two=sum(s==2 for s in sz); print("frames seen once",one,"twice",two)
