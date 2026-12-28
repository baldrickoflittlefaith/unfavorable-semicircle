import numpy as np,sys
S=sys.argv[1];c=np.load(S+"/cab_bw.npy").reshape(32,32);mc=c!=128;c=np.where(mc,(c>128)-.45,0.)
z=np.load(S+"/meta.npz");ok=np.zeros(4096,bool);ok[z["mn"]]=1;ok=ok.reshape(64,64);N=np.load(S+"/N.npy").astype(float).mean(2);N[~ok]=N[ok].mean()
def best(N):
    b=[]
    for nm,M in(("half",N.reshape(32,2,32,2).mean((1,3))),("full",N),("dec00",N[::2,::2]),("dec11",N[1::2,1::2])):
        M=(M-M.mean())/M.std();s=len(M)
        for t in range(8):
            q=np.rot90(c,t%4); q=q.T if t>3 else q; Q=np.zeros((s,s));Q[:32,:32]=q
            r=np.fft.ifft2(np.fft.fft2(M)*np.fft.fft2(Q).conj()).real/np.sqrt((q**2).sum()); i=np.abs(r).argmax();b.append((abs(r.flat[i]),nm,t,divmod(int(i),s)))
    return max(b)
print(best(N));rng=np.random.default_rng(0);print("shuffled",np.percentile([best(rng.permutation(N.ravel()).reshape(64,64))[0] for _ in range(200)],[50,95]))
d=np.load(S+"/fmi.npz");print("FMI",d["n"],d["mv"],d["nf"],[int(np.abs(d["snd"][d["off"][i]:d["off"][i+1]]).max()) if d["off"][i+1]>d["off"][i] else -1 for i in range(16)]);print(np.median(d["img"],(1,2)).astype(int).tolist())
