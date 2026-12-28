"""The spoken characters of every series as a list by number: seqs() -> {name: array of 0..35, -1 where not held or not one character} (import)"""
import csv,numpy as np
AL="0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"; P="transcripts/"
def by_number(rows,n=None):
    d={int(k):AL.find(c) if len(c)==1 else -1 for k,c in rows}; a=np.full(n or max(d)+1,-1); [a.__setitem__(k,c) for k,c in d.items() if k<len(a)]; return a
def seqs():
    o={}; R=lambda f:list(csv.DictReader(open(P+f,encoding="utf-8")))
    o["NIL"]=np.array([AL.find(c) for c in "".join(open(P+"nil.txt",encoding="utf-8").read().split())])
    o["POINT"]=np.array([AL.find(c) for c in "".join(open(P+"point.txt",encoding="utf-8").read().split())])
    z=np.load("analysis/layout/tab.npz"); k=z["season"]==99
    if not k.any(): k=z["season"]==z["season"].max()
    b=[(int(a),str(c)) for a,c in zip(z["num"][k],z["ch"][k])]; b+=[(int(r["number"]),r["transcript"]) for r in R("brill-recovered.csv")]; o["BRILL"]=by_number(b,29274)
    o["BRILL 50000"]=by_number([(int(r["title"].split()[-1])-50000,r["transcript"]) for r in R("brill-second-channel.csv")])
    for f in ("el","ria","lee"): o[f.upper()]=by_number([(r["number"],r["transcript"]) for r in R(f"twitter/{f}.csv")])
    for f in ("cab","mul"): o[f.upper()]=by_number([(r["number"],r["sound"]) for r in R(f"twitter/{f}-values.csv")])
    return o
if __name__=="__main__":
    for k,v in seqs().items(): print(k,len(v),"held",int((v>=0).sum()),"different",len(set(v[v>=0])),"first","".join(AL[c] if c>=0 else "-" for c in v[:50]))
