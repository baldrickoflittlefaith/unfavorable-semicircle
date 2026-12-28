"""people.py VERSEDIR : CHECKS.txt, 7. From the project folder; needs numpy and numba (for the poem's text in ../poem/crem/score.py)"""
import sys,re,csv,os,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H,"..","poem","crem")); from score import L,verse,stretches
src=open(H+"/control.py").read(); exec(src[src.index("STOP=set("):src.index("CR=V.S")]); toks=lambda s: re.sub(r"[^a-z ]"," ",s.lower().replace("'","").replace("’","").replace("-"," ")).split(); cont=lambda s:[w for w in toks(s) if w not in STOP]
EQ={"exact":lambda a,b:a==b,"first five letters":lambda a,b:a[:5]==b[:5]}
def match(P,g,eq):
    """places of the poem's words found, in order"""
    D=np.zeros((len(P)+1,len(g)+1),int)
    for i in range(len(P)):
        for j in range(len(g)): D[i+1,j+1]=D[i,j]+1 if eq(P[i],g[j]) else max(D[i,j+1],D[i+1,j])
    i,j=len(P),len(g); S=set()
    while i and j:
        if eq(P[i-1],g[j-1]) and D[i,j]==D[i-1,j-1]+1: S.add(i-1); i-=1; j-=1
        elif D[i-1,j]>=D[i,j-1]: i-=1
        else: j-=1
    return S
def count(P,parts,eq):
    M=[match(P,g,eq) for g in parts]; n=sum(map(len,parts)); return len(set().union(*M)),n,sum(map(len,M)),set().union(*M)
real=" ".join(L[:11]).lower(); P=cont(real); O=[cont(s) for s in stretches(verse(sys.argv[1]),len(real),1000,np.random.default_rng(7),2)]; half=len(cont(" ".join(L[:5])))
print(f"content words of lines 1 to 12: {len(P)} ({half} in lines 1 to 6): {' '.join(P)}")
def show(name,sets):
    """sets: list of versions, each a list of texts matched one by one; the mean over versions is given"""
    for lab,eq in EQ.items():
        R=[count(P,[cont(t) for t in v],eq) for v in sets]; f=np.mean([r[0]/len(P) for r in R]); w=[1-r[2]/r[1] for r in R if r[1]]; found=[r[0] for r in R]
        bad=f"{np.mean(w):4.0%}" if w else "-"
        few=sets if len(sets)<4 else sets[::9]; ch=[np.mean([count(o,[cont(t) for t in v],eq)[0]/len(o) for v in few]) for o in (O if len(sets)<4 else O[::20])]
        first=np.mean([len([i for i in r[3] if i<half]) for r in R])
        print(f"{name:42s} {lab:18s} found {np.mean(found):5.1f} of {len(P)} = {f:4.0%} (lines 1-6: {first:.1f}, 7-12: {np.mean(found)-first:.1f}) | given {np.mean([r[1] for r in R]):6.1f}, wrong {bad} | other verse: mean {np.mean(ch):4.1%}, best {max(ch):4.0%}, as good {np.mean(np.array(ch)>=f-1e-9):.1%}"+(f" | {' '.join(P[i] for i in sorted(R[0][3]))}" if len(R)==1 else ""))
for l in open(H+"/people.txt"):
    if l[0]!="#": n,t=l.rstrip("\n").split("\t"); show(n,[[t]])
D=os.path.join(H,"..","voice-hunt","results"); W=list(csv.DictReader(open(D+"/crem-whisper.tsv"),delimiter="\t",quoting=csv.QUOTE_NONE)); K=list(csv.DictReader(open(D+"/crem-parakeet.tsv"),delimiter="\t",quoting=csv.QUOTE_NONE))
def key(r): _,c,s,*t=r["file"][:-4].split("_"); return s,(c,*t)
def table(R,col): 
    T={}
    for r in R: s,t=key(r); T.setdefault(t,{})[s]=r[col] or ""
    assert len(T)==90 and all(len(v)==5 for v in T.values()); return T
for n,R,c in(("Whisper large-v3",W,"en"),("Parakeet v2",K,"parakeet_v2"),("Parakeet v3",K,"parakeet_v3")):
    T=table(R,c); show(n+", as heard",[list(T["mix","s1","flat","d0"].values())]); show(n+", mean of 90 versions",[list(v.values()) for v in T.values()])
best={}
for r in W:
    s,_=key(r)
    if r["en"] and (s not in best or float(r["lp_en"])>float(best[s]["lp_en"])): best[s]=r
show("Whisper large-v3, surest of its versions",[[r["en"] for r in best.values()]])
