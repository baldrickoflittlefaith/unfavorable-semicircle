"""Reads what search.py wrote.   python -I -B report.py WORKFOLDER > search.txt     Names are printed only for files of public products (all but the folder of saved pages)."""
import sys, json, collections, numpy as np
W=sys.argv[1]; R=[]; head=""
for l in open(W+"/results.jsonl"):
    if l.startswith("#"): head=l.strip()
    elif l.endswith("}\n"): R.append(json.loads(l))
print(head); print("files compared",len(R),"| bytes",f"{sum(r['size'] for r in R):,}","| by folder:",", ".join(f"{k} {n}" for k,n in collections.Counter(r["tag"] for r in R).most_common()))
val=sum(r["valid"] for r in R); fl=np.sum([r["flat"] for r in R],0); print(f"valid pieces {val:,} | beginnings of an unchanging height: lowest limit {fl[0]:,}, within .02 of zero {fl[1]:,}, highest limit {fl[2]:,}")
z=[r for r in R if r["flat"][1]]; print("files with an unchanging height near zero inside:",len(z))
luck={k:max(r["luck"].get(k,0) for r in R) for k in ("whole","wC","half","halfC","quarter","quarterC")}; print("LUCK, one shifted list for each file, best of all: ",{k:round(v,3) for k,v in luck.items()})
nm=lambda r: r["name"] if r["tag"]!="sources" else "(a saved page)"
for part,g in (("whole",["whole"]),("half",["half1","half2"]),("quarter",["quarter%d"%i for i in range(1,5)])):
    for m,lk in (("J",luck[part]),("C",luck[{"whole":"wC","half":"halfC","quarter":"quarterC"}[part]])):
        mark=.5 if part=="whole" else max(.5,lk+.05); t=sorted(((r["best"][k+" "+m][0],k,r) for r in R for k in g if k+" "+m in r["best"]),key=lambda t:-t[0]); print(f"{part} {m}: mark {mark:.3f}; at the mark {sum(x[0]>=mark for x in t)}; best:")
        for v,k,r in t[:5]: b=r["best"][k+" "+m]; print("   %.3f %s changes %.2f silence %.2f, byte %d, %s | %s | %d bytes | %s"%(v,k,b[3],b[4],b[1],b[2],nm(r),r["size"],r["sha"]))
print("the programs of the left side:")
for r in R:
    if r["name"].lower() in ("doom3.exe","9166.exe","8834.exe","doom3ded.exe") or r["name"]=="gamex86.dll" and r["size"]>5e6: b=r["best"]; print("  ",r["name"],r["size"],r["sha"],"| J %.3f"%b["whole J"][0],"C %.3f"%b["whole C"][0],"| best half J %.3f"%max(b[k][0] for k in ("half1 J","half2 J")),"| best quarter J %.3f"%max(b["quarter%d J"%i][0] for i in range(1,5)))
s=[r for r in R if 212900<=r["size"]<=220300]; print("files of 212,900 to 220,300 bytes:",len(s),"| best J %.3f, C %.3f"%(max(r["best"].get("whole J",[0])[0] for r in s),max(r["best"].get("whole C",[0])[0] for r in s)))
