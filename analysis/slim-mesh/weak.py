import sys; o=sys.argv[1]
import numpy as np
z=np.load(o+"/colour.npz"); C,N,V,cor=z["C"],z["N"],z["V"].astype(float),z["cor"]; rng=np.random.default_rng(0); val=np.bincount(cor,minlength=len(V))
def cca(a,b):
    a=a-a.mean(0);b=b-b.mean(0); q1=np.linalg.qr(a)[0];q2=np.linalg.qr(b)[0]; return np.linalg.svd(q1.T@q2)[1][0]
F=np.load(o+"/rgb.npy"); cl=np.load(o+"/cl.npy"); P=14130
for k in range(6):
    m=N[k]>0; x=C[k][m]; first=np.full(len(V),10**9); np.minimum.at(first,cor,np.arange(P)); f=lambda G:(round(cca(G,x),3),round(max(cca(G,x[rng.permutation(len(x))]) for _ in range(100)),3))
    print("round",k+1,"place",f(V[m]),"place squared",f(np.c_[V[m]**2,V[m]]),"uses",f(val[m][:,None]),"undisturbed uses",f(N[k][m][:,None]),"first use in the list",f(first[m][:,None]),"radius",f(np.linalg.norm(V[m]-V.mean(0),axis=1)[:,None]))
    print("    mean colour by uses 1..9+:",[(int((np.minimum(val[m],9)==u).sum()),x[np.minimum(val[m],9)==u].mean(0).round(1).tolist()) for u in range(1,10)])
    n=np.arange(P)+2+k*P; n=n[n<len(F)]; q=cl[n]==0; ph=(n%342.48)[q]; w=val[cor[:len(n)]][q]; print("    spread of colours by uses 1-2,3,4-5,6+",[np.sqrt(np.linalg.eigvalsh(np.cov(x[(val[m]>=a)&(val[m]<=b)].T)))[::-1].round(1).tolist() for a,b in ((1,2),(3,3),(4,5),(6,20))])
