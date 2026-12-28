"""PYTHON -B figure.py WORK OLDWORK DATA -> dual-solid.png. Swing is read from corners-d.txt, counts from the lists."""
from work import *; from score import load; import re, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from matplotlib.colors import LinearSegmentedColormap
W,O,data=sys.argv[1:4]; BG="#0c0c0c"; plt.rcParams.update({"font.family":"DejaVu Sans","text.color":"#e8e8e8","axes.labelcolor":"#c8c8c8","xtick.color":"#b0b0b0","ytick.color":"#b0b0b0","axes.edgecolor":"#444444","font.size":19})
u=unit(tris(data)).mean(1); L=[("DUAL, as sent",u)]
for t,k in (("Un-Subdivide, 2 rounds\n(calculated)","unsub=2"),("Collapse\n(calculated)","collapse=197120")): v,T,_=load(f"{O}/Dk@smooth-8+{k}.npz"); L.append((t,v[T].mean(1)))
f=plt.figure(figsize=(15,12.4),facecolor=BG); g=f.add_gridspec(2,6,height_ratios=[1.25,1],left=.03,right=.98,top=.9,bottom=.08,hspace=.42,wspace=.12); cm=LinearSegmentedColormap.from_list("b",[BG,"#184f95","#3987e5","#cde2fb"])
for k,(t,x) in enumerate(L):
    a=f.add_subplot(g[0,2*k:2*k+2]); h=np.histogram2d(x[:,0],x[:,1],125,((.03,.97),(.03,.97)))[0]; i=a.imshow(h.T,origin="upper",cmap=cm,vmin=0,vmax=60,interpolation="nearest"); a.set_title(t if k else t+"\n",fontsize=21); a.axis("off")
q=f.add_axes([.38,.475,.24,.013]); c=f.colorbar(i,cax=q,orientation="horizontal",extend="max"); c.set_ticks([0,20,40,60]); q.tick_params(labelsize=16); q.set_title("triangles in a cell of 1.9 × 1.9 levels",fontsize=16)
a=f.add_subplot(g[1,1:3]); a.set_facecolor(BG); N=[]
for t,k in (("Remesh alone",""),("Un-Subdivide, 1","+unsub=1"),("Un-Subdivide, 2","+unsub=2"),("Un-Subdivide, 3","+unsub=3")): v,T,_=load(f"{O}/Dk@smooth-8{k}.npz"); N.append((t,len(T)))
y=np.arange(len(N))[::-1]; a.barh(y,[n for _,n in N],.55,color=["#d95926" if t=="Un-Subdivide, 2" else "#6b6b6b" for t,_ in N]); a.set_yticks(y,[t for t,_ in N]); a.axvline(197120,color="#3987e5",lw=2); a.text(202000,3.42,"DUAL: 197,120",fontsize=17,va="bottom"); [a.text(max(n,197120)+6000,b,f"{n:,}",va="center",fontsize=17) for b,(_,n) in zip(y,N)]; a.set_xlim(0,425000); a.set_ylim(-.5,3.9); a.set_xticks([]); a.set_title("Number of triangles",fontsize=21); [a.spines[s].set_visible(False) for s in ("top","right","bottom")]
a=f.add_subplot(g[1,4:]); a.set_facecolor(BG); tx=open(os.path.join(H,"corners-d.txt")).read(); num=lambda s:np.array(s.split(),float); S={"DUAL":num(re.search(r"DATA.*?swing \[(.*?)\]",tx).group(1))}
for t,k in (("Un-Subdivide, 2","unsub=2 "),("Collapse","collapse=197120")): S[t]=num(re.search(re.escape(k)+r".*?swing \[(.*?)\]",tx).group(1))
a.axhline(0,color="#444444",lw=1); n=np.arange(1,7)
for (t,s),col,m in zip(S.items(),("#3987e5","#d95926","#199e70"),("o","s","^")): a.plot(n,s,color=col,lw=2,marker=m,ms=9,label=t,markeredgecolor=BG,markeredgewidth=1.5)
a.set_xticks(n); a.set_yticks([-.2,0,.2]); a.set_xlabel("triangles further on in the list"); a.set_title("Pairs: swing after the video",fontsize=21); a.legend(frameon=False,fontsize=16,loc="upper right"); [a.spines[s].set_visible(False) for s in ("top","right")]
f.savefig(os.path.join(H,"dual-solid.png"),dpi=100,facecolor=BG); print("DUAL",len(u),N)
