import sys; o=sys.argv[1]
import numpy as np
P=14130; S=np.load(o+"/S.npy"); np.fill_diagonal(S,-50); X=(np.arange(2,2+P)%P).reshape(-1,3); A=X.ravel(); B=X[:,[1,2,0]].ravel(); T=np.arange(P)//3
def best(flip):
    v=np.zeros(P,"f4");j=np.zeros(P,int);w=np.zeros(P,"f4"); H=np.zeros(121,int)
    for i in range(0,P,300):
        r=slice(i,min(P,i+300)); M=(S[A[r]][:,B]+S[B[r]][:,A]) if flip else (S[A[r]][:,A]+S[B[r]][:,B]); M=M.astype("f4"); M[T[r][:,None]==T[None]]=-99
        n=len(M); j[r]=M.argmax(1); v[r]=M.max(1); M[np.arange(n),j[r]]=-99; w[r]=M.max(1); H+=np.histogram(M,np.arange(-60.5,61))[0]
    return v,j,w
vo,jo,wo=best(True); vs,js,ws=best(False)
np.savez(o+"/partners.npz",vo=vo,jo=jo,wo=wo,vs=vs,js=js)
for z in range(0,34,2): print(f"best partner score > {z}: opposite {(vo>z).mean():.3f}  second-best opposite {(wo>z).mean():.3f}  same way {(vs>z).mean():.3f}")
m=jo[jo]==np.arange(P); print("mutual best partners: opposite",m.mean().round(3),"same way",(js[js]==np.arange(P)).mean().round(3)); print("mutual, score hist",np.histogram(vo[m],np.arange(-10,60,5))[0],"not mutual",np.histogram(vo[~m],np.arange(-10,60,5))[0])
print("lag in triangles of mutual partners",np.quantile(np.abs(T[m]-T[jo[m]]),[.1,.25,.5,.75,.9]))
