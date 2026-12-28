"""python figure.py HARVESTMAP OUT.png  (WORK, after levels.py and decode_all.py)"""
from vox import *; import sys,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from scipy.signal import resample_poly,butter,sosfiltfilt
BG="#0c0c0c"; INK="#e8e6e1"; MU="#a3a19b"; BL="#3987e5"; OR="#d95926"
plt.rcParams.update({"figure.facecolor":BG,"axes.facecolor":BG,"savefig.facecolor":BG,"text.color":INK,"axes.labelcolor":MU,"xtick.color":MU,"ytick.color":MU,"axes.edgecolor":"#3a3936","font.size":11})
fig,ax=plt.subplots(3,1,figsize=(12,12.5),gridspec_kw={"hspace":.5})
A=ax[0]; t=30865; a=t*5000-1; z=(np.array(P5[a:a+25000],float)-30)/7.5; F=z[2:2+24992].reshape(-1,8); m=(F[:,[0,1,3,4,5,7]]<-1800).all(1)&(abs(F[:,[2,6]]-862)<200).all(1); k=next(i for i in range(1,3000) if m[i:i+3].all()); s=2+8*k; x=np.arange(25)
y=(z[s:s+25]+2048)/40.96; g=(decode(np.tile([15,15,7,15],30))[80:105]+2048)/40.96
A.plot(x,g,color=OR,lw=6,alpha=.75,label="predicted: number 32,767, bytes FF 7F, read as VOX codes"); A.plot(x,y,color=BL,lw=2,marker="o",ms=5,label="measured in HARVEST"); A.set_ylim(-8,108); A.set_yticks([0,71,100],["floor","71%","ceiling"]); A.set_xlabel("Points, 5,000 a second"); A.set_xticks(range(0,25,4)); A.set_title("The lone peak, 5 milliseconds of the slowed layer",loc="left",color=INK); A.legend(frameon=False,loc="upper right",ncol=2)
A=ax[1]; h=np.load("levels.npz")["second_recording"]; n,e=np.histogram(h,np.arange(6,101,.5)); A.fill_between((e[1:]+e[:-1])/2,n,color=BL,lw=0,step="mid"); m=n[4:].max(); A.set_ylim(0,m*1.75); off=-2.2
for i in range(1,8): A.plot([1552*(2*i+1)/8/40.96]*2,[m*1.12,m*1.3],color=OR,lw=2); A.plot([12.5*(i+.5)]*2,[m*1.38,m*1.56],color=MU,lw=2)
A.text(82,m*1.17,"VOX predicts",color=INK); A.text(99.8,m*1.6,"IMA, a similar code, predicts",color=INK,ha="right"); A.set_xlim(6,100); A.set_yticks([]); A.set_xlabel("Height of the point that follows a 32,767, % of the way from floor to ceiling"); A.set_ylabel("How often"); A.set_title("Only certain heights occur: second tone recording",loc="left",color=INK)
A=ax[2]; zc=np.load(sys.argv[1]+"/avg_late.npz"); s=resample_poly(np.nan_to_num(zc["avg"].astype(float)),5,1); so=butter(4,[60,2000],"band",fs=44100,output="sos"); num=np.load("num.npy",mmap_mode="r"); t0=28900; i=t0*625-13528832; q=sosfiltfilt(so,np.array(num[t0*625:t0*625+12000],float).mean(1)); u=sosfiltfilt(so,s[i+1:i+12001]); r=np.corrcoef(q,u)[0,1]; w=slice(4000,4000+1764); T=np.arange(1764)/44.1
A.plot(T,(u/u.std())[w],color=OR,lw=4,alpha=.75,label="the known recording, at normal speed in HARVEST"); A.plot(T,(q/q.std())[w],color=BL,lw=1.6,label="numbers read from the slowed layer"); A.set_yticks([]); A.set_xlim(0,40); A.margins(y=.25); A.set_xlabel("Milliseconds at the original speed"); A.set_title("The numbers against the known recording, 60 to 2,000 Hz (likeness %.2f)"%r,loc="left",color=INK); A.legend(frameon=False,loc="upper right",ncol=2)
for A in ax: A.spines[["top","right","left"]].set_visible(False); A.tick_params(length=0)
fig.savefig(sys.argv[2],dpi=100,bbox_inches="tight"); print("likeness",r)
