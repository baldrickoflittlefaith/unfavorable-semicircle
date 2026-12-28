"""Step 1, addition: images with phases only. python -B clock2.py plant | real [numbers]"""
import clock; from clock import *
def phases(x,lo=LO,hi=HI):
    X=np.fft.rfft((x-x.mean())*np.hanning(len(x)),Q)[:int(hi/df)+2]; X=X/(abs(X)+1e-30); K=np.arange(int(lo/df),int(hi/df)); out=np.zeros(len(K))
    for j,k in enumerate(K): a=np.arange(int(k*.3),int(k*.5)-int(3/df)); out[j]=abs((X[k-a]*X[a]).mean())
    return K*df,out
def judge2(tag,sig,nsh=20):
    H=[]
    for t in range(0,len(sig)-N+1,N):
        x=sig[t:t+N].astype(float)
        if x.std()<.003: continue
        K,v=phases(x); i=v.argmax(); s=0
        for _ in range(nsh):
            s=max(s,phases(shuffle(x))[1].max())
            if s>=v[i]: break
        H.append((K[i],v[i],s,v[(K>745)&(K<775)].max()))
    P_=[h for h in H if h[1]>h[2]]; best=max([sum(abs(g[0]/h[0]-1)<1e-3 for g in P_) for h in P_],default=0)
    print(tag,"phases stretches",len(H),"above shuffled",len(P_),"most with one R",best,"|"," ".join("%.2f:%.3f/%.3f(%.3f)"%h for h in H),flush=True)
clock.judge=judge2
if __name__=="__main__":
    src=open(clock.__file__).read().split('if __name__=="__main__":')[1]; judge=judge2; exec("if 1:"+src)
