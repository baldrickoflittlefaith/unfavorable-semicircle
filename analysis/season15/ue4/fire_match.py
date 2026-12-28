# 0ab8597b against a genuine Blueprint_Effect_Fire.uasset (8332 bytes, StarterContent, file version 397).
# Undoes the 5000 Hz stereo 8-bit -> 44100 Hz resampling, then compares every 1000-byte window. usage: fire_match.py noise.pkl file.uasset
import sys,pickle,numpy as np
d=pickle.load(open(sys.argv[1],'rb'));x=[v for m,v in d.items() if m.startswith('0ab8597b')][0]['a'].astype('f8')[:42000]*128
b=np.fromfile(sys.argv[2],'u1').astype('f8')-128
X=np.fft.rfft(x,axis=0);X[np.fft.rfftfreq(len(x),1/44100)>=2500]=0;x=np.fft.irfft(X,len(x),axis=0);K=24
def samp(ph,r=8.82):
    t=np.arange(ph,38130,r);i=np.floor(t).astype(int);y=0
    for j in range(-K,K+1):
        u=t-(i+j);y=y+(np.sinc(u)*np.cos(np.pi*u/(2*K+2))**2)[:,None]*x[i+j]
    return y.reshape(-1)
best=max((np.corrcoef(samp(ph)[:8000],b[o:o+8000])[0,1],ph,o) for ph in np.arange(1600,1609,.25) for o in range(40,56))
print('best r %.4f, start sample %.2f, clip byte 0 = file byte %d, file size %d'%(*best,len(b)))
y=samp(best[1]);o=best[2];n=min(len(y),len(b)-o);y=y[:n];z=b[o:o+n]
g=np.polyfit(y,z,1);e=y*g[0]+g[1]-z;print('bytes compared',n,'error sd %.1f of 255, median abs error %.1f'%(e.std(),np.median(abs(e))))
print('r per 1000 bytes',[round(np.corrcoef(y[i:i+1000],z[i:i+1000])[0,1],3) for i in range(0,n-500,1000)])
nul=[abs(np.corrcoef(y[:n-200],np.roll(z,s)[:n-200])[0,1]) for s in range(100,n-100,37)];print('other alignments of the same file: max r %.3f'%max(nul))
