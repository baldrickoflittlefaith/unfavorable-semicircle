"FOND's bands of colour (one colour a row) against the row colours of the other striped pictures, in colour, at every shift, both ways up, sizes 1/4 to 4.  python3 -B analysis/weaves/bands.py PICS.npz"
import numpy as np, sys
Z=np.load(sys.argv[1]); F=Z["FOND"].astype(float); r=F[30:220]-F[30:220].mean(0); band=np.median(r,1); s=np.array([np.corrcoef(r[:,x].ravel(),band.ravel())[0,1] for x in range(200)]); b=np.median(F[:,s>.5],1)[25:]
def cc(a,q):
    a=a-a.mean(0); q=q-q.mean(0); return (a*q).sum()/np.sqrt((a*a).sum()*(q*q).sum()+1e-9)
g=Z["GOLDEN-2022"].astype(float); H=Z["HARVEST"].astype(float)
Q={"DUAL":Z["DUAL"].astype(float).mean(1),"STEM":Z["STEM"].astype(float).mean(1),"DIAGONAL":Z["DIAGONAL"].astype(float).mean(1),"HARVEST flag":H[38:136,40:150].mean(1),"MOTH-0":Z["~MOTH-0"].astype(float).mean(1),"CLEAN left":np.where(Z["CLEAN"]<0,0,Z["CLEAN"]).astype(float)[:320,20:160].mean(1)}
for k,q in Q.items():
    R=[]
    for z in (.25,.5,1,2,4):
        n=int(len(q)*z); 
        if z<1: st=int(1/z); p=q[:n*st].reshape(n,st,3).mean(1)
        else: p=np.repeat(q,int(z),0)
        L=min(len(b),len(p)); 
        if L<60: continue
        A,B=(b,p) if len(p)>=len(b) else (p,b)
        for fl in (1,-1): R+= [(cc(A[::fl],B[d:d+L]),z,fl,d) for d in range(len(B)-L+1)]
    R.sort(reverse=True); print(k,"best %.3f (size %s, way up %d, shift %d); 99 in 100 under %.3f; %d places"%(*R[0],np.percentile([x[0] for x in R],99),len(R)))
