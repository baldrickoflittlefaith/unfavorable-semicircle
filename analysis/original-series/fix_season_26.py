# "Season 26" never existed: the community filed 15 videos there because their files are dated 2016. They were uploaded in 2015.
# This puts them back in seasons 10, 12, 14 and 15 of analysis/videos.csv, by upload time, and numbers the series again in order.
# Everyone else keeps their place by file time, which gives smoother pictures (see which_order.txt). Running it twice changes nothing.
# Run from the project folder, after making analysis/videos.csv with analysis/hunt/prep.py: python3 -I analysis/original-series/fix_season_26.py
import csv,collections as C,datetime as D
F="analysis/videos.csv"; SEASON={"2015-05-29":"10","2015-06-12":"12","2015-06-18":"14","2015-08-10":"15"}
db={r["youtube_id"]:r["upload_time_as_listed"][:19] for r in csv.DictReader(open("sources/web-finds/google-sheets/nonbrill_database_2016-02-23.tsv",encoding="utf-8"),delimiter="\t")}
with open(F,encoding="utf-8",newline="") as f: R=list(csv.DictReader(f)); names=list(R[0])
U=[r for r in R if r["series"]=="unnamed"]; rest=[r for r in R if r["series"]!="unnamed"]
for r in [r for r in U if r["season"]=="26"]:
    up=db[r["youtube_id"]]; t=int(D.datetime.strptime(up,"%Y-%m-%d %H:%M:%S").replace(tzinfo=D.timezone.utc).timestamp())
    r["season"],r["time_utc_epoch"]=SEASON[up[:10]],str(t); U.remove(r)
    same=[i for i,q in enumerate(U) if q["season"]==r["season"]]
    U.insert(next((i for i in same if int(U[i]["time_utc_epoch"])>t),same[-1]+1),r); print(r["title"],"to season",r["season"],up)
for i,r in enumerate(U): r["order"]=str(i)
with open(F+".new","w",encoding="utf-8",newline="") as f: w=csv.DictWriter(f,names,lineterminator="\r\n" if b"\r\n" in open(F,"rb").readline() else "\n"); w.writeheader(); w.writerows(U+rest)
import os; os.replace(F+".new",F)
n=C.Counter(int(r["season"]) for r in U); print(len(U),"videos",{s:n[s] for s in sorted(n)})
