"""Makes parts.tsv (one row per series) and videos.tsv (which series each video is in, in order) from breaks.json and widths.json.
Run last: nice python3 -I analysis/original-series/parts/parts.py
Which width is drawn, and how sure it is:
  measured  luck 1% or less in widths.txt. The distance seen, so lost videos make it a little short of the true width
  weak      luck 2 to 5%, or the clearest distance is also the one the community picked by eye
  stated    given by the creator: "10 x 10" just before season 23; "small square" for season 25's nine videos (2022 answers)
  guess     the community's choice by eye. We find no support for it
  none      nobody has a width
Two are set by hand: 16 is drawn at 100, the clean end's distance (99 is a hair stronger overall); 7a is drawn at 7b's width, being the same picture."""
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
H=os.path.dirname(os.path.abspath(__file__))+"/"; R,_=load(); B={b["place"]:b for b in json.load(open(H+"breaks.json"))}; W=json.load(open(H+"widths.json"))
cut=[0]+sorted(i for i,b in B.items() if b["verdict"]=="break")+[len(R)]; seen=C.Counter(R[a]["season"] for a in cut[:-1]); used=C.Counter()
NOTE={"4":"about 70, doubled at 140","5":"67 to 72 all show; 140 too","7a":"the same picture as 7b, started and dropped; drawn at 7b's width","7b":"starts 7a's picture again","16":"100 in the clean end of the season","17":"95 is the average; 98 is commonest in the last third",
"19":"five pixels of season 2, see small_seasons.txt","23":"the nameless video says 10 x 10, and there are exactly 100","24":"six pixels of season 25's nine","25":"nine videos, 3 x 3"}
STATED={"23":10,"24":3,"25":3}
SOUND={"music":"pieces of DELOCK","tone":"loud tones","knocks":"knocks and scrapes","noise":"harsh noise"}
# sure: three or four signs (PAUSE, SOUND, PALETTE new, MIX jump), or a pause of a day or more, or the later run starts the earlier picture again
# (7b, see restart.txt; 25, see small_seasons.txt). Otherwise likely.
AGAIN={"7b","25"}
sure=lambda b,n:"" if b is None else "sure" if n in AGAIN or b["pause"]>=1440 or b["is_pause"]+b["sound"]+(b["palette"]=="new")+(b["colours"]=="jump")>=3 else "likely"
# A few listed upload times are hours later than the file itself; the earlier of the two is used when they differ by over 10 minutes
when=lambda r:min(r["up"],r["file"]) if abs(r["up"]-r["file"])>600 else r["up"]
rows=[];place=[]
for a,b in zip(cut,cut[1:]):
    v=R[a:b]; s=str(v[0]["season"]); used[s]+=1; name=s+("" if seen[int(s)]==1 else "ab"[used[s]-1]); k=C.Counter(r["kind"] for r in v); w=W.get(name,{}); com=w.get("community")
    snd="0 and 1 only" if set(k)<={"01"} else "digits only" if set(k)<={"01","digit"} else "all characters" if k["letter"] else SOUND.get(max(k,key=k.get),"silence")
    if name in STATED: width,how=STATED[name],"stated"
    elif name=="7a": width,how=W["7b"]["top"][0],"weak"
    elif not w: width,how="","none"
    elif w["luck"]<=.01: width,how=w["top"][0],"measured"
    elif w["luck"]<=.05 or w["top"][0]==com: width,how=w["top"][0],"weak"
    elif com: width,how=com,"guess"
    else: width,how="","none"
    if name=="16": width=100
    t=sorted(map(when,v)); x=B.get(a); f2=lambda q:f(q,"%Y-%m-%d %H:%M:%S")
    rows.append([name,s,v[0]["title"],v[-1]["title"],f2(t[0]),f2(t[-1]),len(v),snd,width,how,NOTE.get(name,""),"" if x is None else f"{x['pause']:.0f}",sure(x,name)])
    place+=[(r["youtube_id"],name,i) for i,r in enumerate(v)]
head="part season first last start_utc end_utc count sound width width_is width_note pause_before_min break_before".split()
open(H+"../parts.tsv","w",encoding="utf-8").write("\n".join("\t".join(map(str,r)) for r in [head]+rows)+"\n")
open(H+"videos.tsv","w").write("youtube_id\tpart\tplace\n"+"\n".join("\t".join(map(str,r)) for r in place)+"\n")
print(len(rows),"parts,",sum(r[6] for r in rows),"videos"); [print(*r,sep="\t") for r in rows]
