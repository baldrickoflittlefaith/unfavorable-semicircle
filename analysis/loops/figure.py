"""The four clearest loops, drawn from the measured pairs of step 1.  LOOPS=workfolder python -B figure.py loops.png"""
import os,sys,numpy as np,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; W=os.environ["LOOPS"]+"/"; bg="#0c0c0c"; ink="#e8e8e6"; sub="#a3a29c"
S=[("8ca86b74","LA","FOND, left channel: one passage of 258.196 seconds, 6.45 turns",0,258.196,1665,8.192),("34b564a3","LA","PORT: one passage of 715.354 seconds, played six times, with two excerpts before the fifth",0,715.354,4418,8.192),
   ("4ed4891b","MC","LOCUS 2: a loop of 660.133 seconds, in three runs over the first 2 hours 55 minutes",120,780.133,11000,40.96),("c3b6a5e1","MB","JALVINSACH: about an hour of sound, started again after 3,609.5 and 7,264.3 seconds",0,3609.52,8333,8.192)]
plt.rcParams.update({"font.size":11,"font.family":"DejaVu Sans","text.color":ink,"axes.labelcolor":sub,"xtick.color":sub,"ytick.color":sub}); fig,ax=plt.subplots(4,1,figsize=(11,11.5),facecolor=bg)
for a,(k,q,t,lo,hi,end,P) in zip(ax,S):
    R=np.load(W+"r/%s.npz"%k)[q]; b=np.abs(R[R[:,4]==1][:,2]).max(); R=R[(R[:,4]==0)&(np.abs(R[:,2])>=max(.15,1.5*b))&(R[:,3]<=.5)&(R[:,1]>=100)&(R[:,0]>=lo-P)&(R[:,0]<hi)]; a.set_facecolor(bg)
    n=np.arange(lo,hi,P); a.plot(n/60,(n-lo)/60,"o",ms=3.6,color="#8a8983",mec="none",label="first playing"); a.plot((R[:,0]+R[:,1])/60,(R[:,0]-lo)/60,"o",ms=3.6,color="#3987e5",mec="none",label="the same sound again (measured)")
    a.set_title(t,loc="left",fontsize=12,color=ink); a.set_xlim(0,end/60); a.set_ylim(0,(hi-lo)/60*1.04); a.set_ylabel("minutes into\nthe passage"); a.grid(color="#2a2a28",lw=.7); a.set_axisbelow(True); [s.set_visible(False) for s in a.spines.values()]; a.tick_params(length=0)
ax[0].legend(loc="lower right",bbox_to_anchor=(1,1.13),ncol=2,frameon=False,markerscale=1.8,labelcolor=ink); ax[-1].set_xlabel("minutes into the video"); fig.tight_layout(h_pad=1.6); fig.savefig(sys.argv[1],dpi=130,facecolor=bg)
