# Do the small seasons reuse each other's pictures? Exact background colours shared between seasons, with place, letter and dot.
# Run from the project folder: python3 -I analysis/original-series/small_seasons.py > analysis/original-series/small_seasons.txt
import csv,datetime as D
db={r["youtube_id"]:r["upload_time_as_listed"] for r in csv.DictReader(open("sources/web-finds/google-sheets/nonbrill_database_2016-02-23.tsv",encoding="utf-8"),delimiter="\t")}
R=[r for r in csv.DictReader(open("analysis/videos.csv",encoding="utf-8")) if r["series"]=="unnamed"]
S={}
for r in R: r["up"]=db[r["youtube_id"]]; r["c"]=tuple(int(r[k]) for k in "rgb"); S.setdefault(int(r["season"]),[]).append(r)
for v in S.values(): v.sort(key=lambda r:(r["up"],int(r["time_utc_epoch"])))
def ch(r): return r["char"] if len(r["char"])<9 else "A..9" if r["char"].startswith("ABCDEF") else r["char"]
for small in (18,19,21,22,23,24,25):
    A=S[small]; print(f"\nseason {small}, {len(A)} videos: how many of its exact colours are in each other season")
    for s,v in sorted(S.items()):
        if s==small: continue
        B={x["c"] for x in v}; n=sum(a["c"] in B for a in A)
        if n: print(f"   season {s}: {n} of {len(A)}  ({len(B)} colours there)")
for small,big in ((19,2),(24,25)):
    print(f"\nseason {small} against season {big}, by upload time")
    for a in S[small]: print("  ",a["up"],a["title"],ch(a),a["c"],"->",[(i,x["title"],ch(x)) for i,x in enumerate(S[big]) if x["c"]==a["c"]])
print("\nseason 25 in upload order:",[(ch(x),x["c"]) for x in S[25]])
print("season 2 in upload order, first 12:",[(ch(x),x["c"]) for x in S[2][:12]])
print("season 2 in file order, first 12:",[(ch(x),x["c"]) for x in sorted(S[2],key=lambda r:int(r["order"]))[:12]])
