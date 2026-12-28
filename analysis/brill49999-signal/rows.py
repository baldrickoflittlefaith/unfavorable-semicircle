import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
S=__import__("os").environ["B49999"]+"/"; a=np.memmap(S+"a.f32","<f4").reshape(-1,2)[:,1]; sr=44100
def val(t0,d,r=5000.,ph=0):
    s=int(t0*sr)-100; x=np.array(a[s:s+int((d+.02)*sr)+200],float); t=(np.arange(int(np.ceil(t0*r)),int((t0+d)*r))+ph)/r; q=t*sr-s; i=q.astype(int)
    k=np.arange(-15,17); w=np.sinc((q-i)[:,None]-k)*np.hanning(34)[1:-1]; return (x[i[:,None]+k]*w).sum(1)
if __name__=="__main__":
    for t0,d in ((14,12),(132,12),(210,8),(385,10),(1045,12),(60,6)):
        K=[]
        for p in range(24):
            v=val(t0,d,ph=p/24); v=v-v.mean(); K.append((v**4).mean()/(v**2).mean()**2)
        print(t0,"kurtosis by place",np.round(K,2))
    fig,ax=plt.subplots(2,3,figsize=(26,30))
    for q,(t0,w) in zip(ax.flat,((14,96),(132,96),(210,96),(385,96),(5,96),(60,96))):
        v=val(t0,4); v=v[:len(v)//w*w].reshape(-1,w); q.imshow(v,aspect="auto",cmap="gray",interpolation="nearest",vmin=np.percentile(v,2),vmax=np.percentile(v,98)); q.set_title("%g s, %d values a row"%(t0,w))
    plt.tight_layout(); plt.savefig(S+"rows.png",dpi=50)
