"""Scores further downloaded collections, with triangles, against SLIM.   usage: extra.py DOWNLOAD_DIR"""
import sys,glob; sys.path.insert(0,"analysis/slim-model"); from lib import *
T=Target(slim()); R={}; bad=[]
for d in sorted(glob.glob(sys.argv[1]+"/*/*/*")):
    for n,V,F in models(d):
        n=d.split("/")[-3]+"/"+n; s=solids(n,V,F) if V is not None and len(F)>3 else []
        if not s: bad.append((n,F if V is None else "no volume")); continue
        for m in s: a,b=T.match(m); x=R.setdefault(n,[0,0,""]); x[2]=m["fill"] if b[0]>x[1] else x[2]; x[0]=max(x[0],a[0]); x[1]=max(x[1],b[0])
o=sorted(R.items(),key=lambda q:-q[1][1]); open("analysis/slim-model/scores-extra.tsv","w").writelines(["overlap_right_angles\toverlap_free\tfill_of_the_best\tmodel\n"]+["%.4f\t%.4f\t%s\t%s\n"%(*v,k) for k,v in o]); f=np.array([v[1] for v in R.values()]); print(len(R),"models; free turns median %.3f best %.3f; right angles best %.3f"%(np.median(f),f.max(),max(v[0] for v in R.values()))); [print("   %.3f %.3f %s"%(v[0],v[1],k)) for k,v in o[:12]]; print("not used:",bad)
