"""The step of the count in ⊕BELT 0 left, 278.31 to 278.41 s. python -B belt0_step.py"""
import re; from lib import *; rng=np.random.default_rng(1)
v=np.array([[float(q) for q in w.split("/")] for l in open(H_/"belt0_rows.txt") if re.match(r" *\d+ 278",l) for w in l.split()[2:]]); i=np.arange(16,123); h=np.where((i>=47)&(i<=86),v[i,1],v[i,0]); h=np.where(abs(h)<.08,np.nan,h); ok=np.isfinite(h)
def f(k):
    s,c=np.polyfit(i[k],h[k],1); r=abs(h[k]-s*i[k]-c); k=k[r<4*np.median(r)]; s,c=np.polyfit(i[k],h[k],1); return 128/(122.5+c/s),s
k=np.flatnonzero(ok); j=v[123:133,0]; b=[f(rng.choice(k,len(k)))[0] for _ in range(500)]; print("rows used",len(k),"step by the zero crossing %.3f (95%% %.3f to %.3f); by the height after the jump (%.2f = -128 to -119) %.3f"%(f(k)[0],*np.percentile(b,(2.5,97.5)),np.median(j),f(k)[1]*123.5/-np.median(j)))
