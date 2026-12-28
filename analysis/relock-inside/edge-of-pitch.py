import sys,numpy as np; from scipy.signal import welch
y=np.fromfile(sys.argv[1]+"/restored.f32","<f4").reshape(-1,2); SR=44100
for c in (0,1):
  for a,b in ((70,165),(280,320),(440,490),(820,870),(930,990)):
    f,s=welch(y[a*SR:b*SR,c],SR,nperseg=4096); s=10*np.log10(s); m=(f>400)&(f<1100); p=np.polyfit(f[m],s[m],1); d=s-np.polyval(p,f); g=lambda t:float(f[(f>1100)&(d<-t)][0]); print(c,a,b,"slope per kHz %.1f"%(p[0]*1000),"3 dB",g(3),"10 dB",g(10),"floor at 2000",round(float(d[np.searchsorted(f,2000)]),1))
