# Facts about each season of the original series, from analysis/videos.csv (one row per video, in upload order).
# Run from the project folder: python3 -I analysis/original-series/seasons.py > analysis/original-series/seasons.txt
import csv,collections as C,datetime as D,statistics as S
R=[r for r in csv.DictReader(open("analysis/videos.csv",encoding="utf-8")) if r["series"]=="unnamed"]
A=set("ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789")
f=lambda t:D.datetime.fromtimestamp(int(t),D.timezone.utc).strftime("%Y-%m-%d %H:%M")
nums=C.Counter(int(r["number"]) for r in R if r["number"])
print("videos",len(R),"different numbers",len(nums),"numbers used more than once",sum(v>1 for v in nums.values()),"most uses",nums.most_common(5),"range",min(nums),max(nums))
print("spoken single characters",sum(r["char"] in A for r in R),"whole recording",sum(len(r["char"])>=36 and r["char"][0]=="A" for r in R))
G=C.defaultdict(list)
for r in R: G[int(r["season"])].append(r)
for s,v in sorted(G.items()):
    t=sorted(int(r["time_utc_epoch"]) for r in v); c=C.Counter(r["char"] for r in v if r["char"] in A); full=sum(len(r["char"])>=36 and r["char"][0]=="A" for r in v)
    o=C.Counter(r["char"] for r in v if r["char"] not in A and not(len(r["char"])>=36 and r["char"][0]=="A"))
    g=[b-a for a,b in zip(t,t[1:])]; n=sum(c.values()); k=len(c)
    chi=sum((x-n/k)**2/(n/k) for x in c.values()) if k>1 else 0
    L=[tuple(int(r[q] or 0) for q in "rgb") for r in v]; lum=[sum(x)/3 for x in L]
    print(f"\nseason {s}: {len(v)} videos, {f(t[0])} to {f(t[-1])} UTC, median gap {S.median(g) if g else 0} s, longest gap {max(g)//60 if g else 0} min, first {v[0]['title']} last {v[-1]['title']}")
    print("  letters",n,"kinds",k,"whole recording",full,"other",dict(o.most_common(8)),"chi2 %.1f on %d"%(chi,k-1),"most",c.most_common(3),"least",c.most_common()[-3:],"different sounds",len({r["audio_md5"] for r in v}))
    print("  brightness mean %.0f, dark(<64) %.0f%%, bright(>192) %.0f%%, different colours %d, commonest %s"%(S.mean(lum),100*sum(x<64 for x in lum)/len(L),100*sum(x>192 for x in lum)/len(L),len(set(L)),C.Counter(L).most_common(3)))
    if len(v)<=30: print("  ","".join(r["char"] if r["char"] in A else "." for r in v))
