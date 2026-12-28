import sys; sys.path.insert(0,"analysis/slim-mesh"); o=sys.argv[1]
import numpy as np
z=np.load(o+"/colour.npz"); C,N,V=z["C"],z["N"],z["V"]; rng=np.random.default_rng(0)
def code(q):
    r=np.zeros(len(q),int)
    for b in range(5,-1,-1):
        for d in range(3): r=r*2+((q[:,d]>>b)&1)
    return r
r=np.argsort(np.argsort(code(V))); n=len(V); np.save(o+"/number.npy",r)
def spec(x,m,rr):
    a=np.zeros((n,3)); y=x[m]; y=(y-y.mean(0))/y.std(0); a[rr[m]]=y; return (np.abs(np.fft.rfft(a,8*n,axis=0))**2).sum(1)/m.sum()/3
for k in range(6):
    m=N[k]>0; s=spec(C[k],m,r); h=[spec(C[k],m,rng.permutation(n)).max() for _ in range(50)]; o_=np.argsort(-s); top=[]
    for j in o_:
        if all(abs(j-t)>12 for t in top): top.append(j)
        if len(top)==6: break
    print("round",k+1,"highest waves along the corner number (cycles over the list, power):",[(round(j/8,1),round(float(s[j]),1)) for j in top],"shuffled: median of max",np.median(h).round(1),"highest",max(h).round(1))
for k in range(6):
    x=np.full((n,3),np.nan); x[r]=C[k]; print("round",k+1,"mean colour by tenth of the corner numbers",[np.nanmean(x[i*n//10:(i+1)*n//10],0).round(0).astype(int).tolist() for i in range(10)]); print("     median distance at difference 1,2,4,8,16,32,64,128,256,512:",[float(np.nanmedian(np.linalg.norm(x[d:]-x[:-d],axis=1)).round(1)) for d in (1,2,4,8,16,32,64,128,256,512)])
