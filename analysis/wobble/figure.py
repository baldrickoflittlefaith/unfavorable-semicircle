"""Figure and three side counts for step 1.  nice PY -I -B analysis/wobble/figure.py W/LOCK.f32 W/control.f32 > analysis/wobble/figure.txt   (control.f32: left by control.py, 5e1085c4 backwards)"""
import sys, csv, collections, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
sys.path[:0]=["analysis/wobble","analysis/lock-right"]; import match as M
g=collections.defaultdict(list)
for r in csv.DictReader(open("analysis/videos.csv")): g[r["audio_md5"][:8]].append(r["number"])
for k in ("f47ccf3f","5a71ba4a","5e1085c4","9fd825ec"): print(k,len(g[k]),"videos, sound identical:"," ".join(g[k]))
D=M.sounds("all")
for a,b in (("f47ccf3f","5a71ba4a"),("5e1085c4","9fd825ec")): x,y=D[a][0],D[b][0]; print(a,"against",b,": lengths",len(x),len(y),"likeness %.6f"%np.corrcoef(x,y)[0,1],"largest difference %.4f"%abs(x-y).max())
x,y=D["f47ccf3f"][0],D["5e1085c4"][0]; n=len(x); print("f47ccf3f against 5e1085c4, from the same start: likeness %.4f"%np.corrcoef(x,y[:n])[0,1])
x=D["5e1085c4"][0]; o=M.grid(x); on=np.flatnonzero(abs(x)>.01); a=o+max(0,on[0]-o)//160*160; f=x[a:a+(on[-1]+1-a)//160*160].reshape(-1,160)
fig,ax=plt.subplots(1,2,figsize=(10,4.2),sharey=True)
for p,path,t in zip(ax,sys.argv[2:0:-1],("Control: the sound planted in LOCK, backward","LOCK as it is")):
    r=M.pattern(path); r[:140]=0; print(t,": changes from block 140 on",int(r.sum()),"most in any",len(f),"blocks",int(np.convolve(r,np.ones(len(f)),"valid").max()),"; the clip has",int(M.changed(f).sum()))
    F=M.Finder(path); rows,_=M.slices(F,f,1); s=p.scatter([z[0]*160/44100 for z in rows],[z[2]*M.P/M.R/60 for z in rows],c=[abs(z[1]) for z in rows],cmap="viridis",vmin=0,vmax=1,s=22)
    p.set_title(t,fontsize=11); p.set_xlabel("place in the video's sound (seconds)"); p.spines[["top","right"]].set_visible(False)
ax[0].set_ylabel("best place in LOCK (minutes)"); fig.colorbar(s,ax=ax,label="likeness (1 = identical)"); fig.savefig("analysis/wobble/places.png",dpi=130,bbox_inches="tight")
