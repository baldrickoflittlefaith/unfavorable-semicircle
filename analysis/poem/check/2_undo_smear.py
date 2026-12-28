import numpy as np,sys
S=sys.argv[1]; a=np.load(S+"/a2.npy")-32; pk=np.flatnonzero(a>30); print("FEND 2 marks",[(int(p),round(float(a[p]+32),1)) for p in pk])
R=60; rows=[p for p in pk if p>R and p+R<8600]
K=np.mean([a[p-R:p+R+1]/a[p] for p in rows],0); print("smear around a mark",np.round(K[R-6:R+7],3).tolist())
def undo(v,g):
    N=len(v); k=np.zeros(N); k[:R+1]=K[R:]; k[-R:]=K[:R]; F=np.fft.rfft(k); return np.fft.irfft(np.fft.rfft(v-32)*np.conj(F)/(np.abs(F)**2+1e-3),N)*g+32
b=undo(np.load(S+"/a2.npy"),1); q=[p for p in pk]; v=[b[p] for p in q]; 
seq=[97+i for i in range(26)]; g=np.median([(s-32)/(x-32) for s,x in zip(seq,v[:26])]); print("scale from a-z",round(float(g),4))
b=undo(np.load(S+"/a2.npy"),g); print("FEND 2 reads:","".join(chr(int(round(b[p]))) for p in q))
c=undo(np.load(S+"/a5.npy"),g); np.save(S+"/c5.npy",c); e=c[np.abs(c-32)<10]; print("background spread",round(float(e.std()),2))
n=np.round(c).astype(int); from collections import Counter
print(Counter(n.tolist()).most_common(8)); m=np.flatnonzero(c>41); print("marks",len(m))
t="".join(chr(k) if k>41 and k<127 else " " for k in n)
W=238
for r in range(0,40): print(t[r*W:(r+1)*W])
