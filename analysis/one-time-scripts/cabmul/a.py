import numpy as np,sys
S=sys.argv[1]; d=np.load(S+"/cab.npz"); n=d["n"];snd=d["snd"].astype(float);o=d["off"]
L=np.diff(o)/16000; print("len",np.unique(L.round(2),return_counts=True))
print("lr",np.unique(d["lr"],return_counts=True)); print("mv",np.percentile(d["mv"],[0,50,90,100]),"nf",np.unique(d["nf"],return_counts=True))
H=160
for i in list(range(12))+[102,267,268,300,301]:
    a=snd[o[i]:o[i+1]]; k=len(a)//H; hp=np.diff(a[:k*H],prepend=0)
    e=np.sqrt((hp.reshape(k,H)**2).mean(1)); db=20*np.log10(e+1)
    print(n[i],k,"".join(" .:-=+*#%@"[min(9,int(x/8))] for x in db[::4]))
