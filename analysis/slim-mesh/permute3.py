import sys; o=sys.argv[1]
import numpy as np,io,contextlib
from scipy.spatial import cKDTree
with contextlib.redirect_stdout(io.StringIO()):
    exec(open("analysis/slim-mesh/permute2.py").read().split('print("outer points')[0])
sh=np.array([(a,b,c) for a in range(-3,4) for b in range(-3,4) for c in range(-3,4)],float); r=[];own=[];ctl=[];n=[]
for i in range(5):
    k=np.where(~np.isnan(A[i][:,0]))[0]; k=np.array([v for v,x in zip(k,T[i].query_ball_point(A[i][k],7)) if len([1 for q in x if I[i][q]!=v])<=6]); a=A[i][k]; n.append(len(k))
    for j in range(5):
        if j!=i: r.append(max((T[j].query(a+s)[0]<2.5).mean() for s in sh))
    def near(s): d,q=T[i].query(a+s,k=2); return np.where(I[i][q[:,0]]==k,d[:,1],d[:,0])
    own.append(max((near(s)<2.5).mean() for s in sh)); keep=rng.random(len(k))<np.mean(cov); ctl.append(max((np.where(keep,np.minimum(near(s),np.linalg.norm(a+s-B[i][k],axis=1)),near(s))<2.5).mean() for s in sh))
print("outer points",n,"\nbest shift: other rounds",np.round(r,2).tolist(),"mean",np.mean(r).round(3),"\nown round's other corners",np.round(own,2).tolist(),np.mean(own).round(3),"\nif one list were dealt out anew",np.round(ctl,2).tolist(),np.mean(ctl).round(3))
