from sym import *
f=int(np.load(S+"first.npy"))-5.25
w,s=fit(f,200,220); np.save(S+"wbest.npy",w); print("rms rows 220-420",s)
def stream(n0,n1): # value n0..n1 on the grid of the table (relative to its first byte)
    o=[]
    for a in range(n0,n1,20000):
        n=f+np.arange(a,min(a+20000,n1)); o.append(np.c_[sfeat(n.astype(float)),np.ones(len(n))]@w)
    return np.concatenate(o)
if __name__=="__main__":
    n0=-int(f)+100; v=stream(n0,int(150*2400-f)); np.save(S+"stream.npy",v); np.save(S+"stream_n0.npy",n0); idx=n0+np.arange(len(v))
    print("sec: median, p10, p90, strength of 28-row and 68-row and 4-byte columns")
    for t in range(0,150,2):
        i=int(t*2400-f-n0); u=v[max(0,i):i+4800]
        if len(u)<4700: continue
        def col(k): z=u[:len(u)//k*k].reshape(-1,k); return z.mean(0).var()/(z.var()/len(z))
        print(t,*np.round(np.percentile(u,[50,10,90])).astype(int),"%.1f %.1f %.1f %.1f"%(col(28),col(68),col(4),col(27)))
