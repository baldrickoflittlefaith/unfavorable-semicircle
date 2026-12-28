"""coherence.py : how much of B the known file predicts through any fixed filter, by pitch (four stretches)."""
import sys
import numpy as np
z=np.load(sys.argv[1]); fs=11025; B=z["B"]; A=z["A"]
for (a,b) in ((1880,2030),(1480,1600),(990,1040),(440,540)):
    n=fs; w=np.hanning(n); S=[(np.fft.rfft((A[i:i+n]-A[i:i+n].mean())*w),np.fft.rfft((B[i:i+n]-B[i:i+n].mean())*w)) for i in range(int(a*fs),int(b*fs)-n,n//2)]
    X=np.array([s[0] for s in S])[:,:480]; Y=np.array([s[1] for s in S])[:,:480]; H=(Y*X.conj()).sum(0)/(abs(X)**2).sum(0); c=abs((Y*X.conj()).sum(0))**2/(abs(X)**2).sum(0)/(abs(Y)**2).sum(0)
    print(a,b,"windows",len(X)); print("coh ",[round(float(c[k:k+20].mean()),2) for k in range(0,480,20)]); print("|H| ",[round(float(abs(H[k:k+20]).mean()),2) for k in range(0,480,20)]); print("arg ",[round(float(np.angle(H[k])),1) for k in range(5,480,20)])
