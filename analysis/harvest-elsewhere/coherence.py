"""How much of the long recording comes from REDLOC, pitch by pitch. python coherence.py > coherence.txt"""
from redloc import *; from scipy.signal import butter,sosfiltfilt
Q=2.05031; C=1.0342; S=8820; r=dec("one-offs/second-channel/REDLOC-xYmtkMeqjxk.webm"); n=next_fast_len(int(len(r)*Q)); y=resample(np.pad(r,(0,int(n/Q)-len(r)+1)),n); k=int(round(C*S)); y=y[k:]
fr=C*S-k; y=y[:len(x)] if len(y)>=len(x) else np.pad(y,(0,len(x)-len(y))); a=int(3*S); x=x[a:int(547*S)]; y=y[a:int(547*S)]
F=rfft(y); y=irfft(F*np.exp(2j*np.pi*np.fft.rfftfreq(len(y))*fr),len(y))
def coh(u,v,w=S):
    st=np.arange(0,len(u)-w,w//2); h=np.hanning(w); U=rfft(np.lib.stride_tricks.sliding_window_view(u,w)[st]*h,axis=1); V=rfft(np.lib.stride_tricks.sliding_window_view(v,w)[st]*h,axis=1); U/=np.abs(U).mean(1)[:,None]+1e-9; V/=np.abs(V).mean(1)[:,None]+1e-9
    return np.abs((U*V.conj()).sum(0))**2/((np.abs(U)**2).sum(0)*(np.abs(V)**2).sum(0))
B=[20,60,100,130,170,220,300,400,500,580,680,800,900,1000,1200,1500,2000,2400]
def row(nm,c): print("%-46s"%nm+" ".join("%4.0f"%(100*c[a:b].mean()) for a,b in zip(B[:-1],B[1:])))
print("shared part, per cent, by pitch from   "+" ".join("%4d"%b for b in B[:-1])); row("REDLOC slowed",coh(x,y)); row("luck: REDLOC moved by 10 s",coh(x,np.roll(y,10*S))); best=[]
for lo in (0,30,60,100,140,200,300):
    for hi in (0,150,200,300,500,900):
        if hi and hi<=lo: continue
        z=y
        if lo: z=sosfiltfilt(butter(1,lo,"high",fs=S,output="sos"),z)
        if hi: z=sosfiltfilt(butter(1,hi,"low",fs=S,output="sos"),z)
        z=np.sign(z); best.append((coh(x,z)[40:1000].mean(),lo,hi,z))
best.sort(key=lambda t:-t[0]); print("overloaded by us after a gentle low cut and high cut, best of %d: "%len(best)+"; ".join("%d/%d Hz %.1f%%"%(l,h,100*v) for v,l,h,_ in best[:4])); row("the best of them",coh(x,best[0][3])); row("luck: moved by 10 s",coh(x,np.roll(best[0][3],10*S)))
print("plain mean over 40 to 1,000 Hz: as it is %.1f%%, luck %.1f%%"%(100*coh(x,y)[40:1000].mean(),100*coh(x,np.roll(y,10*S))[40:1000].mean()))
