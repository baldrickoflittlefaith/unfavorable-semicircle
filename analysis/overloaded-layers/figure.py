"""python -B figure.py WORK layers.png   (from the project folder; needs separate.py)"""
import sys,numpy as np,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
W=sys.argv[1]+"/"; SR=44100; bg,ink,sub="#0c0c0c","#efefef","#9c9c9c"; CB,CA,CH="#338ced","#e76624","#00a888"
plt.rcParams.update({"font.size":11,"font.family":"DejaVu Sans","text.color":ink,"axes.labelcolor":sub,"xtick.color":sub,"ytick.color":sub})
fig=plt.figure(figsize=(11,13),facecolor=bg); g=fig.add_gridspec(9,1,height_ratios=[1.5,.42,.42,1.5,.42,.42,1.5,.42,1.0],hspace=.75); ax=[fig.add_subplot(g[i]) for i in range(9)]
for a in ax: a.set_facecolor(bg); a.tick_params(length=0); [s.set_visible(False) for s in a.spines.values()]
def wave(a,x,lev,title):
    a.plot(np.arange(len(x))/SR*1000,x,color=ink,lw=1.3); a.set_title(title,loc="left",fontsize=12); a.set_yticks(lev); a.set_yticklabels(["%.2f"%v for v in lev]); a.grid(axis="y",color="#3a3a3a",lw=.8); a.set_xlim(0,len(x)/SR*1000); a.set_ylim(-1.1,1.1)
def part(a,y,c,title,miss=None):
    t=np.arange(len(y))/SR*1000; a.plot(t,np.where(miss,np.nan,y) if miss is not None else y,color=c,lw=2); a.set_title(title,loc="left",fontsize=11,pad=4); a.set_ylim(-1.5,1.5); a.set_yticks([-1,1],["down","up"]); a.set_xlim(0,len(y)/SR*1000)
z=np.load(W+"RAPID_end.npy"); i=int(.262*SR); n=int(.08*SR); z=z[:,i:i+n]; wave(ax[0],z[0],[-.94,0,.94],"RAPID from 0:51.41: three heights"); part(ax[1],z[1],CH,"The handshake, from the copy in ZUFCHO"); part(ax[2],z[3],CA,"The second sound, worked out by this project")
z=np.load(W+"FOLD_start.npy"); i=int(.225*SR); z=z[:,i:i+n]; wave(ax[3],z[0],[-.95,-.57,-.19],"FOLD from 0:00.26: three heights"); ax[3].set_ylim(-1.1,.05); part(ax[4],z[1],CH,"The handshake, from the copy in ZUFCHO"); part(ax[5],z[2],CB,"The buzz, worked out by this project. It cannot be read where the line is missing",z[2]==0)
X=np.memmap(W+"harvest.s16","i2","r"); x=X[7300*SR:7300*SR+int(.02*SR)]/32768; wave(ax[6],x,[-.95,-.48,.48,.95],"HARVEST from 2:01:40: four heights"); s=np.where(np.abs(x)<.3,np.nan,np.sign(x)); part(ax[7],s,CA,"The long recording: the side of the wave. The slowest layer stands with it at 0.95 and against it at 0.48")
D=np.memmap(W+"dual0_0.s16","i2","r"); x=D[60*SR:60*SR+n]/32768; wave(ax[8],x,[-.4,0],"DUAL from 1:00: no fixed heights"); ax[8].set_ylim(-.5,.15)
for a in ax[:8]: 
    if a not in (ax[2],ax[5],ax[7]): a.set_xticklabels([])
for a in (ax[2],ax[5],ax[7],ax[8]): a.set_xlabel("thousandths of a second")
fig.savefig(sys.argv[2],dpi=110,facecolor=bg,bbox_inches="tight")
