"""1a: every place in HARVEST where the section comes back at normal speed. python repeats.py HARVEST_8k_mono.s16 AVERAGE.wav > repeats.txt
Six 3 s pieces of the average (60-1900 Hz, 625 Hz multiples cut) against every place, and the same pieces backwards for luck."""
import sys,wave,numpy as np
from scipy.signal import resample_poly
R=4000; X=np.memmap(sys.argv[1],np.int16,"r")
w=wave.open(sys.argv[2]); a=np.frombuffer(w.readframes(w.getnframes()),"<i2").astype(float); a=resample_poly(a,40,441)
def filt(x):
    F=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/R); k=(f<60)|(f>1900)
    for m in (625,1250,1875): k|=abs(f-m)<8
    F[k]=0; return np.fft.irfft(F,len(x))
a=filt(a); L=3*R; T0=[4.2,8.7,13.2,17.7,22.2,26.7]; T=[a[int(t*R):int(t*R)+L] for t in T0]
N=1<<19; H=N-L
Q=[np.conj(np.fft.rfft(t/np.sqrt(t@t),N)) for t in T]+[np.conj(np.fft.rfft(t[::-1]/np.sqrt(t@t),N)) for t in T]
n=len(X)//2; hits=[[] for _ in Q]; mx=np.zeros(12)
for s in range(0,n-L,H):
    y=resample_poly(np.asarray(X[2*s:2*(s+N)],float),1,2); y=filt(y); m=len(y)-L+1; Y=np.fft.rfft(y,N); c=np.r_[0,np.cumsum(y*y)]; e=np.sqrt(np.maximum(c[L:]-c[:-L],L*400.))
    for i,q in enumerate(Q):
        r=np.fft.irfft(Y*q,N)[:m]/e; b=np.abs(r); mx[i]=max(mx[i],b.max())
        for _ in range(12):
            k=int(b.argmax()); hits[i].append((b[k],(s+k)/R,np.sign(r[k]))); b[max(0,k-R//2):k+R//2]=0
luck=mx[6:].max(); print("backwards pieces, best of the whole file:",mx[6:].round(3),"-> mark %.3f"%luck)
G=[]
for i in range(6):
    h=sorted(hits[i],reverse=True); print("\npiece at %.1f s: "%T0[i]+"  ".join("%.3f@%.3f%s"%(r,t,"-" if g<0 else "") for r,t,g in h[:9])); G+=[(t-T0[i],r,i,t) for r,t,g in h if r>luck]
G.sort(); print("\nplaces over the mark, grouped by where the section would start"); j=0
while j<len(G):
    k=j
    while k+1<len(G) and G[k+1][0]-G[k][0]<.005: k+=1
    print("start %.3f  pieces %s  %s"%(np.mean([g[0] for g in G[j:k+1]]),[g[2] for g in G[j:k+1]],[round(g[1],3) for g in G[j:k+1]])); j=k+1
