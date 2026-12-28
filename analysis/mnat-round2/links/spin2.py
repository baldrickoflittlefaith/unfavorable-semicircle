"T10: is any part of DUAL a turned copy of an earlier part? Run from the project folder."
import numpy as np,sys
def load(n):return np.fromfile("viewer/composites/series/%s.rgb"%n,np.uint8).reshape(-1,3).astype(np.float32)
def scan(X,maxd,n=600,places=40,seed=1,step=1):
    rng=np.random.default_rng(seed);st=rng.integers(0,len(X)-maxd-n,places);S=np.zeros(maxd);A=np.zeros((places,maxd),np.float32)
    for w,s in enumerate(st):
        P=X[s:s+n];ev=P[::2];od=P[1::2];pm=ev.mean(0);E=ev-pm;O=od-pm
        if ev.std()<4:continue
        for a in range(30,maxd,2000):
            D=np.arange(a,min(a+2000,maxd),step);Q=X[s+D[:,None]+np.arange(0,n,2)];qm=Q.mean(1);H=np.einsum("ni,dnj->dij",E,Q-qm[:,None]);U,_,Vt=np.linalg.svd(H);d=np.sign(np.linalg.det(np.einsum("dij,djk->dik",U,Vt)));Vt[:,2]*=d[:,None];R=np.einsum("dij,djk->dik",U,Vt)
            ang=np.degrees(np.arccos(np.clip((np.trace(R,axis1=1,axis2=2)-1)/2,-1,1)));T=X[s+D[:,None]+np.arange(1,n,2)];G=np.einsum("ni,dij->dnj",O,R)+qm[:,None]
            A[w,D]=np.where(ang>=5,np.clip(1-((G-T)**2).sum((1,2))/np.maximum(((T-T.mean(1,keepdims=True))**2).sum((1,2)),1),0,1),0)
    m=A.mean(0);k=np.argsort(-m)[:3];z=m[32:-2]-np.max([m[30:-4],m[31:-3],m[33:-1],m[34:]],0);p=np.argsort(-z)[:3];print("  sharpest peaks (shift, height, above its neighbours):",[(int(q)+32,round(float(m[q+32]),3),round(float(z[q]),3)) for q in p]);return [(int(q),round(float(m[q]),3)) for q in k],round(float(np.sort(A.max(1))[::-1][:5].mean()),3),round(float(np.median(m[30:])),4)
for n in sys.argv[1:]:
    X=load(n);print(n,len(X),"frames; best shifts (mean over 40 places):",*scan(X,min(20000,len(X)//3)),flush=True)
