"""Step 2, counted by the marks. python -B tally.py"""
from search import *; import collections
K=pickle.load(open(W/"refs.pkl","rb")); D={m:[pickle.load(open(W/f"hits-{m}-{i}of2.pkl","rb")) for i in (0,1)] for m in ("real","back")}; S=D["real"][0]["S"]; I=D["real"][0]["I"]; O={m:D[m][0]["out"]+D[m][1]["out"] for m in D}
good=lambda o:o[7]>=.5 and o[8]<.6*o[7]
for kind in ("ref","own"):
    b=[o for o in O["back"] if o[1]==kind and good(o)]; top=max([o[7] for o in b],default=.5); print("\n%s: backwards, places by the marks for likeness and speed: %d of %d pieces, highest %.2f"%({"ref":"⊕BELT and ⊕RATE","own":"the ⊕BROTHER soundtracks among one another"}[kind],len({o[0] for o in b}),len(D["back"][0]["I"]),top))
    M=[o for o in O["real"] if o[1]==kind and good(o) and o[7]>top]
    if kind=="own": M=[o for o in M if not (o[3]==0 and S[o[2]]["cls"]==S[o[0]]["cls"] and S[o[2]]["group"]==S[o[0]]["group"])]
    n=collections.Counter(S[i]["cls"] for i in I); 
    for c in ("eight","13","32","16"):
        m=[o for o in M if S[o[0]]["cls"]==c]; w={o[0] for o in m}; f={o[0] for o in m if kind=="ref" and K[o[2]]["file"]}; print("  %-5s %3d pieces passed the rules; matched %d%s; at speeds: %s"%(c,n[c],len(w),", %d of them by a sound judged a file"%len(f) if kind=="ref" else "",dict(collections.Counter(round(o[3],3) for o in m).most_common(8))))
    for o in sorted([o for o in M if S[o[0]]["cls"]=="eight"],key=lambda o:-o[7])[:25]:
        s=S[o[0]]; r=K[o[2]] if kind=="ref" else S[o[2]]; print("    %.2f (off %.2f)  %d %s %.2f s, %.2f s long, %d times, in %s  =  %s %.2f s%s, %+.3f semitones"%(o[7],o[8],s["k"],s["side"],s["a"],s["L"],s["n"],s["tracks"],(r["k"]+r["c"]) if kind=="ref" else "%d %s"%(r["k"],r["side"]),r["a"]," FILE" if kind=="ref" and r["file"] else "",o[3]))
A=collections.Counter(); G=collections.Counter(); T=collections.Counter(); hit={o[0] for o in O["real"] if o[1]=="ref" and good(o)}
for i,s in enumerate(S):
    if s["cls"]=="eight": A["all"]+=s["time"]; A["judged"]+=s["time"]*(i in set(I))
print("\nshare of the time of the sounds of the eight that lies in groups whose example passed the rules: %.2f"%(A["judged"]/A["all"]))
for m in ("real","back"): v=[o for o in O[m] if o[1]=="ref" and good(o) and S[o[0]]["cls"]=="eight"]; print("eight against ⊕BELT and ⊕RATE,",m,": pieces with 0.5 or more:",len({o[0] for o in v}),"highest %.2f"%max([o[7] for o in v],default=0))
M=[o for o in O["real"] if o[1]=="own" and good(o) and o[7]>.68]; Q=collections.defaultdict(set)
for o in M:
    a,b=S[o[0]]["k"],S[o[2]]["k"]; Q[min(a,b),max(a,b),"same speed" if o[3]==0 else "another speed"].add(o[0])
print("pairs of soundtracks (number of pieces):",", ".join("%d-%d %s %d"%(*k,len(v)) for k,v in sorted(Q.items())))
v=sorted([o for o in M if o[3]!=0 and {S[o[0]]["cls"],S[o[2]]["cls"]}!={"16"}],key=lambda o:-o[7]); print("another speed:",len({o[0] for o in v}),"pieces")
for o in v[:40]: a,b=S[o[0]],S[o[2]]; print("    %.2f (off %.2f) %d %s %.2f s = %d %s %.2f s, %+.2f"%(o[7],o[8],a["k"],a["side"],a["a"],b["k"],b["side"],b["a"],o[3]))
w={S[o[0]]["group"] for o in M if S[o[0]]["cls"]=="eight" and S[o[2]]["cls"]!="eight"}; print("pieces of the eight also in 13, 16 or 32:",len({o[0] for o in M if S[o[0]]["cls"]=="eight" and S[o[2]]["cls"]!="eight"}))
