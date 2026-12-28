"""Extra: the other repeated piece, 166 to 234 s after the section's start, in copies 1 2 4 6. Same finder, main tones under 600 Hz. python second.py HARVEST_8k_mono.s16 OUT.png > second.txt"""
import sys,numpy as np,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from scipy.signal import resample_poly; import lib; from lib import *
X=np.memmap(sys.argv[1],np.int16,"r"); T=[614.20688,3392.607,7925.59584,15257.48505]; S=np.array([resample_poly(np.asarray(X[int(round((t+165)*8000)):int(round((t+165)*8000))+71*8000],float),441,400) for t in T]); print(S.shape,"rms",S.std(1).round(0))
def tr(x): t,f,P=stft(x,650); return t+165,f,P,tracks(P,f,t+165,20,600)
t,f,P,al=tr(S.mean(0)); hb=tr(S[[1]].mean(0))[3]; hc=tr(S[[2]].mean(0))[3]
for m in al: print("  %6.1f to %6.1f s  %6.1f Hz  %4.1f dB  in copy 2: %s, in copy 4: %s"%(m[0],m[1],m[2],m[3],*(any(abs(1200*np.log2(n[2]/m[2]))<=50 and min(m[1],n[1])-max(m[0],n[0])>.5*(m[1]-m[0]) for n in h) for h in (hb,hc))))
L=10*np.log10(P+1); k=f<600; plt.figure(figsize=(18,7)); plt.imshow(L[k],origin="lower",aspect="auto",extent=(t[0],t[-1],0,600),vmin=np.percentile(L[k],30),vmax=np.percentile(L[k],99.8),cmap="gray_r"); plt.tight_layout(); plt.savefig(sys.argv[2],dpi=60)
