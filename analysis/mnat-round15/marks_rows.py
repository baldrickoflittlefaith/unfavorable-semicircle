"""Bars and marks: does the link stop at the edge of the compression block?   PY -B analysis/mnat-round15/marks_rows.py WORK > analysis/mnat-round15/marks_rows.txt    (CHECKS.txt, 3, deciding test)"""
import sys,numpy as np; src=open("analysis/mnat-round15/marks_cause.py").read().split("cen0=None\nfor n in")[0]; exec(src); G=12
def codes(v): t=v[:,1:9].reshape(-1,2); cen=kmeans2(t[rng.permutation(len(t))[:30000]],G,minit="++",seed=1,iter=40)[0]; return ((v[:,:,None]-cen)**2).sum(-1).argmin(-1),cen
def chi2(x,z,A,B): h=np.histogram2d(x,z,bins=(A,B),range=((-.5,A-.5),(-.5,B-.5)))[0]; h=h[h.sum(1)>0][:,h.sum(0)>0]; e=h.sum(1)[:,None]*h.sum(0)/h.sum(); return ((h-e)**2/e).sum()/((h.shape[0]-1)*(h.shape[1]-1))
for n in("rate","belt","brother"):
    y=np.load(f"{W}/{n}.y.npy",mmap_mode="r"); s=np.asarray(y[:,37:50,:30],np.float32)/64; i,_=cells(s); f=s[i]; bars=(np.asarray(y[i][:,:38,:],np.float32)/64>127).sum(1); print(f"\n{n}, {len(i)} lines; means of rows 37 to 43 over columns 0 to 19:",f[:,0:7,:20].mean((0,2)).round(0).tolist())
    for row in(2,3):
        v=np.stack([f[:,row,0:20:2],f[:,row,1:20:2]],-1); a,cen=codes(v); q=[]
        for k in(2,3,13,15): z=np.minimum(bars[:,k]//4,9); q.append(f"bar {k+1}: "+" ".join(f"{chi2(a[:,p],z,G,10)-1:.1f}" for p in range(10))+f" (mean of cells 1 to 8 {np.mean([chi2(a[:,p],z,G,10)-1 for p in range(8)]):.2f})")
        lk=[np.mean([chi2(a[:,p],a[:,p+g],G,G) for p in range(1,9-g)]) for g in(1,2,3,4,5)]; rest=v-cen[a]; T=np.resize(text,len(a)*10).reshape(-1,10)%G; e=((cen[T]+rest[rng.permutation(len(a))])[:,:,None]-cen); e=(e**2).sum(-1).argmin(-1); le=[np.mean([chi2(e[:,p],e[:,p+g],G,G) for p in range(1,9-g)]) for g in(1,2,3,4,5)]
        print(f"  row {37+row}: links less 1 with "+" | ".join(q)); print("     between cells 1 to 5 apart",np.round(lk,2).tolist(),"English",np.round(le,2).tolist(),flush=True)
