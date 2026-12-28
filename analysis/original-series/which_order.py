# Which order is the real one: file times (used so far) or the upload times in the community database of 23 February 2016?
# A picture's neighbours look alike, so the right order should put more similar colours side by side.
# Run from the project folder: python3 -I analysis/original-series/which_order.py > analysis/original-series/which_order.txt
import csv,datetime as D,collections as C,random
u=D.timezone.utc
R=[r for r in csv.DictReader(open("analysis/videos.csv",encoding="utf-8")) if r["series"]=="unnamed"]
db={r["youtube_id"]:r for r in csv.DictReader(open("sources/web-finds/google-sheets/nonbrill_database_2016-02-23.tsv",encoding="utf-8"),delimiter="\t")}
P=lambda s:D.datetime.strptime(s[:19],"%Y-%m-%d %H:%M:%S").replace(tzinfo=u).timestamp()
G=C.defaultdict(list)
for r in R:
    r["up"]=P(db[r["youtube_id"]]["upload_time_as_listed"]); r["file"]=int(r["time_utc_epoch"]); r["c"]=[int(r[k]) for k in "rgb"]; G[int(r["season"])].append(r)
step=lambda v:sum(sum(abs(a-b) for a,b in zip(x["c"],y["c"])) for x,y in zip(v,v[1:]))/3/(len(v)-1)
random.seed(1)
print("average colour step between neighbours, in levels (lower = smoother)")
print("season videos  by-file-time  by-upload-time  shuffled")
for s,v in sorted(G.items()):
    if len(v)<50: continue
    a=sorted(v,key=lambda r:(r["file"],r["up"])); b=sorted(v,key=lambda r:(r["up"],r["file"])); c=v[:]; random.shuffle(c)
    print(f"{s:6} {len(v):6} {step(a):12.2f} {step(b):14.2f} {step(c):10.2f}")
# only pairs that the two orders disagree about: neighbours by upload time that are the other way round by file time
