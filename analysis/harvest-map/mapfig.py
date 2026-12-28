"""Figure and table of the map. python mapfig.py layers.json map.png > table.txt"""
import sys,json,numpy as np,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
G=json.load(open(sys.argv[1])); L=sorted(G[0]); E=sorted(G[2]); T=sorted([[a,b,p+58.49] for a,b,p in G[1]]+G[3]); hm=lambda t:"%d:%02d:%02d"%(t//3600,t%3600//60,t%60)
fig,ax=plt.subplots(figsize=(13,6.2)); col=dict(long="#2a78d6",early="#eb6834",late="#1baf7a"); nm=dict(long="The long recording (549 s)",early="First tone recording (175 s, holds the 29-second passage)",late="Second tone recording (175 s, holds the 67-second piece)")
for h in range(10): ax.add_patch(plt.Rectangle((0,h-.36),min(60,(33854-3600*h)/60),.72,color="#eeeeec",zorder=0))
ax.text(24.8,9,"silent from 9:24:14",va="center",fontsize=9.5,color="#555555")
for k,pl,o in (("long",L,-.36),("early",E,-.12),("late",T,.12)):
    m=[]
    for a,b,p in pl:
        if m and a<=m[-1][1]+1: m[-1][1]=max(b,m[-1][1])
        else: m.append([a,b])
    for i,(a,b) in enumerate(m):
        while a<b: h=int(a//3600); e=min(b,3600*(h+1)); ax.add_patch(plt.Rectangle(((a-3600*h)/60,h+o),max(.25,(e-a)/60),.24,color=col[k],label=nm[k] if i==0 and k not in ax.get_legend_handles_labels()[1] else None)); a=e
hs,ls=ax.get_legend_handles_labels(); s={}; [s.setdefault(l,h) for h,l in zip(hs,ls)]; ax.legend(s.values(),s.keys(),loc="upper center",bbox_to_anchor=(.5,-.09),ncol=3,frameon=False,fontsize=9.5)
ax.set_xlim(0,60); ax.set_ylim(9.5,-.5); ax.set_yticks(range(10)); ax.set_yticklabels(["Hour %d"%(h+1) for h in range(10)]); ax.set_xlabel("Minutes into the hour"); ax.tick_params(length=0); [ax.spines[k].set_visible(False) for k in ax.spines]; ax.set_title("Where HARVEST's soundtrack plays the same three recordings",loc="left",fontsize=13); fig.tight_layout(); fig.savefig(sys.argv[2],dpi=100)
for k,pl in (("LONG",L),("EARLY",E),("LATE",T)):
    c=np.zeros(70000,bool); [c.__setitem__(slice(int(a*2),int(b*2)),True) for a,b,_ in pl]; print("%s: %d plays, %.0f s of HARVEST"%(k,len(pl),c.sum()/2))
    for a,b,p in pl: print("  %8s to %8s  %5.0f s  = %5.1f to %5.1f of the recording"%(hm(a),hm(b),b-a,p,p+b-a))
c=np.zeros(70000,bool); [c.__setitem__(slice(int(a*2),int(b*2)),True) for pl in (L,E,T) for a,b,_ in pl]; print("together %.0f s"%(c.sum()/2))
c2=np.zeros(70000,int)
for pl in (L,E,T):
    z=np.zeros(70000,bool); [z.__setitem__(slice(int(a*2),int(b*2)),True) for a,b,_ in pl]; c2+=z
print("two at once: %.0f s"%((c2>1).sum()/2))
