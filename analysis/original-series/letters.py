# Writes the voice's letters season by season, and how often each is used.
# Order: file time, as everywhere here. The 15 videos the community filed as season 26 go back to the seasons they were uploaded in (see upload_times.txt).
# Run from the project folder: python3 -I analysis/original-series/letters.py
import csv,datetime as D,collections as C
u=D.timezone.utc; O="analysis/original-series/"
db={r["youtube_id"]:r["upload_time_as_listed"] for r in csv.DictReader(open("sources/web-finds/google-sheets/nonbrill_database_2016-02-23.tsv",encoding="utf-8"),delimiter="\t")}
P=lambda s:D.datetime.strptime(s[:19],"%Y-%m-%d %H:%M:%S").replace(tzinfo=u).timestamp()
R=[r for r in csv.DictReader(open("analysis/videos.csv",encoding="utf-8")) if r["series"]=="unnamed"]
A="ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
for r in R:
    r["t"]=int(r["time_utc_epoch"]); r["s"]=int(r["season"])
    if r["s"]==26:
        r["t"]=P(db[r["youtube_id"]]); day=db[r["youtube_id"]][:10]; r["s"]={"2015-05-29":10,"2015-06-12":12,"2015-06-18":14,"2015-08-10":15}[day]
R.sort(key=lambda r:(r["s"],r["t"],int(r["order"])))
S=C.defaultdict(list)
for r in R: S[r["s"]].append(r["char"] if r["char"] in A and len(r["char"])==1 else "*" if r["char"].startswith("ABCDEF") else ".")
with open(O+"letters.txt","w") as f:
    f.write("The original series, letter by letter. * is the whole recording, A to Z then 0 to 9. A dot is silence, noise or a video nobody could read.\nTies within a second can be in either order, and some videos are missing.\n")
    for s,v in S.items():
        t="".join(v); f.write(f"\nSeason {s}, {len(v)} videos\n"+(("\n".join(t[i:i+100] for i in range(0,len(t),100))) if set(t)!={"."} else "nothing spoken")+"\n")
with open(O+"counts.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["character"]+[f"season {s}" for s in S if set(S[s])!={"."}]+["all"])
    for c in A+"*": n=[S[s].count(c) for s in S if set(S[s])!={"."}]; w.writerow([c if c!="*" else "whole recording"]+n+[sum(n)])
print({s:len(v) for s,v in S.items()},sum(map(len,S.values())),sum(x in A for v in S.values() for x in v))
