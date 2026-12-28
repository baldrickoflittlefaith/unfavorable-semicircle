"""Question 3: how many more pixels of BRING can be set back?   -> setback.txt"""
import sys; sys.path[:0]=["analysis/turned-cause","analysis/bring-unmixed"]
from decode import *; from method import explained; from undoA import less
XP=lay(np.clip(rgb(),0,255)); k=ok.copy(); k[73,73]=False
_,j=explained(XP[k],np.rot90(XP)[k],.81,.41); old=np.zeros((n,n),bool); old[k]=j>=0; new=k&(K>0)&~old; both=k&(K>0)&old
print("set back before",old.sum(),"read as mixed now",(k&(K>0)).sum(),"of them new",new.sum(),"(dark tints on white",(new&(cls(P)==0)&(cls(C)==1)&(cls(np.rot90(P))==2)).sum(),") before but not now",(old&(K<=0)).sum()); from method import COR
Q0=XP.copy(); v=Q0[k]; v[j>=0]=COR[j[j>=0]]; Q0[k]=v; print("same own colour in both readings",(np.abs(Q0-P*255).max(-1)<1)[both].sum(),"of",both.sum())
Q1=Q0.copy(); Q1[new]=P[new]*255
def like(u,v): m=np.isfinite(u)&np.isfinite(v); return np.corrcoef(u[m],v[m])[0,1]
for nm,Q in(("as it is",XP),("before",Q0),("now",Q1)):
    b=Q.max(2); z=less(b); m=np.where(new,Q.mean(2),np.nan); print("  %-10s quarter %.3f half %.3f"%(nm,like(z,np.rot90(z)),like(z,np.rot90(z,2))),"| new pixels against diagonal neighbours %.3f"%np.mean([like(m,np.roll(Q0.mean(2),d,(0,1))) for d in((1,1),(1,-1),(-1,1),(-1,-1))]),"middle steps left",((Q[k]>30)&(Q[k]<225)).any(1).sum())
