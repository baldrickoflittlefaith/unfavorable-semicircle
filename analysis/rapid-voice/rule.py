"""Step 4, the rule.  PY -B analysis/rapid-voice/rule.py WORK FEATURES cv | fix C | held [FEATURES2]
cv: training half, sources left out in turn. fix: learns and writes rule.json. held: the held-out half, once."""
import sys,json,re,numpy as np; from sklearn.linear_model import LogisticRegression; sys.path.insert(0,"analysis/rapid-voice"); from features import NAMES
W,FT,mode=sys.argv[1:4]; T=[l.rstrip("\n").split("\t") for l in open(W+"/list.tsv")]; SP=("reading","list","computer voice"); X=np.load(f"{W}/{FT}.npz")
def source(r):
    n=r[0]; m=re.search(r"cawein|guiney|rice|mckinney|smith|hensley|shorter",n); return m[0] if m else re.sub(r"-\d+$","",n) if r[1] in("record","channel music","drums","engine or machine","noise with a beat") else n
def learn(rows,C):
    A=np.concatenate([X[r[0]] for r in rows]); y=np.concatenate([[r[1] in SP]*len(X[r[0]]) for r in rows]); w=np.concatenate([[1/len(X[r[0]])]*len(X[r[0]]) for r in rows]); w=w*np.where(y,.5/w[y].sum(),.5/w[~y].sum())*len(rows); m=A.mean(0); s=A.std(0)+1e-6; c=LogisticRegression(C=C,max_iter=5000).fit((A-m)/s,y,sample_weight=w); return dict(m=m.tolist(),s=s.tolist(),w=c.coef_[0].tolist(),b=float(c.intercept_[0]))
def score(k,Z): return (np.clip((Z-np.array(k["m"]))/np.array(k["s"]),-4,4)@np.array(k["w"])+k["b"])
def limit(p,n):
    g=np.sort(np.r_[p,n]); g=(g[1:]+g[:-1])/2; e=[abs(np.mean(p>t)-np.mean(n<=t)) for t in g]; i=np.flatnonzero(np.array(e)<=min(e)+1e-9); return float(np.median(g[i]))
def table(R,S,t):
    p=np.array([r[1] in SP for r in R]); print(f"speech found {np.sum(S[p]>t)} of {p.sum()} ({np.mean(S[p]>t):.2f}); others refused {np.sum(S[~p]<=t)} of {(~p).sum()} ({np.mean(S[~p]<=t):.2f}); order right (area) {np.mean(S[p][:,None]>S[~p][None]):.3f}")
    for k in sorted(set(r[1] for r in R)): q=np.array([r[1]==k for r in R]); print(f"   {k}: called speech {np.sum(S[q]>t)} of {q.sum()}")
if __name__=="__main__":
    tr=[r for r in T if r[2]=="train"]; he=[r for r in T if r[2]=="held"]
    if mode=="cv":
        G=sorted(set(map(source,tr)))
        for C in (.003,.01,.03,.1,.3,1):
            S=np.zeros(len(tr)); fold={g:i%8 for i,g in enumerate(np.random.default_rng(0).permutation(G))}
            for f in range(8): k=learn([r for r in tr if fold[source(r)]!=f],C); [S.__setitem__(i,score(k,X[r[0]]).mean()) for i,r in enumerate(tr) if fold[source(r)]==f]
            p=np.array([r[1] in SP for r in tr]); t=limit(S[p],S[~p]); print(f"C {C}: limit {t:.2f}",end=" "); table(tr,S,t)
    if mode=="fix":
        C=float(sys.argv[4]); G=sorted(set(map(source,tr))); S=np.zeros(len(tr)); fold={g:i%8 for i,g in enumerate(np.random.default_rng(0).permutation(G))}
        for f in range(8): k=learn([r for r in tr if fold[source(r)]!=f],C); [S.__setitem__(i,score(k,X[r[0]]).mean()) for i,r in enumerate(tr) if fold[source(r)]==f]
        p=np.array([r[1] in SP for r in tr]); k=learn(tr,C); k["limit"]=limit(S[p],S[~p]); k["features"]=FT; json.dump(k,open("analysis/rapid-voice/rule.json","w")); print("limit",round(k["limit"],3)); [print(f"{v:+.2f} {n}") for v,n in sorted(zip(k["w"],NAMES),key=lambda a:-abs(a[0]))[:14]]
    if mode=="held":
        k=json.load(open("analysis/rapid-voice/rule.json")); S=np.array([score(k,X[r[0]]).mean() for r in he]); print("limit",round(k["limit"],3)); table(he,S,k["limit"])
        for s in sorted(set(r[3] for r in he)): q=[i for i,r in enumerate(he) if r[3]==s and r[1]=="reading"]; print(f"   readings at speed {s}: {sum(S[q]>k['limit'])} of {len(q)}") if q else None
        for r,s in sorted(zip(he,S),key=lambda a:-a[1]): print(f"{s:+.2f}\t{r[1]}\t{r[0]}\t{r[3]}")
