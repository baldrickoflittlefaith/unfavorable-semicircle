# Compare the times we sort the original series by (each file's "last modified" time) with the upload times in the community database of 23 February 2016.
# Run from the project folder: python3 -I analysis/original-series/upload_times.py > analysis/original-series/upload_times.txt
import csv,datetime as D,collections as C
u=D.timezone.utc
ours={r["youtube_id"]:r for r in csv.DictReader(open("analysis/videos.csv",encoding="utf-8")) if r["series"]=="unnamed"}
# Seasons and times as the community listed them, before fix_season_26.py put the 15 back
for l in csv.reader(l for l in open("transcripts/original-unnamed-series.csv",encoding="utf-8") if not l.startswith("#")):
    if len(l)>7 and (k:=l[7].rsplit(".",1)[0].removesuffix(".f140").removesuffix(".f160")[-11:]) in ours: ours[k].update(season=str(int(l[1])),time_utc_epoch=l[2],order=l[0])
ours=dict(sorted(ours.items(),key=lambda x:int(x[1]["order"])))
db={r["youtube_id"]:r for r in csv.DictReader(open("sources/web-finds/google-sheets/nonbrill_database_2016-02-23.tsv",encoding="utf-8"),delimiter="\t")}
P=lambda s:D.datetime.strptime(s[:19],"%Y-%m-%d %H:%M:%S").replace(tzinfo=u).timestamp()
both=[i for i in ours if i in db]; print("ours",len(ours),"database",len(db),"both",len(both),"only database",[ (db[i]["title"],db[i]["upload_time_as_listed"]) for i in db if i not in ours],"only ours",[(ours[i]["title"],ours[i]["season"]) for i in ours if i not in db][:20])
d={i:int(ours[i]["time_utc_epoch"])-P(db[i]["upload_time_as_listed"]) for i in both}
print("difference, seconds:",C.Counter(int(x) for x in d.values()).most_common(8))
usual=C.Counter(int(x) for x in d.values()).most_common(1)[0][0]; far=[i for i in both if abs(d[i]-usual)>600]
print("more than 10 minutes from the usual difference:",len(far),C.Counter(ours[i]["season"] for i in far))
f=lambda t:D.datetime.fromtimestamp(int(t),u).strftime("%Y-%m-%d %H:%M:%S")
for i in far[:60]: print("season",ours[i]["season"],ours[i]["title"],"file",f(ours[i]["time_utc_epoch"]),"database",db[i]["upload_time_as_listed"],ours[i]["char"][:24],ours[i]["audio_md5"][:6])
print("\nSeason 26, whose dates come only from file times:")
for i in far:
    if ours[i]["season"]=="26": print(" ",ours[i]["title"],"file",f(ours[i]["time_utc_epoch"]),"| uploaded",db[i]["upload_time_as_listed"],"|",ours[i]["char"][:24],(ours[i]["r"],ours[i]["g"],ours[i]["b"]))
print("\nEach season by true upload time (videos whose file was rewritten later or earlier are listed under the season their upload time falls in)")
S=C.defaultdict(list)
for i in both: S[int(ours[i]["season"])].append(P(db[i]["upload_time_as_listed"]))
near=C.defaultdict(list)
for i in both:
    if i not in set(): near[int(ours[i]["season"])].append((P(db[i]["upload_time_as_listed"]),int(ours[i]["order"])))
for s,v in sorted(near.items()):
    v.sort(); o=[b for a,b in v]; moved=sum(a!=b for a,b in zip(o,sorted(o))); swaps=sum(a>b for a,b in zip(o,o[1:])); ties=sum(x[0]==y[0] for x,y in zip(v,v[1:]))
    print(f"  season {s}: {len(v)} videos, {f(v[0][0])} to {f(v[-1][0])}, neighbours in the other order {swaps}, same second {ties}, not at the same place {moved}")
