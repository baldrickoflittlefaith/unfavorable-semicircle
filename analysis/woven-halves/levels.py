"JALVINSACH: how the points spread along the cube's edges and the diagonal, by half.   nice python -B analysis/woven-halves/levels.py PICS.npz OUTDIR"
import numpy as np, sys, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
J=np.load(sys.argv[1])["JALVINSACH"][4:].astype(int); O=sys.argv[2]; fig=plt.figure(figsize=(13,6.6),facecolor="#111"); B=np.linspace(0,255,11)
for h,n in enumerate(("even","odd")):
    p=J[h::2].reshape(-1,3); p=p[p.max(1)>40]; near=(p<=12)|(p>=243); e=near.sum(1)==2; d=(near.sum(1)<3)&(p.max(1)-p.min(1)<=12)
    f=np.where(~near[e],p[e],0).sum(1); from0=(np.where(near[e],p[e],0).sum(1)<=24); far=f[~from0]; f0=f[from0]
    print("%s rows: edges that start at black %d, the nine others %d; per edge %.0f and %.1f"%(n,len(f0),len(far),len(f0)/3,len(far)/9))
    for q,x in (("from black",f0),("others",far),("diagonal",p[d].mean(1))): print("   %-10s points in ten equal lengths: %s | between 90 and 115: %.2f"%(q,np.histogram(x,B)[0].tolist(),((x>=90)&(x<=115)).mean() if len(x) else 0))
    ax=fig.add_subplot(1,2,h+1,projection="3d",facecolor="#111"); ax.scatter(p[:,0],p[:,2],p[:,1],c=np.clip(p/255*.85+.15,0,1),s=2.2,alpha=.75,linewidths=0); ax.view_init(20,-62); ax.set_box_aspect((1,1,1),zoom=.93)
    ax.set_title("%s rows, %s lit pixels"%(n.capitalize(),format(len(p),",")),color="w")
    for a,l in ((ax.set_xlabel,"red"),(ax.set_ylabel,"blue"),(ax.set_zlabel,"green")): a(l,color="w")
    ax.tick_params(colors="#999",labelsize=7)
    for a in (ax.xaxis,ax.yaxis,ax.zaxis): a.set_pane_color((.12,.12,.12,1))
fig.subplots_adjust(0,.02,1,.93,0); fig.savefig(O+"/fig-jalvinsach-3d.png",dpi=95,facecolor="#111")
