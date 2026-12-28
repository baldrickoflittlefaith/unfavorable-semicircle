"Table of the best source for each part, against the bars.   python -B analysis/woven-sources/report.py OUTDIR SCALE [n]"
from common import *
import sys, glob, pickle
O,SC=sys.argv[1:3]; N=int(sys.argv[3]) if len(sys.argv)>3 else 4; R={}; tried=0
for f in sorted(glob.glob(f"{O}/{SC}-*.pkl")):
    n,sh,t,res=pickle.load(open(f,"rb")); tried+=t
    for p,d in res.items(): R.setdefault(p,{})[n]=d
print("scale:",SC,"| sources measured",len(glob.glob(f"{O}/{SC}-*.pkl")),"| places x turns x levels x targets tried %.2e"%tried)
def luck(p,n): b=n.split(" @")[0]; return n.startswith("shuffled") or (b in LATER and not (b=="NODE" and "flag" in p))
def line(d,k): v,y,x,u,tn,cn,lv,a,b,za,zb,far=d[k]; return "J/Z %.2f; A %.3f B %.3f (Z %.1f %.1f); %s; part's corner at source row %d, column %d; %s from %s>=%d; next best elsewhere %.2f of peak"%(v,a,b,za,zb,TN[u],y,x,tn,cn,lv,far)
for p,Q in R.items():
    bar={k:max(((d[k][0],n) for n,d in Q.items() if luck(p,n) and k in d),default=(0,"")) for k in "JZ"}
    print("\n"+p+" | bar J %.3f (%s), Z %.1f (%s), from %d luck pairs"%(*bar["J"],*bar["Z"],sum(luck(p,n) for n in Q)))
    for k in "JZ":
        q=sorted(((d[k][0],n) for n,d in Q.items() if not luck(p,n) and k in d),reverse=True)
        print("  best by",k+":",", ".join("%s %.3f"%(n,v) if k=="J" else "%s %.1f"%(n,v) for v,n in q[:N]))
    for n,d in Q.items():
        if luck(p,n) or not all(k in d for k in "JZAB"): continue
        a,b=d["A"],d["B"]; near=a[3]==b[3] and abs(a[1]-b[1])<=2 and abs(a[2]-b[2])<=2; j,z=d["J"][0]/max(bar["J"][0],1e-9),d["Z"][0]/max(bar["Z"][0],1e-9)
        if (j>1.2 and z>1.2) or (j>1 and z>1) or near: print("  *","HIT" if j>1.2 and z>1.2 and near and max(d["J"][11],d["Z"][11])<2/3 else "possible" if j>1 and z>1 else "halves agree, but under the bars",n,"| J x%.2f, Z x%.2f of the bars | halves agree on the place:"%(j,z),near,"\n      ",line(d,"J"),"\n       chosen on A:",line(d,"A"),"\n       chosen on B:",line(d,"B"))
