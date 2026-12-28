"""HARVEST: long recording and slowest layer taken apart by the heights.  python -B harvest_layers.py WORK AVERAGES > harvest_layers.txt    AVERAGES: the folder with avg_early.npz of analysis/harvest-map/average.py"""
import sys,numpy as np; from scipy.signal import correlate,resample_poly; from hlib import SR,levels
W=sys.argv[1]+"/"; X=np.memmap(W+"harvest.s16","i2","r"); P=[l.split("\t") for l in open("analysis/harvest-elsewhere/plays.tsv") if l.startswith("long")]; Q=[(float(p[1])-float(p[3]),float(p[4])) for p in P]      # start of the recording in the video, second reached
def lag(i,j,at=5.,n=1<<18):
    a=int((Q[i][0]+at)*SR); b=int((Q[j][0]+at)*SR); u=np.sign(X[a:a+n].astype("f4")); v=np.sign(X[b-4000:b+n+4000].astype("f4")); c=correlate(v,u,"valid","fft"); k=int(c.argmax()); return b-4000+k-a,c[k]/n
def opp(a,b,n):
    s=o=0
    for q in range(0,n,1<<21): m=min(1<<21,n-q); u=X[a+q:a+q+m].astype("i4"); v=X[b+q:b+q+m].astype("i4"); k=(np.abs(u)>9830)&(np.abs(v)>9830); s+=k.sum(); o+=((u[k]>0)!=(v[k]>0)).sum()
    return s,100*o/max(s,1)
print("(a) SIDE OF THE WAVE IN TWO PLAYS OF THE LONG RECORDING")
big=[i for i in range(len(Q)) if Q[i][1]>90]; pairs=list(zip(big,big[1:]))[:9]+[(15,30)]
for i,j in pairs:
    n=int((min(Q[i][1],Q[j][1])-6)*SR); d,q=lag(i,j,min(5.,20.)); a=int((Q[i][0]+4)*SR); d2,_=lag(i,j,Q[i][1]*.6 if Q[i][1]<Q[j][1] else Q[j][1]*.6)
    s,o=opp(a,a+d,n); s1,o1=opp(a,a+d+1000,n); s2,o2=opp(a,a+d-1000,n); print("   plays at %6.0f and %6.0f s, %3.0f s: distance %d samples (later in the play %d); opposite sides %.2f%% of %d; laid 1,000 samples wrong %.1f%% and %.1f%%"%(Q[i][0],Q[j][0],n/SR,d,d2,o,s,o1,o2),flush=True)
i,j=13,14; d,_=lag(i,j,20.); a=int((Q[i][0]+4)*SR); u=X[a:a+430*SR]; v=X[a+d:a+d+430*SR]; k=(np.abs(u.astype("i4"))>27850)&(np.abs(v.astype("i4"))>27850); print("   plays at 6382 and 7170 s, only where both are over 0.85: opposite sides %.4f%% of %d"%(100*np.mean((u[k]>0)!=(v[k]>0)),k.sum()))
print("(b) THE SLOWEST LAYER UNDER THE PLAYS")
E=np.load(sys.argv[2]+"/avg_early.npz"); from scipy.signal import butter,sosfiltfilt
E=E["avg"].astype(float); r0=8820; bp=butter(3,(40,2000),"band",fs=r0,output="sos"); E=sosfiltfilt(bp,E)
def fast(y,a):     # the piece from video second a, 70.56 times as fast, 8,820 values a second
    n=int(len(y)/352.8); c=np.r_[0,np.cumsum(y)]; e=(np.arange(n+1)*352.8).round().astype(int); return sosfiltfilt(bp,np.diff(c[e])/np.diff(e))
def score(z):
    z=z-z.mean(); m=len(z); c=correlate(E,z,"valid","fft"); e=np.r_[0,np.cumsum(E*E)]; q=c/np.sqrt((e[m:]-e[:-m])*(z@z)); i=int(np.abs(q).argmax()); o=np.abs(q).copy(); o[max(0,i-200):i+200]=0; return q[i],i/r0,o.max()
def side(i,n,a0):  # side of the long recording from the OTHER plays (majority), play i from second a0 of the recording
    v=np.zeros(n,"f4")
    for j in big:
        if j==i or Q[j][1]<a0+n/SR-.5: continue
        d,q=lag(i,j,20.); a=int((Q[i][0]+a0)*SR)+d; v+=np.sign(X[a:a+n].astype("f4"))
    return v
for i in (10,11,12,13,14,15):
    a0=4.; n=int((Q[i][1]-6)*SR); a=int((Q[i][0]+a0)*SR); x=X[a:a+n].astype("f4")/32768; s=np.sign(x); S=np.where(np.abs(x)<.42,0,np.where(np.abs(x)<.93,x-.95*s,.24*s)); want=.7+(Q[i][0]+a0)/70.56
    v=side(i,n,a0); ok=v!=0; o=score(fast(x,0)); q=score(fast(S,0)); g=(v@x)/(v@v); less=score(fast(x-g*v,0)) if ok.any() else (0,0,0); S2=np.where((np.abs(x)<.42)|(x*v<0),0,np.where(np.abs(x)<.93,x-.95*np.sign(v),.24*np.sign(v))); q2=score(fast(np.where(ok,S2,S),0)) if ok.any() else (0,0,0)
    print("   play from %6.0f s, %3.0f s, belongs at %.2f s of the recording: wave as it is %+.3f at %.2f (elsewhere %.3f); less the average of the other plays %+.3f at %.2f (%.3f); taken apart by the heights %+.3f at %.2f (%.3f); same with the side from the other plays %+.3f at %.2f (%.3f)"%(Q[i][0],n/SR,want,*o,*less,*q,*q2),flush=True)
for a in (6000,6950): x=X[a*SR:(a+200)*SR].astype("f4")/32768; print("   without the long recording, from %d s, 200 s, belongs at %.2f: %+.3f at %.2f (%.3f)"%(a,.7+a/70.56,*score(fast(x,0))))
print("(c) CUT OR PLAIN SUM, shares of the rests in per cent")
def rest(a,b):
    o=[]
    for t in np.arange(a,b-1,3.): x=X[int(t*SR):int((t+1)*SR)]/32768; w=np.lib.stride_tricks.sliding_window_view(x,9); o.append(x[4:-4][(w.max(1)-w.min(1))<.06])
    return np.concatenate(o)
f=lambda z,lo,hi:100*np.mean((z>=lo)&(z<hi))
for i in (9,10,12,13,14,15,29,30):
    A,B=Q[i][0]+3,Q[i][0]+Q[i][1]-1; z=np.r_[rest(A-105,A-5),rest(B+3,B+103)]; y=rest(A,B); m=f(z,-.3,.3); up=np.mean(y>0); print("   play from %6.0f s: alone, between -0.3 and 0.3: %.1f; in the play at 0.65 to 0.80 either side: %.1f; plain sum predicts %.1f, cut sum %.1f"%(Q[i][0],m,f(np.abs(y),.65,.8),m/2,up*f(z,-.3,-.15)+(1-up)*f(z,.15,.3)))
