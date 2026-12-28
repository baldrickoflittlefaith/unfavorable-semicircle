"""judge.py : the verdict 1 of CHECKS.txt from rate-*.jsonl"""
import json,pathlib
H=pathlib.Path(__file__).resolve().parent; R=[json.loads(l) for f in sorted(H.glob("rate-*.jsonl")) for l in open(f)]; R=[r for r in R if "M" in r]; Z={r["name"]:r for r in R}
M=lambda r:r["Mr"]<=2; W=lambda r:min(r["Wlr"],r["Wbr"])<=2
def row(r): return "%-28s %-11s M %8.1f (%4d) %s | 100-400: %7.1f (%4d) | Wlow %10.1f (%4d) Wband %10.1f (%4d) %s | K %6.1f (%4d)"%(r["name"],r["curve"],r["M"],r["Mr"],"M" if M(r) else "-",r["M100"],r["M100r"],r["Wlow"],r["Wlr"],r["Wband"],r["Wbr"],"W" if W(r) else "-",r["K"],r["Kr"])
print("figures in brackets: how many of 2,000 other lengths are as high"); G=lambda p:[r for r in R if r["name"].startswith(p)]
real=[r for r in R if not r["name"].startswith("made/") and r["name"] not in("one-offs/retio","one-offs/wingset")]; g=dict(retio=[Z["one-offs/retio"]],wingset=[Z["one-offs/wingset"]],real=real,**{k:G("made/%s_"%k) for k in "PUTI"},L=G("made/L"))
for k,v in g.items(): print("\n==",k,len(v),"sounds; M present in",sum(map(M,v)),"; of these W present in",sum(W(r) for r in v if M(r)),"; W present in all",sum(map(W,v))); [print(row(r)) for r in sorted(v,key=lambda r:r["name"])]
w=Z["one-offs/wingset"]; print("\nWINGSET each curve:",w["each"],"\nWINGSET lines 1 to 16 in the wave:",w["lines"]); c=lambda k:[r for r in g[k] if M(r)]; rt=g["retio"][0]; p,t=c("P"),c("T"); v={"retio M and not W":M(rt) and not W(rt),"real at most 1":len(c("real"))<=1,"U at most 1":len(c("U"))<=1,"P and T at least 5":len(p)>=5 and len(t)>=5,"P with W at most 10%":sum(map(W,p))<=.1*len(p),"T with W at least 90%":sum(map(W,t))>=.9*len(t)}
low=min([r["Wlow"] for r in t],default=float("nan")); ok=all(v.values()); print(v,"\nweakest Wlow of a T with M present: %.1f"%low); print("VALID" if ok else "NOT VALID","-> VERDICT 1:","MODULATION" if ok and M(w) and not W(w) and w["Wlow"]<low else "TONE" if ok and M(w) and W(w) and w["Wlow"]>=low else "UNDECIDED")
