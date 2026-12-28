"""Half A: the dark tints on a white turned place: hue against every known colour of the orbit; exact heights   -> tints.txt"""
import sys; sys.path[:0]=["analysis/turned-cause"]
from decode import *
np.set_printoptions(linewidth=180,suppress=True,precision=3)
R=lambda q,k:np.rot90(q,k); m=A&(K==1)&(cls(P)==0)&(cls(C)==1)&(cls(R(P,1))==2)&(R(K,1)>=0); f=A&(K==1)&(cls(P)==0)&(cls(C)==2)&(cls(R(P,1))==2)
print("tints on white",m.sum(),"full",f.sum())
for k in range(1,4):
    for nm,q in(("P",R(P,k)),("C",R(C,k))):
        s=m&(R(K,k)>=(1 if nm=="C" else 0))&(cls(q)==1); a,b=C[s],q[s]; 
        for sh in ("",): e=np.mean([(a==np.roll(b,i,0)).mean() for i in range(1,max(2,len(b)))]) if len(b)>1 else 0
        print("turn",k,nm,"coloured there",s.sum(),"channels equal %.3f, shuffled %.3f"%((a==b).mean() if len(a) else 0,e), "class there",[int((m&(R(K,k)>=(1 if nm=="C" else 0))&(cls(q)==i)).sum()) for i in range(3)],"full whites:",[int((f&(R(K,k)>=(1 if nm=="C" else 0))&(cls(q)==i)).sum()) for i in range(3)])
print("heights, tints: lit channels and unlit, quantiles; full"); q=[5,25,50,75,95]
for i in range(3): print("RGB"[i],np.percentile(X[m][:,i][C[m][:,i]==1],q),np.percentile(X[m][:,i][C[m][:,i]==0],q),np.percentile(X[f][:,i],q))
print("place of these: X of the turned place, mean per channel lit/unlit",[(X.copy()[0:0].size,)] and [ (round(float(R(X,1)[m][:,i][C[m][:,i]==1].mean()),3),round(float(R(X,1)[m][:,i][C[m][:,i]==0].mean()),3)) for i in range(3)])
