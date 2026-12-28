"""Step 3e: signs of a file, text or a picture in A and B, at 48,000 ticks a second.  python -B signs.py WORK > signs.txt"""
import sys,numpy as np; from scipy.fft import rfft,irfft
W=sys.argv[1]+"/"; R=48000; v=np.fromfile(W+"jv.f4","f4"); S={"A":np.load(W+"A.npy")[84272:3293712].astype("f4"),"B":np.load(W+"B.npy")[:7776952].astype("f4")}
# steps of the wave where B plays alone (values as read, not rounded)
b=v[3300000:3450000]; d=np.abs(np.diff(b)); print("B alone, ticks %d: height within 0.1 of a level %.2f%%; steps over 0.2: %d; share of them over 71%% of full height %.1f%%, over 90%% %.1f%%"%(len(b),100*np.mean(np.abs(np.abs(b)-1)<.1),(d>.2).sum(),100*np.mean(d[d>.2]>1.42),100*np.mean(d[d>.2]>1.8)))
b=v[7600500:7748000]; d=np.abs(np.diff(b)); print("   the same in the second place alone: steps over 71%% %.1f%%, over 90%% %.1f%%"%(100*np.mean(d[d>.2]>1.42),100*np.mean(d[d>.2]>1.8)))
for nm,x in S.items():
    # text: a line at the character rate, 8 times the noise beside it, in at least half of the 10 s stretches
    n=1<<19; H=[]
    for a in range(0,len(x)-n+1,n): H.append(np.abs(rfft(x[a:a+n]*np.hanning(n)))**2)
    H=np.array(H); f=np.arange(n//2+1)*R/n; o=[]
    for c in list(range(50,401,5))+[1000,1500,1468,2500,5000,8000]:
        i=int(round(c*n/R)); p=H[:,i-1:i+2].max(1); q=np.median(np.c_[H[:,i-40:i-5],H[:,i+6:i+41]],1); m=np.median(np.array([H[:,j-1:j+2].max(1) for j in range(i-39,i+40,3)]),0); o.append((np.mean(p>8*m),c,np.median(p/m)))
    print(nm,"stretches",len(H),"; steady line at a character or byte rate (share of stretches, rate, times the noise):",[tuple(round(float(u),2) for u in t) for t in sorted(o,reverse=True)[:4]])
    # rows: likeness of neighbouring rows for every length 2..5000, in 20 places; jumps' spacing
    o=[]
    for a in np.linspace(0,len(x)-400000,20).astype(int):
        y=x[a:a+300000]-x[a:a+300000].mean(); F=rfft(y,1<<20); c=irfft(np.abs(F)**2)[:5001]/(y@y); o.append(c)
    o=np.array(o); far=o[:,200:]; k=far.argmax(1)+200; print("   rows of 200 to 5,000: best likeness %.2f to %.2f, at lengths %s"%(far.max(1).min(),far.max(1).max(),k.tolist()))
