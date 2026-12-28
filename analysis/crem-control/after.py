"""after.py WORKDIR : counts chosen after the results were seen; no marks. Needs numpy and scipy, ffmpeg and the recordings"""
import sys,json,numpy as np; from distort import load,SR
W=sys.argv[1]; R={s:json.load(open(f"{W}/r/{s}.json")) for s in "main strength times small cremtest cremwords".split()}; C=json.load(open(W+"/cases.json")); M=R["main"]; ID=list(M); S=R["strength"]
print("five pieces: score of the true order and number of wrong orders as good (CREM lines 1-6: 21.2 and 4)")
v=[(M[i][k]["score"],M[i][k]["order_good"]) for i in ID for k in("five A1","five B1","five A2") ]; w=[(M[i][k]["score"],M[i][k]["order_good"]) for i in ID for k in("five wrong A","five wrong B")]
for a,b in((-99,5),(5,10),(10,15),(15,30),(30,999)): z=[g for s,g in v if a<=s<b]; y=[g for s,g in w if a<=s<b]; print(f"  score {a} to {b}: right text {len(z)} times, order first {sum(g==0 for g in z)}, 1-4 as good {sum(1<=g<=4 for g in z)} | text on another reading {len(y)} times")
print("six pieces, highest score of a text on another reading:",round(max(M[i]["wrong "+k]["score"] for i in ID for k in "AB"),1)); v=[M[i][k]["harvest"] for i in ID for k in("A1","B1","A2")]
for t in(10,15,20,50): z=[x for x in v if x["score"]>=t]; print(f"  right text scoring {t} or more: {len(z)}, of these it leads all 200 in {sum(x['leads'] for x in z)}, all orders in {sum(x['order_good']==0 for x in z)}")
print("times, cases whose main test leads")
for k in "AB": e=np.array([np.array(R["times"][i][k])-R["times"][i]["true"] for i in ID if M[i][k+"1"]["harvest"]["leads"]])[:,1:].ravel(); print(f"  {k}: {len(e)} starts, middle error {np.median(e):+.2f}, 90% within {np.percentile(abs(e),90):.2f}, after adding 0.7 s 90% within {np.percentile(abs(e+.7),90):.2f}")
d=[]
for c in C:
    x=load(f"{W}/audio/{c['file']}",max(0,c["a"]-.5),c["b"]+.5); o=max(0,c["a"]-.5); r=lambda t,u: 10*np.log10((x[int((t-o)*SR):int((u-o)*SR)]**2).mean()+1e-10)
    for t in c["starts"][1:]: d.append((r(t-.3,t-.05),r(t+.05,t+.3)))
d=np.array(d); print(f"true starts, check by loudness: 0.05-0.3 s after the start is louder than 0.05-0.3 s before it in {np.mean(d[:,1]>d[:,0]):.0%} of {len(d)}, by {np.median(d[:,1]-d[:,0]):.0f} dB in the middle")
X=[(x,k,M[i][k+"1"]["harvest"]["leads"]) for i in ID for x in R["small"][i] for k in "AB"]
print("exchanged words, both kinds: wrong word fits better / true word fits better, 7 of 8 treatments, by at least 2 | 3 | 4 points")
for cl in("small","article","article left out","content","and before"):
    for nm,only in(("all cases",0),("cases that lead",1)):
        z=[np.array(x[k]) for x,k,l in X if x["kind"]==cl and (l or not only)]; f=lambda t: f"{sum(a.mean()>=t and (a>0).sum()>=7 for a in z)}/{sum(a.mean()<=-t and (a<0).sum()>=7 for a in z)}"; print(f"  {cl:16s} {nm:16s} n={len(z):4d}  {f(2)} | {f(3)} | {f(4)}")
for old,new in(("is","as"),("as","is")): z=[np.mean(x[k]) for x,k,l in X if x["old"]==old and x["new"]==new]; print(f"  said '{old}', against '{new}': {len(z)} values, from {min(z):+.1f} to {max(z):+.1f}, at least 3 for the wrong word {sum(a>=3 for a in z)}, for the true word {sum(a<=-3 for a in z)}")
o=R["cremtest"]["lines 1-6"]["best_orders"]; print("CREM lines 1-6, best orders of the 5 fitted pieces:",o)
