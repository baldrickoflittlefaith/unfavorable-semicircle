"""Do groups come in runs of 4 or 16?  PYTHON -B runs.py WORK"""
import sys, numpy as np; from place import groups; np.set_printoptions(precision=3,suppress=True,linewidth=180)
for s in ("dual","fend"):
    m=groups(sys.argv[1],s).mean(1); d=np.linalg.norm(np.diff(m,axis=0),axis=1); k=np.arange(1,len(d)+1); t=np.percentile(d,98); print(s,len(m),"groups; step percentiles 5 25 50 75 95 98:",np.percentile(d,[5,25,50,75,95,98]))
    for M in (2,3,4,5,6,8,16,64): h=np.bincount(k[d>t]%M,minlength=M)/(d>t).sum(); print("   large steps by k mod %d: largest share %.3f (chance %.3f)"%(M,h.max(),1/M))
    n=len(d); f=np.abs(np.fft.rfft(np.minimum(d,t)-np.minimum(d,t).mean()))**2; f/=np.median(f)/np.log(2); i=np.argsort(-f)[:8]; print("   strongest periods in groups:",[(round(n/max(j,1),2),round(float(f[j]),1)) for j in i]," a pure chance maximum is about %.1f"%np.log(len(f)))
    for L in (1,2,3,4,5,6,7,8,12,16,32): print("   lag %d: middle distance %.2f"%(L,np.median(np.linalg.norm(m[L:]-m[:-L],axis=1))),end="")
    print()
