import numpy as np,sys,collections
S=sys.argv[1];z=np.load(S+"/meta.npz");b=z["mbg"].round().astype(int)
for c in range(3): h=np.bincount(b[:,c],minlength=256); print("RGB"[c],[(int(i),int(h[i])) for i in np.argsort(-h)[:14]], "coarse",[int(x) for x in h.reshape(16,16).sum(1)])
pal={"O":(253,155,0),"L":(0,98,254),"D":(0,10,255),"G":(0,88,0)}
for k,p in pal.items():
    m=np.abs(b-p)<=3; print(k,"match pattern RGB",{f"{i:03b}":int(((m*[4,2,1]).sum(1)==i).sum()) for i in range(8)})
rng=np.random.default_rng(0)
far=b[(np.abs(b-[253,155,0]).max(1)>6)&(np.abs(b-[0,98,254]).max(1)>6)];print(len(far));print(far[rng.permutation(len(far))[:120]].tolist())
