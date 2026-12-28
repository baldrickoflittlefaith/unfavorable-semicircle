import numpy as np, sys
S=__import__("os").environ["B49999"]+"/"; v=np.load(S+"stream.npy"); n0=int(np.load(S+"stream_n0.npy")); f=int(np.load(S+"first.npy"))-5.25
at=lambda t:int(round(t*2400-f-n0)); T=lambda i:(i+n0+f)/2400
def norm(u): # slow offset and gain from the low and high ends
    from scipy.ndimage import percentile_filter,uniform_filter1d
    lo=uniform_filter1d(percentile_filter(u,12,201),201); hi=uniform_filter1d(percentile_filter(u,92,201),201); return (u-lo)*113/np.maximum(hi-lo,20)
def cut(u,sg=16.,M=70):
    n=len(u); z=-.5*(u/sg)**2-np.log(sg*2.5066); g=np.arange(45,123,3)[:,None]; c=np.log(np.exp(-.5*((u[None]-g)/sg)**2).mean(0)/(sg*2.5066)+1e-12); C=np.r_[0,np.cumsum(c)]
    B=np.full(n+1,-1e18); P=np.zeros(n+1,int); B[:M+5]=0  # free start
    fl=-np.log(140.)  # the length byte: any value
    for e in range(8,n+1):
        m=np.arange(1,min(M,e-5)+1); s=e-m-5; q=B[s]+fl+z[s+1]+z[s+2]+z[s+3]+(C[e-1]-C[s+4])+z[e-1]-np.log(M); k=int(q.argmax())
        if q[k]>B[e] or e>M+5: B[e]=q[k]; P[e]=m[k]
    e=int(n-60+B[n-60:].argmax()); o=[]; end=e
    while e>M+5: m=P[e]; s=e-m-5; o.append((s,m)); e=s
    return o[::-1],B[end]/end
def test(u,label,show=False):
    w=norm(u); o,ll=cut(w); s=np.array([a for a,_ in o]); m=np.array([b for _,b in o]); L=w[s]; r=np.corrcoef(L,m+1)[0,1]; rng=np.random.default_rng(0); c=[np.corrcoef(rng.permutation(L),m+1)[0,1] for _ in range(1000)]
    d=np.abs(L-(m+1)); print("%-22s entries %d, likelihood %.3f, length byte with letters: r %.3f (shuffled max %.3f), median miss %.1f (shuffled %.1f)"%(label,len(o),ll,r,max(c),np.median(d),np.median([np.median(np.abs(rng.permutation(L)-m-1)) for _ in range(200)])))
    return w,o,r
if __name__=="__main__":
    a,b=at(.5),at(2.33); u=v[a:b]; w,o,r=test(u,"0.50-2.33 s"); test(u[::-1].copy(),"the same backwards")
    for t in list(np.arange(30,90,6))+list(np.arange(92,110,2))+[132,146]: test(v[at(t):at(t)+b-a],"%.0f s"%t)
    for s,m in o: print("%.4f len %4.0f letters %2d | "%(T(a+s),w[s],m)+" ".join("%d"%x for x in w[s+4:s+4+m])+" | "+"".join(chr(int(np.clip(round(x),32,126))) for x in w[s+4:s+4+m]))
