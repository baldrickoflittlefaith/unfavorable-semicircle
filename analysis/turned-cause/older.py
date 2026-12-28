"""Are the dark tints an older state of the turned place, or something that happens to black pixels only?   -> older.txt"""
import sys; sys.path[:0]=["analysis/turned-cause"]
from decode import *
TP=np.rot90(P); H=A|Bh; told=H&(K>=0)&(cls(P)!=1)&(cls(TP)!=1)&(cls(TP)>=0)&(cls(P)>=0)&(cls(P)!=cls(TP)); Z=np.zeros((n,n),bool); s=11
for i in range(0,n,s):
    for j in range(0,n,s): t=told[i:i+s,j:j+s]; Z[i:i+s,j:j+s]=t.sum()>=6 and (K>0)[i:i+s,j:j+s][t].mean()>=.5
ti=(K==1)&(cls(C)==1); e=0
for a,an in((0,"black"),(2,"white")):
    for b,bn in((0,"black"),(1,"coloured"),(2,"white")):
        m=H&Z&(K>=0)&(cls(P)==a)&(cls(TP)==b); print("own %s, place %-8s n %4d plain %4d full mix %4d tints %4d (%.3f)"%(an,bn,m.sum(),(m&(K==0)).sum(),(m&(K==1)&~ti).sum(),(m&ti).sum(),(m&ti).sum()/m.sum()))
r=[(H&Z&(K>=0)&(cls(P)==0)&(cls(TP)==2)&ti).sum()/(H&Z&(K>=0)&(cls(P)==0)&(cls(TP)==2)).sum()]; m=H&Z&(K>=0)&(cls(P)==2)&(cls(TP)==2); print("expected light tints %.1f, seen %d"%(r[0]*m.sum(),(m&ti).sum()))
m=H&Z&(K>=0)&(cls(P)==0)&(cls(TP)==2)&ti; print("tints: channels lit",np.bincount(C[m].sum(-1),minlength=4)[1:3])
