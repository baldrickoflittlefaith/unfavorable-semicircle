"""2: line up and average every play of each recording. python average.py WORK layers.json > average.txt   -> WORK/avg_{long,early,late}.npz (8820 Hz: average, two halves, number of plays)
Recordings: long = A, early = C, late = D followed by B (joined 58.48 s in). Lag of each play against the average so far in 4 s windows (150-2400 Hz, 625 Hz multiples cut), parabola through the peak; middle lag used.
Plays are weighted by shared strength / private strength squared, per 4 s, so a play with another layer on top counts less there."""
import sys,json,numpy as np; from scipy.signal import resample_poly
W=sys.argv[1]; G=json.load(open(sys.argv[2])); R=8820; X=np.memmap(W+"/h44.s16",np.int16,"r"); Q=4*R
def rd(t,n): a=int(round(t*44100)); y=resample_poly(np.asarray(X[a-441:a+n*5+441],float),1,5); return y[88:88+n]     # n samples at 8820
def cut(x,a=150,b=2400):
    F=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/R); k=(f<a)|(f>b)
    for m in range(625,2500,625): k|=abs(f-m)<8
    F[k]=0; return np.fft.irfft(F,len(x))
def shift(x,d): F=np.fft.rfft(x); f=np.fft.rfftfreq(len(x)); return np.fft.irfft(F*np.exp(2j*np.pi*f*d),len(x))
for name,pl in (("long",G[0]),("early",G[2]),("late",G[3]+[[a,b,p+58.48] for a,b,p in G[1]])):
    N=int((max(p+b-a for a,b,p in pl)+1)*R); pl=sorted(pl,key=lambda q:q[0]-q[1]); 
    if name=="late": pl=sorted(pl,key=lambda q:q[2])
    A=np.zeros(N); C=np.zeros(N); H=[[np.zeros(N),np.zeros(N)] for _ in (0,1)]; cnt=np.zeros(N,int); print("\n"+name,"%.1f s"%(N/R-1)); 
    for q,(a,b,p) in enumerate(pl):
        i0=int(p*R); a2=a+(i0/R-p); n=int((b-a)*R)-50; n=min(n,N-i0); y=rd(a2,n); fy=cut(y); w=np.zeros(n); lags=[]
        ref=np.where(C[i0:i0+n]>0,A[i0:i0+n]/np.maximum(C[i0:i0+n],1e-12),0)
        if q:
            fr=cut(ref); L=[]
            for i in range(0,n-Q+1,Q):
                u,v=fr[i:i+Q],fy[i:i+Q]
                if (C[i0+i:i0+i+Q]>0).mean()<.9: continue
                c=np.fft.irfft(np.fft.rfft(v,2*Q)*np.conj(np.fft.rfft(u,2*Q)),2*Q); c=np.r_[c[-130:],c[:131]]; k=int(c.argmax())
                if 0<k<260: L.append((i,k-130+.5*(c[k-1]-c[k+1])/(c[k-1]-2*c[k]+c[k+1]),c[k]/np.sqrt((u@u)*(v@v))))
            L=np.array(L); d=np.median(L[L[:,2]>=np.median(L[:,2]),1]); near=abs(L[:,1]-d)<1.5; sl=np.polyfit(L[near,0]/R,L[near,1],1)[0]*60 if near.sum()>8 else np.nan
            y=shift(y,d); fy=shift(fy,d); m=np.median(L[:,2])
        else: d=0; sl=0; m=1; near=np.array([True]); fr=fy
        for i in range(0,n,Q):
            u,v=fr[i:i+Q],fy[i:i+Q]; ok=(C[i0+i:i0+i+len(u)]>0).mean()>.9
            g=max(.05,(u@v)/max(u@u,1e-9)) if ok else 1.; pr=max(.1*v.std(),(v-g*u).std()) if ok else .3*v.std()
            if v.std()<1: continue
            w[i:i+Q]=g/pr**2; y[i:i+Q]/=g; w[i:i+Q]*=g
        A[i0:i0+n]+=w*y; C[i0:i0+n]+=w; H[q%2][0][i0:i0+n]+=w*y; H[q%2][1][i0:i0+n]+=w; cnt[i0:i0+n]+=1
        print("  HARVEST %8.1f, %5.1f s, from %6.1f s: lag %+.2f samples (8820/s), %d of %d windows within 1.5, drift %+.3f samples a minute, middle match %.2f"%(a,b-a,p,d,near.sum(),len(near),sl,m))
    f=lambda a,c: (a/np.maximum(c,1e-12)*(c>0)).astype(np.float32)
    np.savez(W+"/avg_%s.npz"%name,avg=f(A,C),a=f(*H[0]),b=f(*H[1]),n=cnt); print("  plays per second, every 10 s:",cnt[::10*R].tolist())
