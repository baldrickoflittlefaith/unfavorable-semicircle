"""Exploratory: color pixels of three numbers in every stretch of 23 rows of the bar.  python -B rapid_stretches.py > rapid_stretches.txt"""
from rapid_edge import *
print("rows: dip at 3 (1% to 99%), dip at 6; white in columns 74, 75, 76; rows with any change")
for a in range(0,414,23):
    X=R[a:a+23]; v=X[:,:75]; v=v[(v.std(1)>3)&(v.max(1)>0)]
    if len(v)<5: print("%d to %d: only %d rows with change"%(a,a+22,len(v))); continue
    p,q,_=dips(v); print("%d to %d: %.3f (%.3f to %.3f), %.3f; %s; %d%s"%(a,a+22,p[0],q[1][0],q[2][0],p[1],[(X[:,c]>=250).sum().item() for c in (74,75,76)],len(v),"  color" if (q[1]>0).all() else ""))
