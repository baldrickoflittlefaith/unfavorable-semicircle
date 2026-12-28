"""STRAND's lower half, a look without a mark: the distances between the starts of neighbouring lit runs.   $P $R/t2_strand3.py > $R/t2_strand3.txt"""
import numpy as np
a=np.load("analysis/shared-sources/set.npz")["STRAND"]; rng=np.random.default_rng(1)
for n,x in(("lower",a[249:]),("upper",a[:249])):
    l=x.reshape(-1,3).max(1)>=16; s=np.flatnonzero(l[1:]&~l[:-1])+1; e=np.flatnonzero(~l[1:]&l[:-1])+1; L=e[np.searchsorted(e,s[:len(e)])%len(e)]-s[:len(e)]; L=L[L>0]; u=np.zeros(len(l)); u[s]=1; f=np.fft.rfft(u-u.mean(),2*len(u)); c=np.fft.irfft(abs(f)**2)[:200]/len(u)/u.mean()**2; o=np.argsort(-c[1:])[:12]+1
    print(n,"half: lit share %.3f, runs %d; length of a run"%(l.mean(),len(s)),np.bincount(np.minimum(L,12))[1:].tolist(),"| distances between starts more common than chance (excess in share)",[(int(i),round(float(c[i]),2)) for i in o])
    b=x.reshape(-1,3)[l]; print("   colours of the lit pixels, middle",np.median(b,0).tolist(),"; distances 1 to 80:",[round(float(v),1) for v in c[1:81]])
