"""The sample behind the raster: its repeats, their average, the exact rate. python -B sample.py"""
from lib import *; from notes import comb
def lay(y,x):
    n=len(y); y=y-y.mean(); y=y/np.sqrt(y@y); N=sf.next_fast_len(len(x)+n,real=True); c=sf.irfft(sf.rfft(x,N)*sf.rfft(y,N).conj(),N)[:len(x)-n+1]; q=np.cumsum(np.r_[0,x.astype(float)**2]); e=q[n:]-q[:-n]; return np.where(e>.02*np.median(e[e>0]),c/np.sqrt(np.maximum(e,1e-9)),0)
def peaks(c,cut,gap): 
    o=[]; c=c.copy()
    while (i:=int(abs(c).argmax())) is not None and abs(c[i])>=cut: o.append((i,float(c[i]))); c[max(0,i-gap):i+gap]=0
    return sorted(o)
if __name__=="__main__":
    R={k:np.load(W/f"rest-{k}.npy") for k in BRO}; L=int(.9*FS); y=R[5][1][int(60.5*FS):][:L]
    for r in range(3):                                                      # start again from the average
        S=[]
        for k in (5,4):
            for i,v in peaks(lay(y,R[k][1]),.6,L//2): S.append((k,i,v,R[k][1][i:i+L]))
        A=np.array([s[3] for s in S]); w=[a@y/(a@a) for a in A]; y=np.mean([a*q for a,q in zip(A,w)],0)
    o,e=np.mean(A[::2],0),np.mean(A[1::2],0); print(len(S),"repeats at 0.6 or more in 5 R and 4 R:"," ".join("%d:%.2f(%.2f)"%(s[0],s[1]/FS,s[2]) for s in S)); print("odd against even repeats, likeness %.4f"%np.corrcoef(o,e)[0,1])
    for k in BRO:
        for c in (0,1): p=peaks(lay(y,R[k][c]),.3,L//2); b=max(abs(lay(y[::-1],R[k][c]))); print(k,"LR"[c],"places at 0.3 or more:",len(p),"highest %.2f, backwards %.2f"%(max([abs(v) for _,v in p],default=0),b)," ".join("%.2f(%.2f)"%(i/FS,v) for i,v in p[:12]))
    np.save(W/"sample.npy",y); best=None
    for a in np.arange(.0,.8,.05):
        z=y[int(a*FS):int((a+.2)*FS)]
        if len(z)<int(.2*FS): break
        g=np.arange(370,381,.01); m=[sum(comb(z,F,6)) for F in g]; e=sum(comb(z,g[int(np.argmax(m))],6)**2)/((z*z).sum()*(np.hanning(len(z))**2).sum())*2; print("  %.2f-%.2f s F %.2f, share of the power in the lines %.2f"%(a,a+.2,g[int(np.argmax(m))],e))
