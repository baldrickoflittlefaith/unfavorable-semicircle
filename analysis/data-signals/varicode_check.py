"""python varicode_check.py THISDIR SURVEYDIR : what random bits, English and RELOCK give when read as the letters of PSK31"""
import sys,json,glob,re,random;sys.path.insert(0,sys.argv[1])
import det,numpy as np
inv={v:k for k,v in det.VARI.items()}
def stat(t):
    t=[c for c in t if c in inv];L=np.mean([len(inv[c]) for c in t]);return L,t.count(" ")/len(t),sum(c in " etaoinshrdlucmETAOINSRQC" for c in t)/len(t)
rng=random.Random(5)
for p in(.4,.5,.6):
    r=[]
    for _ in range(400):
        t=det.varicode("".join("1" if rng.random()<p else "0" for _ in range(600)));q=stat(t);r.append(q+(t.count("#")/len(t),len(t)))
    r=np.array(r);print("random bits, share of ones",p,"mean code length %.2f, spaces %.2f, readable %.2f, no letter %.3f, signs %.0f"%tuple(r.mean(0)),"spread",r.std(0).round(2))
print("English text",[round(v,2) for v in stat("Welcome to Wikipedia, the free encyclopedia that anyone can edit. The quick brown fox jumps over the lazy dog and runs away".lower())])
for f in sorted(glob.glob(sys.argv[2]+"/*RELOCK*")+glob.glob(sys.argv[2]+"/*.json")):
    j=json.load(open(f))
    if "RELOCK" not in j["file"]:continue
    for k,v in j["best"].items():
        if "|PSK31|" in k:
            T=[eval(b[2].split(": ",1)[1]) for b in v];a="".join(T);print("RELOCK",k,len(a),[round(q,2) for q in stat(a)],"no letter",round(a.count("#")/len(a),3))
