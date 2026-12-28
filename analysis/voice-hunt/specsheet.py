"""specsheet.py OUT.png FMAX WAV...: stacked narrow+wide-band spectrograms (dB, each normalised per file)"""
import sys,os,numpy as np,soundfile as sf; import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from scipy.signal import stft
F=sys.argv[3:]; fm=float(sys.argv[2]); fig,ax=plt.subplots(len(F),1,figsize=(17,2.9*len(F)),squeeze=False)
for a,f in zip(ax[:,0],F):
    x,sr=sf.read(f); fr,t,Z=stft(x,sr,nperseg=512,noverlap=512-80,nfft=1024,window="hann"); k=fr<=fm; d=20*np.log10(abs(Z[k])+1e-7); hi=np.percentile(d,99.7)
    a.imshow(d,origin="lower",aspect="auto",extent=(0,len(x)/sr,0,fm),vmin=hi-55,vmax=hi,cmap="magma",interpolation="nearest"); a.set_title(os.path.basename(f),fontsize=9,pad=2); a.tick_params(labelsize=7)
fig.tight_layout(); fig.savefig(sys.argv[1],dpi=70)
