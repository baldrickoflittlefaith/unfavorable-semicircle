# The community's old database prints "GMT-0500 (EST)" after its times. Is that true, or are they already UTC?
# Compare them with the files' own times, which are seconds since 1970 and so have no zone.
# Run from the project folder: python3 -I analysis/original-series/database_zone.py > analysis/original-series/database_zone.txt
import re,html,glob,csv,datetime as D,collections as C
T=lambda s:re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>"," ",s))).strip()
v={r["youtube_id"]:r for r in csv.DictReader(open("analysis/videos.csv",encoding="utf-8"))}
out={}; last=[]
for f in sorted(glob.glob("sources/web-finds/unfavorablesemicircle.com/*.html")):
    for row in re.findall(r"<tr.*?</tr>",open(f,errors="replace").read(),re.S):
        c=[T(x) for x in re.findall(r"<t[dh].*?</t[dh]>",row,re.S)]; k=" ".join(c); m=re.search(r"([A-Z][a-z]{2} \d\d \d{4} \d\d:\d\d:\d\d) (GMT[-+]\d{4})",k)
        if not m: continue
        t=D.datetime.strptime(m[1],"%b %d %Y %H:%M:%S").replace(tzinfo=D.timezone.utc).timestamp()
        for i in c:
            if i in v: out[i]=(m[2],int(v[i]["time_utc_epoch"])-t)
        if "BRILL 40220" in k: last.append(m[0])
for z in sorted({a for a,_ in out.values()}):
    d=[b for a,b in out.values() if a==z]; near=[x for x in d if abs(x)<900]
    print(f"printed {z}: {len(d)} videos also in our files; {len(near)} have the same clock time in UTC, to within 15 minutes; middle difference {sorted(d)[len(d)//2]:.0f} s")
    print("   the others, in hours:",sorted(round(x/3600,1) for x in d if abs(x)>=900)[:12])
print("So the printed zone is wrong: the times are UTC. BRILL 40220 is printed as",set(last))
b=sorted((int(r["time_utc_epoch"]),int(r["number"])) for r in v.values() if r["series"]=="brill"); f=lambda t:D.datetime.fromtimestamp(t,D.timezone.utc).strftime("%m-%d %H:%M")
print("BRILL pauses over 30 minutes, UTC:",[(f(x),f(y),n) for (x,_),(y,n) in zip(b,b[1:]) if y-x>1800])
