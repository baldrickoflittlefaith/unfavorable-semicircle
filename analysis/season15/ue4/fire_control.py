# The same test against other genuine .uasset files: how well does an unrelated file fit?  usage: fire_control.py noise.pkl FILES...
import sys,pickle,numpy as np
x=[v for m,v in pickle.load(open(sys.argv[1],'rb')).items() if m.startswith('0ab8597b')][0]['a'].astype('f8')[:42000]
X=np.fft.rfft(x,axis=0);X[np.fft.rfftfreq(len(x),1/44100)>=2500]=0;x=np.fft.irfft(X,len(x),axis=0)
t=np.arange(1604,38130,8.82); y=np.stack([np.interp(t,np.arange(len(x)),x[:,c]) for c in (0,1)],1).reshape(-1)
out=[]
for f in sys.argv[2:]:
    b=np.fromfile(f,'u1').astype('f8')-128
    if not 5000<len(b)<60000: continue
    n=min(len(y),len(b)-64); out.append((max(np.corrcoef(y[:n],b[o:o+n])[0,1] for o in range(0,64)),f[-60:],len(b)))
out.sort(reverse=True); print(len(out),"files; best five:"); [print("  %.3f %s %d"%o) for o in out[:5]]
