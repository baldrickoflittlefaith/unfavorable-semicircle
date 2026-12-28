"T4c: season 23 in the order of the header's time. python3 -B season23.py CLOCK.tsv; run from the project folder; writes season23-order.png and season23-order.tsv."
import csv,sys,random,numpy as np,datetime as D
from PIL import Image
h={r["youtube_id"]:int(r["header_time"]) for r in csv.DictReader(open(sys.argv[1]),delimiter="\t")}
R=[r for r in csv.DictReader(open("analysis/videos.csv",encoding="utf-8")) if r["series"]=="unnamed" and r["season"]=="23"];R.sort(key=lambda r:int(r["order"]))
new=sorted(range(100),key=lambda i:(h[R[i]["youtube_id"]],i));X=np.array([[int(r[c]) for c in "rgb"] for r in R],float)
F=[int(r["time_utc_epoch"]) for r in R];mv=[i for i in range(100) if F[i]-h[R[i]["youtube_id"]]>30]
print("moved: place before -> after",[(i+1,new.index(i)+1,R[i]["title"]) for i in mv])
def st(o,d):return np.abs(X[o][d:]-X[o][:-d]).mean()
a=list(range(100))
for n,o in(("file",a),("header",new)):
    v={d:st(o,d) for d in range(1,41)};e={d:v[d]-(v[d-1]+v[d+1])/2 for d in range(2,40)};print(n,"order, step at distance 1 to 14:",[round(v[d],1) for d in range(1,15)]);k=sorted((d for d in range(5,31)),key=e.get);print("   distances 5 to 30 that stand out most below their two neighbours:",[(d,round(e[d],1)) for d in k[:5]],"rank of 10:",k.index(10)+1)
def near(o):return np.mean([st(o,d) for d in range(1,10)])
z=near(new);rng=random.Random(1);dist=[i-new.index(i) for i in mv];c=c1=0;N=20000
for _ in range(N):
    p=rng.sample(range(max(dist),100),7);o=[i for i in a if i not in p]
    for i,d in sorted(zip(p,dist)):o.insert(max(0,i-d),i)
    c+=near(o)<=z;c1+=st(o,1)<=st(new,1)
print("step at distances 1 to 9: file %.2f, header %.2f; as small in %d of %d random moves of seven clips; next neighbours alone: %d"%(near(a),z,c,N,c1))
im=[np.kron(X[o].reshape(10,10,3).astype(np.uint8),np.ones((40,40,1),np.uint8)) for o in(a,new)]
Image.fromarray(np.hstack([im[0],np.full((400,40,3),255,np.uint8),im[1]])).save("analysis/mnat-round2/links/season23-order.png")
with open("analysis/mnat-round2/links/season23-order.tsv","w") as f:
    f.write("new place\told place\ttitle\tfile time (UTC)\theader time (UTC)\n")
    for k,i in enumerate(new):f.write("%d\t%d\t%s\t%s\t%s\n"%(k+1,i+1,R[i]["title"],*(D.datetime.fromtimestamp(t,D.timezone.utc).strftime("%H:%M:%S") for t in(F[i],h[R[i]["youtube_id"]]))))
