"""A against B, and the end of B against B, at other speeds (graphics card, under 2 GB).  python -B selfspeed.py WORK > selfspeed.txt"""
import sys,numpy as np,torch; torch.set_num_threads(1); D="cuda"; torch.cuda.set_per_process_memory_fraction(.15); W=sys.argv[1]+"/"; R=12000; torch.backends.cuda.cufft_plan_cache[0].max_size=8
def down(x): X=np.fft.rfft(x.astype("f4")); n=len(x)//4; return np.fft.irfft(X[:n//2+1],n).astype("f4")
A=down(np.load(W+"A.npy")[84272:3293712]); B=down(np.load(W+"B.npy")[:7776952])
def even(x,n):
    X=torch.fft.rfft(x,n); a=X.abs()**2; h=max(2,int(30*n/R)); c=torch.nn.functional.pad(a.double().cumsum(-1),(1,0)); i=torch.arange(a.shape[-1],device=D); m=((c[...,(i+h+1).clamp(max=len(i))]-c[...,(i-h).clamp(min=0)])/(2*h+1)).float(); X=X/(m+1e-3*m.amax(-1,keepdim=True)).sqrt(); f=i*R/n; X[...,(f<60)|(f>5500)]=0; return X
def hunt(nm,src,places,ref,dur=.5):
    N=1<<21; y=torch.fft.irfft(even(torch.tensor(ref,device=D),N),N); Y=torch.fft.rfft(y); c=torch.nn.functional.pad((y.double()**2).cumsum(0),(1,0)); best=[]; bk=0.
    for q in np.exp(np.arange(np.log(.25),np.log(4),.0015)):
        M=int(dur*R); L=int(round(M/q)); P=torch.tensor(np.stack([src[int(p*R):int(p*R)+L] for p in places]),device=D); X=torch.fft.rfft(P); Z=torch.zeros(len(places),M//2+1,dtype=X.dtype,device=D); k=min(X.shape[1],Z.shape[1]); Z[:,:k]=X[:,:k]; t=torch.fft.irfft(Z,M); t=torch.fft.irfft(even(t,2*M),2*M)[:,:M]
        e=(c[M:]-c[:-M]).float()[:len(ref)-M]; e=(e+.1*e.mean()).sqrt()
        for d in (0,1):
            u=t.flip(1) if d else t; s=torch.fft.irfft(Y*torch.fft.rfft(u,N).conj(),N)[:,:len(ref)-M]/e/u.norm(dim=1,keepdim=True); v,j=s.abs().max(1)
            if d: bk=max(bk,float(v.max()))
            else: best+= [(float(a),round(float(q),4),places[i],int(b)/R) for i,(a,b) in enumerate(zip(v,j))]
    best.sort(reverse=True); g=[b for b in best if b[0]>bk]; line=0
    for a in g:
        n=len({b[2] for b in g if abs(b[1]/a[1]-1)<.002 and abs((b[3]-a[3])-(b[2]-a[2])*a[1])<.05*max(1,abs(b[2]-a[2]))}); line=max(line,n)
    print("%s: %d pieces; backwards highest %.3f; best %s; over it %d, most in line %d"%(nm,len(places),bk,"; ".join("%.3f slowed by %.4f, piece %.1f s at %.2f s"%b for b in best[:4]),len(g),line),flush=True)
i=np.arange(0,int(20*R*1.0)); q=1.37; X=np.fft.rfft(B[40*R:60*R]); n=int(round(20*R/q)); ct=np.fft.irfft(X[:n//2+1],n).astype("f4")/q
hunt("control, B from 40 s at 1.37 times",ct,[1.,4.,7.,10.],B)
hunt("A in B",A,list(np.arange(2.,64.,5)),B)
hunt("B in A",B,list(np.arange(2.,158.,8)),A)
hunt("end of B in the first 147 s of B",B,[149.5,151.5,153.5,155.5,157.5,159.],B[:147*R])
