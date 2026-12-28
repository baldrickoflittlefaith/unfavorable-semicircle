"""Shared by the scripts here: the original series in order, with both clocks. Run everything from the project folder with python3 -I."""
import csv,datetime as D,collections as C,numpy as np
U=D.timezone.utc
P=lambda s:int(D.datetime.strptime(s[:19],"%Y-%m-%d %H:%M:%S").replace(tzinfo=U).timestamp())
f=lambda t,k="%d %b %H:%M:%S":D.datetime.fromtimestamp(int(t),U).strftime(k)
DB="sources/web-finds/google-sheets/nonbrill_database_2016-02-23.tsv"
def kind(c):
    if not c: return "unread"
    if c.startswith("ABCDEF"): return "whole"
    if len(c)==1: return "01" if c in "01" else "digit" if c.isdigit() else "letter"
    return {"loud tone":"tone","silence":"silence"}.get(c,"music" if c.startswith("odd") else "knocks" if c.split()[0] in("thumping","quiet","scraping") else "noise" if c else "unread")
def load():
    """Rows in the order of videos.csv (file time), with up = upload time in the community database, file = the file's own time.
    Three files of season 10 were rewritten on 10 June, 12 days after they were uploaded; they go where their upload time says."""
    up={r["youtube_id"]:P(r["upload_time_as_listed"]) for r in csv.DictReader(open(DB,encoding="utf-8"),delimiter="\t")}
    R=[r for r in csv.DictReader(open("analysis/videos.csv",encoding="utf-8")) if r["series"]=="unnamed"]
    for r in R:
        r["season"]=int(r["season"]); r["up"]=up[r["youtube_id"]]; r["file"]=int(r["time_utc_epoch"]); r["kind"]=kind(r["char"]); v=[int(float(r[k] or -1)) for k in "rgb"]; r["seen"]=min(v)>=0; r["rgb"]=[max(0,x) for x in v]
    late=[r for r in R if r["file"]-r["up"]>86400*3]
    for r in late: R.remove(r); r["file"]=r["up"]
    for r in late:
        same=[i for i,q in enumerate(R) if q["season"]==r["season"]]; R.insert(next((i for i in same if R[i]["file"]>r["up"]),same[-1]+1),r)
    return R,late
def energy(a,b):
    """Energy distance between two sets of colours: 0 when they are the same mix."""
    d=lambda x,y:np.sqrt(((x[:,None]-y[None])**2).sum(2)).mean(); return 2*d(a,b)-d(a,a)-d(b,b)
