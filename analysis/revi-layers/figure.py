"""python -B figure.py WORK OUT.png"""
import sys,numpy as np,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
W=sys.argv[1]+"/"; SR=44100; a,L,R=np.fromfile(W+"aligned.f32","f4").reshape(3,-1); bg,ink,sub="#0c0c0c","#efefef","#9c9c9c"; CB,CA="#338ced","#e76624"
plt.rcParams.update({"font.size":11,"font.family":"DejaVu Sans","text.color":ink,"axes.labelcolor":sub,"xtick.color":sub,"ytick.color":sub})
f,ax=plt.subplots(5,1,figsize=(11,12),facecolor=bg,gridspec_kw={"height_ratios":[1.3,1,1,1.3,1.3],"hspace":.55}); i=int(20.7*SR); n=int(.04*SR); t=np.arange(n)/SR*1000
for x,v,c,h,k in ((ax[0],a,ink,"The one-channel file from Twitter, from 0:20.7: three heights",[-1,0,1]),(ax[1],L,CB,"Left channel of the stereo copy: up or down",[-1,1]),(ax[2],R,CA,"Right channel of the stereo copy: up or down",[-1,1])):
    x.plot(t,v[i:i+n],color=c,lw=1.6); x.set_title(h,loc="left",fontsize=12); x.set_yticks(k); x.set_ylim(-1.45,1.45); x.set_xlim(0,40); x.grid(axis="y",color="#3a3a3a",lw=.8)
ax[2].set_xlabel("thousandths of a second")
for x,v,h in ((ax[3],L,"Left channel, whole sound: tones by pitch"),(ax[4],R,"Right channel: other wave, the same tones at the same moments")):
    x.specgram(v,NFFT=4096,Fs=SR,noverlap=3000,vmin=-85,vmax=-25,cmap="magma"); x.set_ylim(60,1100); x.set_title(h,loc="left",fontsize=12); x.set_ylabel("Hz"); x.set_xlim(0,40.9)
ax[4].set_xlabel("seconds")
for x in ax: x.set_facecolor(bg); x.tick_params(length=0); [s.set_visible(False) for s in x.spines.values()]
f.savefig(sys.argv[2],dpi=110,facecolor=bg,bbox_inches="tight")
