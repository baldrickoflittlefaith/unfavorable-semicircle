import sys; o=sys.argv[1]
import numpy as np
from scipy.spatial import cKDTree
z=np.load(o+"/colour.npz"); C,N=z["C"],z["N"]; print("rounds i,j | outer points | median nearest: other round, own round | within 2 and 3 levels: other, own || all points medians"); al=[]
for i in range(6):
    for j in range(6):
        if i==j: continue
        A=C[i][N[i]>1]; B=C[j][N[j]>0]; O=C[i][N[i]>0]; own=cKDTree(O); d2=own.query(A,k=2)[0][:,1]; d=cKDTree(B).query(A)[0]; dens=np.array([len(x)-1 for x in own.query_ball_point(A,6)]); out=dens<=4
        al.append((i,j,out.sum(),np.median(d[out]),np.median(d2[out]),(d[out]<2).mean(),(d2[out]<2).mean(),(d[out]<3).mean(),(d2[out]<3).mean(),np.median(d),np.median(d2)))
        if j==(i+1)%6 or (i,j)==(0,5): print(i+1,j+1,"|",*[round(float(x),2) for x in al[-1][2:]])
al=np.array(al); k=(al[:,0]<5)&(al[:,1]<5); print("mean over rounds 1 to 5:",al[k][:,2:].mean(0).round(2).tolist())
# all five rounds together: how many of rounds 1-5 hold a point within 2.5 of an outer point
for i in range(5):
    A=C[i][N[i]>1]; dens=np.array([len(x)-1 for x in cKDTree(C[i][N[i]>0]).query_ball_point(A,6)]); A=A[dens<=2]; h=sum((cKDTree(C[j][N[j]>0]).query(A)[0]<2.5).astype(int) for j in range(5) if j!=i); print("round",i+1,"loneliest points",len(A),"found in 0..4 of the other rounds:",np.bincount(h,minlength=5).tolist())
