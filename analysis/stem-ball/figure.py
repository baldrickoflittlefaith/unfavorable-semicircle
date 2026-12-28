"""PYTHON -B analysis/stem-ball/figure.py WORK   -> analysis/stem-ball/stem-ball.png   (after test.py)"""
import sys; import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
W=sys.argv[1]; M=np.load(W+"/model8.npy").mean(1).reshape(8,416,3); X=np.load(W+"/ball8.npy").mean((0,2)).reshape(8,416,3); BG="#0c0c0c"
P=M[0]; ax=P[128:192].mean(0)-P[320:384].mean(0); ax/=np.linalg.norm(ax); e=np.cross(ax,[0,0,1]); e/=np.linalg.norm(e); c=M.mean((0,1)); T=np.c_[e,ax]; cm=plt.get_cmap("viridis")
cols=[("Unit 1",[0]),("Units 2, 3 and 5\n(the same points three times)",[1,2,4]),("Units 4, 6 and 7\n(the same points three times)",[3,5,6]),("Unit 8",[7])]
f,A=plt.subplots(2,4,figsize=(16,9),facecolor=BG,sharex=True,sharey=True)
for j,(n,ks) in enumerate(cols):
    for i,D in enumerate((M,X)):
        a=A[i,j]; q=(D[ks].mean(0)-c)@T; a.set_facecolor(BG); a.plot(*q.T,c="#777777",lw=.45,zorder=1); a.scatter(*q.T,c=np.arange(416),cmap=cm,vmin=-60,vmax=416,s=13,lw=0,zorder=2); a.set_aspect("equal"); a.axis("off")
        if i==0: a.set_title(n,color="#dddddd",fontsize=13)
f.text(.012,.70,"Calculated",color="#dddddd",fontsize=14,rotation=90,va="center"); f.text(.012,.25,"STEM, averaged",color="#dddddd",fontsize=14,rotation=90,va="center"); plt.subplots_adjust(left=.03,right=.99,top=.91,bottom=.01,wspace=.02,hspace=.02); plt.savefig("analysis/stem-ball/stem-ball.png",dpi=95,facecolor=BG)
