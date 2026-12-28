import sys,pickle; sys.path.insert(0,"analysis/slim-mesh"); o=sys.argv[1]
import numpy as np
z=np.load(o+"/cells.npz"); C,N,c=z["C"],z["N"],z["cells"]; lo=c.min(0)
q=(c.max(0)-c)+[2,3,3]
def code(q,perm=(0,1,2)):
    r=np.zeros(len(q),int)
    for b in range(5,-1,-1):
        for d in perm: r=r*2+((q[:,d]>>b)&1)
    return r
order=np.argsort(code(q)); C=C[:,order]; N=N[:,order]; c=c[order]
print("spread of the connection grid's places",np.sqrt(np.linalg.eigvalsh(np.cov(c.T)))[::-1].round(2),"cells",len(c))
for k in range(6): print("round",k+1,"spread of colours",np.sqrt(np.linalg.eigvalsh(np.cov(C[k][N[k]>0].T)))[::-1].round(1),"median distance at rank difference 1,2,3,5,10,100:",[np.nanmedian(np.linalg.norm(C[k][d:]-C[k][:-d],axis=1)).round(1) for d in (1,2,3,5,10,100)])
# correlation, linear map from grid place to colour
for k in range(6):
    m=N[k]>0; A=np.c_[c[m],np.ones(m.sum())]; h=np.arange(m.sum())%2==0; M=np.linalg.lstsq(A[h],C[k][m][h],rcond=None)[0]; print("linear map place -> colour, round",k+1,"held-out R2",(1-((C[k][m][~h]-A[~h]@M)**2).sum()/((C[k][m][~h]-C[k][m][h].mean(0))**2).sum()).round(3))
# rounds against each other: linear and rank shifts
n=len(c)
for k in range(1,6):
    best=[]
    for s in range(-n+300,n-300):
        a=C[0][max(0,s):n+min(0,s)]; b=C[k][max(0,-s):n-max(0,s)]; m=~np.isnan(a[:,0]+b[:,0]); d=np.median(np.linalg.norm(a[m]-b[m],axis=1)); best.append((d,s))
    best.sort(); print("round",k+1,"against round 1, best rank shifts",[(round(float(d),1),s) for d,s in best[:3]],"median of all",np.median([d for d,_ in best]).round(1))
np.savez(o+"/ranked.npz",C=C,N=N,c=c)
