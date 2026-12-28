# ADDED AFTER check 3: average the passage that comes three times (0, 27.29 and 68.22 s) and show its pitches.
# usage: python3 -I tune.py LOVE.f32 OUT.png > tune.txt      needs scipy, matplotlib
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,song, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from scipy import signal as sg
from scipy.ndimage import median_filter as mf
SR=44100; x=np.fromfile(sys.argv[1],'f4'); b=song.sides(x,True); sr=SR/16; y=sg.resample_poly(b,1,16)
def spec(t0,d):
    i=int(round(t0*sr)); f,t,Z=sg.stft(y[i:i+int(d*sr)],sr,nperseg=768,noverlap=768-64,nfft=8192); P=np.abs(Z)**2+1e-7
    n=12*np.log2(np.maximum(f,1)/440); g=np.arange(-32,14,.25); Q=np.array([P[np.argmin(np.abs(n-a))] for a in g]); return t,g,np.log(Q)
N='A A# B C C# D D# E F F# G G#'.split(); name=lambda a:N[int(round(a))%12]+str(4+(int(round(a))+9)//12)
D=13.6; S=[spec(t,D) for t in (0.,27.29,68.22)]; k=min(s[2].shape[1] for s in S); A=np.stack([s[2][:,:k] for s in S]); t=S[0][0][:k]; g=S[0][1]
ok=np.stack([(a.max(0)>-9) for a in A]); M=(A*ok[:,None]).sum(0)/np.maximum(ok.sum(0),1); R=M-mf(M,(41,1))
fig,ax=plt.subplots(4,1,figsize=(20,24))
for a,q,ti in zip(ax,[*(q-mf(q,(41,1)) for q in A),R],['0.00 s','27.29 s','68.22 s','average of the three']):
    a.pcolormesh(t,g,q,vmin=0,vmax=3.5 if ti[0]!='a' else 2.8); a.set_yticks(range(-32,14,1)); a.set_yticklabels([name(v) for v in range(-32,14)],fontsize=6); a.grid(alpha=.25); a.set_title(ti); a.set_xticks(np.arange(0,D,.8528)); a.set_xlim(0,D)
plt.tight_layout(); plt.savefig(sys.argv[2],dpi=52)
m=(g>=-15)&(g<=2); G=g[m]; H=R[m]; p=G[H.argmax(0)]; q=H.max(0); i=0; dt=t[1]-t[0]
print('strongest line between F#3 and B4 in the average, for each quarter beat (0.2132 s): note, cents off, strength')
for j in range(int(D/.2132)):
    w=(t>=j*.2132)&(t<(j+1)*.2132)
    if w.sum(): h=H[:,w].mean(1); u=G[h.argmax()]; print('%.2f s beat %.2f\t%s %+d\t%.2f'%(j*.2132,j/4,name(u),round(100*(u-round(u))),h.max()))
f,P=sg.welch(y,sr,nperseg=4096); n=12*np.log2(np.maximum(f,1)/440); w=(f>100)&(f<1000); 
off=np.arange(0,100,2); lev=P[w]-mf(P[w],61); lev=np.maximum(lev,0); c=[(lev*np.cos(2*np.pi*(n[w]-o/100))).sum() for o in off]; o=off[int(np.argmax(c))]; print('tuning: %+d cents from A = 440'%(o if o<50 else o-100))
C=np.zeros(12); 
for v,l in zip(n[w]-o/100,lev): C[int(round(v))%12]+=l*(abs(v-round(v))<.3)
print('share of each note name (after that tuning):',' '.join('%s %.2f'%(N[i],C[i]/C.sum()) for i in range(12)))
maj=np.array([6.35,2.23,3.48,2.33,4.38,4.09,2.52,5.19,2.39,3.66,2.29,2.88]); mi=np.array([6.33,2.68,3.52,5.38,2.6,3.53,2.54,4.75,3.98,2.69,3.34,3.17])
r=sorted(((np.corrcoef(np.roll(q,i),C)[0,1],N[i]+s) for i in range(12) for q,s in((maj,' major'),(mi,' minor'))),reverse=True); print('nearest keys:',' '.join('%s %.2f'%(b,a) for a,b in r[:5]))
