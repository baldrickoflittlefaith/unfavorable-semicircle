"""python -B figure.py WORK parts.png"""
import sys,numpy as np,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from scipy.signal import stft; from matplotlib.colors import LinearSegmentedColormap
W=sys.argv[1]+"/"; F=933.5705401; bg="#0c0c0c"; ink="#efefef"; sub="#9c9c9c"; CB,CA,CH="#338ced","#e76624","#00a888"
X=np.memmap(W+"j.s16","i2","r"); A=np.load(W+"A.npy").astype("f4"); B=np.load(W+"B.npy").astype("f4"); PH=.3922
plt.rcParams.update({"font.size":11,"font.family":"DejaVu Sans","text.color":ink,"axes.labelcolor":sub,"xtick.color":sub,"ytick.color":sub})
fig=plt.figure(figsize=(11,12.6),facecolor=bg); g=fig.add_gridspec(6,1,height_ratios=[1.15,1.15,.55,.55,1.9,1.9],hspace=.62); ax=[fig.add_subplot(g[i]) for i in range(6)]
for a in ax: a.set_facecolor(bg); a.tick_params(length=0); [s.set_visible(False) for s in a.spines.values()]
# 1 plan
a=ax[0]; a.set_title("What plays when",loc="left",fontsize=12,color=ink)
for p,q in ((23,7776951),): a.barh(0,(q-p)/F/60,left=p/F/60,height=.55,color=CB)
for i,(p,q) in enumerate(((84270,3293715),(3454011,6663459),(6865974,7599723))): a.barh(1,(q-p)/F/60,left=p/F/60,height=.55,color=CA); a.text((p+q)/2/F/60,1,("first playing","second playing","third")[i],ha="center",va="center",color="#0c0c0c",fontsize=10)
for p,q in ((930,23789),(7748959,7772512)): a.barh(2,max((q-p)/F/60,.6),left=p/F/60,height=.55,color=CH)
a.set_yticks([0,1,2],["Sound B","Sound A","Handshake"]); a.set_xlim(0,139.5); a.set_xlabel("minutes into the video"); a.grid(axis="x",color="#262626",lw=.7); a.set_axisbelow(True)
# 2-4 the same 0.15 s
t0=600.0; d=.15; s=int(t0*44100); n=int(d*44100); t=np.arange(n)/44.1; k0=int(np.ceil(t0*F-PH)); k=np.arange(k0,k0+int(d*F)); tk=((k+PH)/F-t0)*1000
ax[1].plot(t,X[s:s+n]/32768,color=ink,lw=1.6); ax[1].set_yticks([-1,0,1]); ax[1].set_ylim(-1.15,1.15); ax[1].set_title("The wave in the video, 0.15 seconds from 10:00: three heights",loc="left",fontsize=12,color=ink); ax[1].grid(axis="y",color="#262626",lw=.7)
for a,x,c,nm in ((ax[2],A,CA,"Sound A"),(ax[3],B,CB,"Sound B")): a.step(tk,x[k],where="mid",color=c,lw=2); a.set_ylim(-1.5,1.5); a.set_yticks([-1,1]); a.set_title(nm+", worked out by this project",loc="left",fontsize=12,color=ink)
for a in ax[1:4]: a.set_xlim(0,150)
ax[3].set_xlabel("thousandths of a second")
cm=LinearSegmentedColormap.from_list("b",["#0c0c0c","#16385f","#338ced","#e8f2fd"])
for a,x,nm,fm in ((ax[4],A[84270:3293715],"Sound A at its unslowed speed, 67 seconds",3500),(ax[5],B[:7776952],"Sound B at its unslowed speed, 162 seconds",3500)):
    f,tt,Z=stft(x,48000,nperseg=8192,noverlap=4096); S=20*np.log10(np.abs(Z)+1e-5); kk=f<=fm; a.pcolormesh(tt,f[kk],S[kk],vmin=np.percentile(S[kk],35),vmax=np.percentile(S[kk],99.7),cmap=cm,rasterized=True); a.set_title(nm,loc="left",fontsize=12,color=ink); a.set_ylabel("pitch, Hz")
ax[4].set_xlabel("seconds"); ax[5].set_xlabel("seconds"); fig.savefig(sys.argv[2],dpi=110,facecolor=bg,bbox_inches="tight")
