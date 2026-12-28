"""python summary.py DIR [DIR ..] : every hit, and how many leads of each kind, over the .json files of survey.py"""
import sys,json,glob,collections
N=collections.Counter();F=collections.defaultdict(set);S=0;T=0;nf=0;H=[]
for d in sys.argv[1:]:
    for f in sorted(glob.glob(d+"/*.json")):
        j=json.load(open(f));nf+=1;S+=j["sound"];T+=j["seconds"];n=j["file"].split("/")[-1].replace("♐","")
        for k,v in j["best"].items():
            c,s,kd,h=k.split("|");N[kd,h]+=j["count"][k];F[kd,h].add(j["key"])
            if h=="HIT":H+=[(kd,n[:45],c,s,j["count"][k],*b) for b in v[:3]]
print(f"{nf} files, {T/3600:.1f} hours, {S/3600:.1f} with sound");
for k in sorted(N):print(f"{k[0]:32s} {k[1]:5s} {N[k]:7d} in {len(F[k]):4d} files")
for h in sorted(H,key=lambda h:(h[0],h[1])):print("\t".join(str(v)[:230] for v in h))
