"""The same wave test for DELOCK with the place read from speed.txt (the first try in redloc.py looked 2 s too far off), and DELOCK against REDLOC. python delock.py > delock.txt"""
import redloc as RL; from redloc import *
d=dec("one-offs/first-channel/♐DELOCK-NtbGMcq_dbo.mp4"); r=dec("one-offs/second-channel/REDLOC-xYmtkMeqjxk.webm")
def go(nm,src,q0,off,span,step):
    o=scan(src,q0*(1+np.arange(-span,span+1e-9,step)),off,2.5); o.sort(key=lambda t:-np.median(np.abs(t[1]))); q,a,p,b=o[0]; m=max(p,key=lambda v:(abs(p-v)<.01).sum()); g=abs(p-m)<.01; print("%s: best of %d speeds %.5f: middle %.3f, backwards middle %.3f, highest %.3f; %d of 24 pieces within 10 ms of one shift (%.3f s), their scores middle %.3f"%(nm,len(o),q,np.median(np.abs(a)),np.median(b),b.max(),g.sum(),m,np.median(np.abs(a[g]))))
go("HARVEST's recording against DELOCK slowed",d,3.1236,-5.86,.006,.0003); go("control, against REDLOC slowed",r,2.05,1.,.006,.0003)
RL.X=X2=even(resample(r,int(len(r)/8820*R))); RL.A=A2=list(np.linspace(20,250,24)); RL.PC=[X2[int(a*R):int(a*R)+L]/np.linalg.norm(X2[int(a*R):int(a*R)+L]) for a in A2]
go("REDLOC against DELOCK slowed",d,1.5235,-3.3,.006,.0003)
