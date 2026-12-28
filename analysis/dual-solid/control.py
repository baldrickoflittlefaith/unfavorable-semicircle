"""A list of ours, whole, through a video like DUAL's.  PYTHON -B control.py WORK A OLDWORK   |   PYTHON -B control.py WORK NAME LIST.npz (V in the cube's levels, T)"""
from work import *; from ourvideo import send; from decode import rgb
W,n,f=sys.argv[1:4]
if n in "AE": z=np.load(f+"/old-unsub.npz"); i=list(z["names"]).index({"A":"layers 8 SMOOTH unsub 2","E":"ball 8 SMOOTH unsub 2"}[n]); X=(z[f"V{i}"]*100*FLIP+MID)[z[f"T{i}"]].astype(float)
else: z=np.load(f); X=z["V"][z["T"]].astype(float)
q,kb=send(f"{W}/{n}.webm",np.repeat(X.reshape(-1,3),2,0),13.4); P=rgb(q).reshape(-1,2,3).mean(1).reshape(-1,3,3); np.save(f"{W}/ctl{n}.npy",P); np.save(f"{W}/true{n}.npy",X)
s=lambda T:((T-np.roll(T,-1,1))**2).sum(2).mean(0).round(2); print("OUR CONTROL",n,len(X),"triangles, %.1f kbit/s; miss of points %.2f, of middles %.2f levels (rms); mean squared sides"%(kb,np.sqrt(((P-X)**2).sum(2).mean()),np.sqrt(((P-X).mean(1)**2).sum(1).mean())),s(P),"true",s(X))
