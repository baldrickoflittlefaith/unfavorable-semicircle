"""report.py WORKDIR : counts everything CHECKS.txt asks for, from WORKDIR/r/*.json (kept here as results.json) and cases.json. Needs numpy only"""
import sys,json,os,numpy as np
from collections import Counter
W=sys.argv[1]; R={s:json.load(open(f"{W}/r/{s}.json")) for s in "clean crem strength memory main lines times small cremtest cremwords".split() if os.path.exists(f"{W}/r/{s}.json")}; C=json.load(open(W+"/cases.json")); N=20
ID=[c["id"] for c in C]; LK=ID[:N]; FA=ID[N:]; M=R["main"]; S=R["strength"]
print("1. THE CASES. good = how many of 100 wrong orders / 100 other verses fit as well as the true text\ncase                             words speed clean memory | kind A: step order verse | kind B: step order verse | stronger A, B      | on another reading A, B")
for i in ID:
    c=C[ID.index(i)]; m=M[i]; g=lambda v:f"{v['order_good']:3d}/{v['verse_good']:<3d}"
    print(f"{i:32s} {c['words']:4d}  {R['clean'][i]['factor']:.2f} {R['clean'][i]['share']:4.0%}  {R['memory'][i]['share']:4.0%}  |  {S[i]['A']['step'][0]+1:2d}  {g(m['A1']['harvest'])} {m['A1']['harvest']['score']:6.1f} |  {S[i]['B']['step'][0]+1:2d}  {g(m['B1']['harvest'])} {m['B1']['harvest']['score']:6.1f} | {g(m['A2']['harvest'])} {g(m['B2']['harvest'])} | {g(m['wrong A'])} {g(m['wrong B'])}")
print("\nmemory of the program for CREM's text:",{k:round(v["share"],2) for k,v in R["memory"].items() if k.startswith("CREM")})
print("\n2. LIKENESS to CREM (level 1, mean of all cases; spread)")
me=R["crem"]["measure"]
for k in("crest_db","pause_below_loud_db","middle_below_loud_db","voiced"): print(f"  {k:22s} CREM {me[k]:6.2f}"+"".join(f" | kind {q} {np.mean([S[i][q]['measure'][k] for i in ID]):6.2f} ({np.std([S[i][q]['measure'][k] for i in ID]):.2f})" for q in "AB"))
for part in("loud","quiet"): print(f"  spectrum, {part:5s} moments, 13 bands 60 Hz to 11 kHz: CREM",me[part][:13]); [print(f"     kind {q}: mean {np.round(np.mean([S[i][q]['measure'][part] for i in ID],0)[:13],1).tolist()}, mean distance {np.mean([np.abs(np.array(S[i][q]['measure'][part][:13])-me[part][:13]).mean() for i in ID]):.1f} dB") for q in "AB"]
print("\n3. MAIN TEST")
for nm,I in(("little-known",LK),("famous",FA)):
    for k in("A1","B1","A2","B2"):
        J=[i for i in I if not(k[1]=="2" and S[i][k[0]]["step"][0]==S[i][k[0]]["step"][1])]
        if not J: continue
        for w in("harvest","broad","plain"):
            v=[M[i][k][w] for i in J]; print(f"  {nm:12s} {k} {w:8s}: leads {sum(x['leads'] for x in v):2d} of {len(v)} | beats all orders {sum(x['order_good']==0 for x in v):2d}, all verse {sum(x['verse_good']==0 for x in v):2d} | score middle {np.median([x['score'] for x in v]):5.1f}, from {min(x['score'] for x in v):5.1f} to {max(x['score'] for x in v):5.1f} | lead over best wrong order, middle {np.median([x['score']-x['order_best'] for x in v]):5.1f}, over best verse {np.median([x['score']-x['verse_best'] for x in v]):5.1f}")
    for k in "AB": v=[M[i]["wrong "+k] for i in I]; print(f"  {nm:12s} {k} text on another reading: leads {sum(x['leads'] for x in v)} of {len(v)} | beats all orders {sum(x['order_good']==0 for x in v)}, all verse {sum(x['verse_good']==0 for x in v)} | middle rank among orders {np.median([x['order_good'] for x in v]):.0f}, among verse {np.median([x['verse_good'] for x in v]):.0f}, score middle {np.median([x['score'] for x in v]):.1f}, highest {max(x['score'] for x in v):.1f}")
ok=[(R["memory"][i]["share"],M[i][k]["harvest"]["score"]) for i in ID for k in("A1","B1")]; print("  link between memory and score over all cases:",round(float(np.corrcoef(np.array(ok).T)[0,1]),2))
if "lines" in R:
    print("\nSINGLE LINES (level 1)")
    for nm,I in(("little-known",LK),("famous",FA)):
        for k in "AB":
            a=[x for i in I for x in R["lines"][i][k]]; h=[x for i in I if M[i][k+"1"]["harvest"]["leads"] for x in R["lines"][i][k]]; f=[x for x in a if x["impostor_good"] is not None]; fh=[x for x in h if x["impostor_good"] is not None]
            z=lambda v,q: f"{sum(x[q]==0 for x in v)} of {len(v)} ({sum(x[q]==0 for x in v)/max(1,len(v)):.0%})"
            print(f"  {nm:12s} kind {k}: true lines that pass {z(a,'good')}; in cases whose main test leads {z(h,'good')} | lines not read there that pass {z(f,'impostor_good')}; in cases that lead {z(fh,'impostor_good')}")
print("\nFIVE PIECES, all 119 wrong orders: how many fit as well as the true order")
for k in("five A1","five B1","five A2","five B2","five wrong A","five wrong B"):
    J=[i for i in ID if not(k[-1]=="2" and S[i][k[5]]["step"][0]==S[i][k[5]]["step"][1])]; v=sorted(M[i][k]["order_good"] for i in J); print(f"  {k:13s} first {sum(x==0 for x in v)} of {len(v)}, 1-4 as good {sum(1<=x<=4 for x in v)}, 5-11 {sum(5<=x<=11 for x in v)}, more {sum(x>11 for x in v)} | {v}")
if "times" in R:
    print("\n4. TIMES of the starts of the pieces, error in seconds (plus = too late)")
    for k in("clean","A","B"):
        e=np.array([[a-b for a,b in zip(R["times"][i][k],R["times"][i]["true"])] for i in ID]); j=e[:,1:].ravel(); print(f"  {k:6s} pieces 2 to 6: middle error {np.median(j):+.2f}, size middle {np.median(abs(j)):.2f}, 90% within {np.percentile(abs(j),90):.2f}, largest {abs(j).max():.2f} | first piece: middle {np.median(e[:,0]):+.2f}, 90% within {np.percentile(abs(e[:,0]),90):.2f}")
def settled(v): m=np.mean(v); return 1 if m>=3 and sum(x>0 for x in v)>=7 else -1 if m<=-3 and sum(x<0 for x in v)>=7 else 0
if "small" in R:
    print("\n6. EXCHANGED WORDS. The reader said the old word. Settled = 3 points or more, 7 of 8 treatments. Commoner = by the program on the comparison sound")
    for cl in("small","article","article left out","content","and before"):
        for k in "AB":
            out=[]
            for lab,t in(("new word commoner",1),("new word rarer",-1)):
                v=[x for i in ID for x in R["small"][i] if x["kind"]==cl and x["prior"]*t>0]; s=[settled(x[k]) for x in v]; d=[np.mean(x[k]) for x in v]; n=max(1,len(v))
                out.append(f"{lab} ({len(v)}): settled for the wrong word {s.count(1)} ({s.count(1)/n:.0%}), for the true word {s.count(-1)} ({s.count(-1)/n:.0%}), leans to the wrong word {sum(x>0 for x in d)/n:.0%}, middle {np.median(d) if d else 0:+.1f}, wrong by 4 or more {sum(x>=4 for x in d)}")
            print(f"  {cl:16s} {k} | "+" | ".join(out))
    v=[(i,x) for i in ID for x in R["small"][i] if {x["old"],x["new"]}=={"is","as"}]; print("  only is/as:"); [print(f"     said {x['old']}, against {x['new']}: prior {x['prior']:+.1f}, A {np.mean(x['A']):+.1f}, B {np.mean(x['B']):+.1f}  ({i})") for i,x in v]
if "cremtest" in R: print("\n5. CREM"); [print("  ",k,json.dumps(v)) for k,v in R["cremtest"].items()]
if "cremwords" in R:
    print("\nCREM's words: written > other; plus = the other fits better"); [print(f"   {k:45s} prior {v['prior']:+.1f} | HARVEST as comparison {np.mean(v['harvest']):+.1f} ({sum(x>0 for x in v['harvest'])} of 8) | BROAD {np.mean(v['broad']):+.1f} ({sum(x>0 for x in v['broad'])} of 8)") for k,v in R["cremwords"].items()]
