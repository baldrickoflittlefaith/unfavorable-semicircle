"""FEND's three charts: are the three frames of a group three corners of a square of a 100 x 100 net?  PYTHON -B charts.py WORK"""
import sys, numpy as np; from points import *
np.set_printoptions(precision=2,suppress=True,linewidth=180); F=fend(sys.argv[1]); r,c=np.divmod(np.arange(9801),99)
def fit(T,inner):
    A=np.zeros((3*9801,5)); y=T.reshape(-1,3); p=np.tile(np.arange(3),9801); rr=np.repeat(r,3); cc=np.repeat(c,3); A[:,0]=1; A[:,1]=rr; A[:,2]=cc; A[:,3]=p==1; A[:,4]=p==2
    s=(cc>=3)&(cc<96)&(rr>=3)&(rr<96); return np.linalg.lstsq(A[s],y[s],rcond=None)[0]
for k in range(3):
    T=F[2+29403*k:2+29403*(k+1)].reshape(-1,3,3); X=fit(T,3); B=X[1:3]; print("chart",k+1,"one row down",B[0],"one column on",B[1]); print("   place 2 - place 1",X[3],"place 3 - place 1",X[4])
    m=np.linalg.lstsq(B.T,np.stack([X[3],X[4]-X[3],-X[4]],1),rcond=None)[0].T; print("   in steps of the net (rows, columns): 1 to 2",m[0]," 2 to 3",m[1]," 3 to 1",m[2])
