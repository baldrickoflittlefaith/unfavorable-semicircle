"""How many of our plants were found. python -B tally_plant.py"""
from search import *
d=pickle.load(open(W/"hits-plant-0of1.pkl","rb")); K=pickle.load(open(W/"refs.pkl","rb")); S=d["S"]; by={}
for o in d["out"]: by.setdefault(o[0],[]).append(o)
for lev in (6,0,-6):
    n=p=f=w=0
    for i,s in enumerate(S):
        if s["lev"]!=lev: continue
        n+=1; ok_=i in set(d["I"]); p+=ok_; r=K[s["ref"]]; st=s["st"]; good=[o for o in by.get(i,[]) if o[1]=="ref" and abs(o[3]-st)<.2 and o[7]>=.5 and o[8]<.6*o[7] and (o[2]==s["ref"] or 1)]; f+=any(o[2]==s["ref"] for o in good)
        w+=bool(not any(o[2]==s["ref"] for o in good) and [o for o in by.get(i,[]) if o[7]>=.5 and o[8]<.6*o[7]])
    print("%+d dB: %d plants, %d pass the rules, right reference and speed found %d (%.0f%% of all, %.0f%% of those), only another sound found %d"%(lev,n,p,f,100*f/n,100*f/max(p,1),w))
