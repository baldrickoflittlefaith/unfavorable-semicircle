"""python -B stretches.py WORK : contradictions and readable share in each stretch; then the handshake against both channels."""
import sys,subprocess,numpy as np; from fractions import Fraction; from scipy.signal import resample_poly,fftconvolve
W=sys.argv[1]+"/"; SR=44100; a,L,R=np.fromfile(W+"aligned.f32","f4").reshape(3,-1); sg=lambda v:np.where(v>.5,1,np.where(v<-.5,-1,0))
def far(s,k=5): j=np.nonzero(np.diff(s.astype(int)))[0]; q=np.ones(len(s),bool); [q.__setitem__(slice(max(0,v-k),v+k+1),False) for v in j]; return q
sm=np.where(a>.8,1,np.where(a<-.8,-1,np.where(np.abs(a)<.25,0,9))); l,r=L>0,R>0; m=far(sg(a))&far(l)&far(r)&(sm!=9)&(np.abs(L)>.3)&(np.abs(R)>.3); e=l.astype(int)+r-1; rd=(np.abs(L)>.3)&(np.abs(R)>.3)
for t0,t1,w in ((.08,6.6,""),(6.7,7.4,"tonal"),(7.6,12.6,""),(12.8,13.5,"tonal"),(13.8,18.1,""),(18.2,22.8,""),(22.9,23.6,"tonal"),(23.8,28.1,""),(29.15,29.95,"tonal"),(30.3,36.8,""),(36.95,37.7,"tonal"),(37.9,40.9,"")):
    s=slice(int(t0*SR),int(t1*SR)); k=m[s]; print("%6.2f-%5.2f s %-6s contradictions %.2f%% of %d; both sides readable in the stereo copy %.1f%%; mono at full height %.1f%%"%(t0,t1,w,100*np.mean(e[s][k]!=sm[s][k]),k.sum(),100*rd[s].mean(),100*np.mean(sg(a[s])!=0)))
z=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-nostdin","-i","one-offs/second-channel/ZUFCHO-VVUJIxHRHUU.webm","-af","pan=mono|c0=c1","-ar","44100","-f","f32le","-"],capture_output=True).stdout,"f4"); h=z[int(2.71*SR):int(3.89*SR)]; h=h-h.mean()
def ncc(p,x):
    n=min(len(p),len(x)); b=[]
    for s in ([0] if len(p)<=len(x) else range(0,len(p)-n+1,n)): q=p[s:s+n]; b.append(np.abs(fftconvolve(x,q[::-1],"valid")/np.sqrt(fftconvolve(x**2,np.ones(n),"valid").clip(.05*n)*(q**2).sum())).max())
    return max(b)
print("HANDSHAKE (ZUFCHO right 2.71-3.89 s) as a wave, highest likeness forwards / backwards; slowed by")
o=[]
for u in (1,48/44.1):
    for k in range(-3,7):
        f=2.**k*u; q=Fraction(f).limit_denominator(147); y=resample_poly(h,q.numerator,q.denominator)
        # a slowed handshake is compared at a lower rate
        d=max(1,min(16,int(2**max(0,k-1)))); y=resample_poly(y,1,d); v=[]
        for X in (L,R): x=resample_poly(X,1,d); v+=[ncc(y,x),ncc(y[::-1],x)]
        o.append(v); print("   %.4f: left %.3f / %.3f, right %.3f / %.3f"%(f,*v),flush=True)
o=np.array(o); print("   highest forwards %.3f, highest backwards %.3f"%(o[:,[0,2]].max(),o[:,[1,3]].max()))
own=np.array(L); i=20*SR; own[i:i+len(h)]=np.sign(own[i:i+len(h)]+1.0*h/h.std()); print("   OWN TEST, handshake laid over the left channel and overloaded: %.3f / %.3f"%(ncc(h,own),ncc(h[::-1],own)))
