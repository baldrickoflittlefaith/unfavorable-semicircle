import csv,sys,subprocess,numpy as np,collections as C,datetime as D
from concurrent.futures import ThreadPoolExecutor
R=[r for r in csv.DictReader(open(sys.argv[1]+"/videos.csv",encoding="utf-8")) if r["series"]=="unnamed" and max(int(r["r"] or 9),int(r["g"] or 9),int(r["b"] or 9))<=3]
def f(r):
    a=np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-threads","1","-i",r["path"],"-map","0:v:0","-frames:v","1","-pix_fmt","rgb24","-f","rawvideo","-"],capture_output=True).stdout,np.uint8); return a.max() if a.size else -1
with ThreadPoolExecutor(4) as ex: m=list(ex.map(f,R))
g=C.defaultdict(list)
for r,x in zip(R,m):
    if x==0: g[int(r["season"])].append(r)
for s,v in sorted(g.items()):
    c=C.Counter(r["char"] if len(r["char"])<37 else "A..9" for r in v); print("season",s,"pure black",len(v),"max copies of one sound",max(c.values()),dict(sorted(c.items())) if len(c)<45 else len(c), D.datetime.fromtimestamp(int(v[0]["time_utc_epoch"]),D.timezone.utc).date())
A=set("ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"); print("season 11 black lacks",sorted(A-{r["char"] for r in g[11]}))
allc=C.Counter(r["char"] for v in g.values() for r in v if len(r["char"])==1); print("across all seasons: black videos per character, max",max(allc.values()),"distinct",len(allc))
# how many draws from 37 sounds until 35-36 distinct seen
rng=[ (n,37*(1-(36/37)**n)) for n in (60,80,100,120,150)]; print("expected distinct sounds after n draws",[(n,round(x,1)) for n,x in rng])
i=[(r["order"],r["season"]) for r in g[11]]; o=[int(a) for a,_ in i]; print("positions within season 11 (order ids)",o)
