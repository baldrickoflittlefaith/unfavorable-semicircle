"""1b: how far each pair of copies agrees, and how the line-up moves. python extent.py HARVEST_8k_mono.s16 > extent.txt
0.5 s windows, 60-3500 Hz, 625 Hz multiples cut, within 5 ms of the section's distance. Luck = same windows 7.3 s out of step."""
import sys,itertools,numpy as np
R=8000; X=np.memmap(sys.argv[1],np.int16,"r"); T=[614.207,3392.607,3662.729,7925.596,10511.051,15257.485,17842.941]; A,B=-300,330
S=[]
for t in T:
    i=int(round((t+A)*R)); x=np.asarray(X[i:i+(B-A)*R],float); F=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/R); k=(f<60)|(f>3500)
    for m in range(625,3500,625): k|=abs(f-m)<8
    F[k]=0; S.append(np.fft.irfft(F,len(x)))
W=R//2; q=40
def run(a,b,off=0):
    o=[]
    for i in range(q,len(a)-W-q-abs(off),W):
        p=a[i:i+W]; z=b[i+off-q:i+off+W+q]; r=np.correlate(z,p,"valid"); c=np.r_[0,np.cumsum(z*z)]; r=r/np.sqrt((c[W:]-c[:-W])*(p@p)+1e-3); k=abs(r).argmax(); o.append((r[k],k-q))
    return np.array(o)
for a,b in itertools.combinations(range(7),2):
    v=run(S[a],S[b]); c=run(S[a],S[b],int(7.3*R)); th=np.quantile(abs(c[:,0]),.99); g=abs(v[:,0])>th; t=A+np.arange(len(v))*.5; sec=(t>=4)&(t<32.5)
    runs=[]; i=0
    while i<len(g):      # a run may miss 2 windows
        if g[i]:
            j=i
            while g[j+1:j+4].any(): j+=1+int(np.argmax(g[j+1:j+4]))
            if g[i:j+1].sum()>=5: runs.append("%.1f to %.1f (%.2f, shift %s)"%(t[i],t[j]+.5,np.median(abs(v[i:j+1,0])),np.unique(v[i:j+1,1][g[i:j+1]]).astype(int).tolist()[:6]))
            i=j+1
        else: i+=1
    print("%d-%d luck 99%% %.2f | in the section %.0f%% of windows, median %.2f | runs: %s"%(a+1,b+1,th,100*g[sec].mean(),np.median(abs(v[sec,0])),"; ".join(runs)))
