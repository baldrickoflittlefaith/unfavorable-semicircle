"Step 1: are there natural classes of hue?   python -B analysis/fond-rows/classes.py PICS.npz"
import sys; from base import *; from sklearn.cluster import DBSCAN
F,m,n,h,B=load(sys.argv[1]); dim=m<=40
print("pixels 45600: band's hue %.3f, dim %.3f, the rest %.3f"%((B&~dim).mean(),dim.mean(),(~B&~dim).mean()))
for nm,rows in (("all rows",slice(0,228)),("rows 0-29",slice(0,30)),("rows 30-227",slice(30,228))):
    p=n[rows][(~B&~dim)[rows]]
    for e in (.03,.04,.05):
        k=DBSCAN(eps=e,min_samples=20).fit_predict(p); c=[(int((k==i).sum()),np.median(p[k==i],0).round(2).tolist(),np.ptp(p[k==i],axis=0).round(2).tolist()) for i in range(k.max()+1)]
        print(nm,len(p),"linking",e,": heaps",k.max()+1,", in a heap %.3f"%(k>=0).mean()); print("    size, middle, width:",sorted(c,reverse=True)[:9])
p=n[~B&~dim]
print("places on the hue circle (one channel at 0, one at 1, the free one in twentieths)")
for hi,lo,fr in ((0,2,1),(1,2,0),(1,0,2),(2,0,1),(2,1,0),(0,1,2)):
    s=(p[:,hi]>.99)&(p[:,lo]<.03); print("  highest %s, lowest %s, free %s: %5d "%("RGB"[hi],"RGB"[lo],"RGB"[fr],s.sum()),np.histogram(p[s][:,fr],20,(0,1.0001))[0].tolist())
print("  share with a channel under 0.03: %.3f; two channels: %.3f"%((p.min(1)<.03).mean(),((p<.03).sum(1)==2).mean()))
