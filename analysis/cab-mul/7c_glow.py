#!/usr/bin/env python3
"""Brightness of N against distance from the centre, row/column parity. python3 -I 7c_glow.py DATA_FOLDER"""
import numpy as np,sys
S=sys.argv[1];z=np.load(S+"/meta.npz");ok=np.zeros(4096,bool);ok[z["mn"]]=1;ok=ok.reshape(64,64)
L=np.load(S+"/N.npy").astype(float).mean(2);yy,xx=np.mgrid[:64,:64];core=np.zeros((64,64),bool);core[23:58,28:40]=1;m=ok&~core
for nm,r in(("Euclid",np.hypot(yy-31.5,xx-31.5)),("dx",abs(xx-31.5)),("dy",abs(yy-31.5))):
    print(nm,[(int(a),int((k:=m&(r>=a)&(r<a+4)).sum()),round(L[k].mean()),"blk%.2f"%(L[k]<8).mean(),"wht%.2f"%(L[k]>245).mean()) for a in range(0,int(r.max())+1,4) if (m&(r>=a)&(r<a+4)).sum()])
rng=np.random.default_rng(0)
def T(v): return [abs(v[m&(yy%2==0)].mean()-v[m&(yy%2==1)].mean()),abs(v[m&(xx%2==0)].mean()-v[m&(xx%2==1)].mean()),abs(v[m&((xx+yy)%2==0)].mean()-v[m&((xx+yy)%2==1)].mean()),np.array([v[i][m[i]].mean() for i in range(64)]).std(),np.array([v[:,i][m[:,i]].mean() for i in range(64)]).std(),np.corrcoef(v[m],np.hypot(yy-31.5,xx-31.5)[m])[0,1]]
real=T(L);sim=[]
for _ in range(2000): q=L.copy();q[m]=rng.permutation(L[m]);sim.append(T(q))
sim=np.array(sim)
for i,n in enumerate(["row parity","col parity","checker","row means sd","col means sd","corr radius"]): print(n,round(real[i],3),"chance",round(np.abs(sim[:,i]).mean(),3),"p",(np.abs(sim[:,i])>=abs(real[i])).mean())
print("darkest rows",[(int(i),round(L[i][m[i]].mean())) for i in np.argsort([L[i][m[i]].mean() for i in range(64)])[:8]],"cols",[(int(i),round(L[:,i][m[:,i]].mean())) for i in np.argsort([L[:,i][m[:,i]].mean() for i in range(64)])[:8]])
# exact flat colours count and where
b=z["mbg"];n=z["mn"]
for nm,p in(("G",(0,88,0)),("D",(0,10,255)),("L",(0,98,254))):
    k=n[np.abs(b-p).max(1)<=2]; print(nm,len(k),sorted((int(i//64),int(i%64)) for i in k)[:70] if nm!="L" else "")
