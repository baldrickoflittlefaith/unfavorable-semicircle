"""BRING: exact heights of the steps, from both files, by kind of pixel -> levels.txt"""
import sys; sys.path[:0]=["analysis/bring-unmixed"]
from lib import *
for e,n in((0,"WebM"),(1,"MP4")):
    v=rgb(e); print(n); s=step(np.clip(v,0,255)); k="".join
    u,c=np.unique(s@[100,10,1],return_counts=True)
    for q,ct in sorted(zip(u,c),key=lambda t:-t[1])[:44]:
        w=v[(s@[100,10,1])==q]; print("  %03d %5d"%(q,ct),"median",np.round(np.median(w,0),1),"spread",np.round(np.percentile(w,75,0)-np.percentile(w,25,0),1))
