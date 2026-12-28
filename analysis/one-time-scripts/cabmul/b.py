import numpy as np,sys,hashlib,collections
S=sys.argv[1]; d=np.load(S+"/cab.npz"); n=d["n"];snd=d["snd"];o=d["off"];img=d["img"].astype(int)
h=[hashlib.md5(snd[o[i]:o[i+1]].tobytes()).hexdigest()[:6] for i in range(len(n))]
c=collections.Counter(h); print(len(c)); 
for k,v in c.most_common(30):
    j=h.index(k); print(k,v,n[j],(o[j+1]-o[j])/16000,[int(n[i]) for i in range(len(n)) if h[i]==k][:12])
m=np.median(img,(1,2)); print("bg",collections.Counter(map(tuple,m.astype(int).tolist())).most_common(20))
hi=[hashlib.md5(x.tobytes()).hexdigest() for x in d["img"]]; print("distinct images",len(set(hi)))
dots=(np.abs(img-m[:,None,None]).max(3)>40).sum((1,2)); print("dots",np.bincount(dots))
g=np.full(1024,128); g[n]=m.mean(1)
print("\n".join("".join("?" if v==128 else ("#" if v<128 else ".") for v in r) for r in g.reshape(32,32)))
sym={k:i for i,(k,v) in enumerate(c.most_common())}
s=np.full(1024,-1); s[n]=[sym[x] for x in h]
print("\n".join("".join("?" if v<0 else chr(65+v) if v<26 else chr(97+v-26) for v in r) for r in s.reshape(32,32)))
from math import lgamma
cnt=np.array(list(c.values())); print("chi2 uniform",((cnt-cnt.mean())**2/cnt.mean()).sum(),"df 18")
bw=(m.mean(1)>128).astype(int); sy=s[n]
T=np.array([np.bincount(sy[bw==b],minlength=19) for b in (0,1)]);E=T.sum(1)[:,None]*T.sum(0)/T.sum();print(T);print("chi2 sound v colour",((T-E)**2/E).sum(),"df18")
np.save(S+"/cab_sym.npy",s); np.save(S+"/cab_bw.npy",g)
