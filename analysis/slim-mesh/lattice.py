import sys,numpy as np
Y=np.load(sys.argv[1]+"/yuv.npy"); K=np.load(sys.argv[1]+"/kind.npy")
for i,n in enumerate("YUV"):
    v=np.round(Y[:,i]).astype(int); h=np.bincount(v,minlength=256); lo,hi=np.quantile(v,[.005,.995]).astype(int); print(n,lo,h[lo:hi+1].tolist())
d=np.diff(Y,axis=0)
for i,n in enumerate("YUV"): h=np.bincount(np.abs(np.round(d[:,i])).astype(int),minlength=60); print("step to next frame |d"+n+"|",h[:50].tolist())
# grey frames
g=(abs(Y[:,1]-128)<1)&(abs(Y[:,2]-128)<1); print("grey frames",g.mean(),"per round",[round(g[k*14130:(k+1)*14130].mean(),3) for k in range(6)])
# lag-in-time equality of successive frame
e=(np.abs(d)<.6).all(1); print("held to next frame",e.mean()); print("by frame mod 12",[round(e[np.arange(len(e))%12==m].mean(),3) for m in range(12)])
