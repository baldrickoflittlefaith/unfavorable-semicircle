"""Step 2, shared lengths: any two of lengths.tsv alike within 1 in 100,000, or in one of the listed ratios within 1 in 10,000; FOND's length as a multiple (up to 600) of any other or the reverse is given for information, with the share expected by luck.  python -B ratios.py"""
import os; H=os.path.dirname(os.path.abspath(__file__)); L=[(a,float(b)) for a,b in (l.rstrip("\n").split("\t") for l in open(H+"/lengths.tsv"))]; Q=[1.52,1.5235,2,2.05,2.0503,2.205,4.41,70.56]; n=0
for i,(a,x) in enumerate(L):
    for b,y in L[i+1:]:
        r=max(x/y,y/x); n+=1
        if r-1<1e-5: print("SAME LENGTH",a,"|",b,"%.2e"%(r-1))
        for q in Q:
            if abs(r/q-1)<1e-4: print("RATIO %g"%q,a,"|",b,"off by %.1e"%(r/q-1))
print(n,"pairs"); F=L[0][1]
for a,y in L[1:]:
    r=F/y if F>y else y/F; e=abs(r-round(r)); w=r*1e-6*3
    if e<=max(3e-4,w): print("FOND: whole multiple?",a,"%.5f"%r)
