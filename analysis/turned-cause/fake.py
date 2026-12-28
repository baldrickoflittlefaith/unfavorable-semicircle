"""1g again, with the project's own imitation as control, and the drawing   -> fake.txt, lost-pixels.png"""
import sys; sys.path[:0]=["analysis/turned-cause"]
from lib import *
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from matplotlib.colors import LinearSegmentedColormap as CM
V=video("lock"); gone=~np.isfinite(V[...,0]); C=copy2022(); im=Image.open("analysis/forgery-test/OUR-FAKE-lock-better-not-original.png").convert("RGB"); print("imitation, size",im.size); A_=np.asarray(im).astype(float); cut=max(range(65),key=lambda t:np.nan_to_num(cor(A_[t:t+750][1::3,1::3],V))); F=A_[cut:cut+750][1::3,1::3]; print("rows of label left out above",cut)
print("imitation against the video %.4f, against the posted copy on lost pixels %.3f"%(cor(F,V),cor(F[gone],C[gone])))
def moves(a,part):
    z=less(a[...,0]-a[...,1]); q=np.rot90(z); g=np.rot90(gone); M=np.zeros((61,61))
    for i in range(-30,31):
        for j in range(-30,31): w=np.roll(q,(i,j),(0,1)); M[i+30,j+30]=cor(z,w,(gone|np.roll(g,(i,j),(0,1))) if part else None)
    return M,z,q
O=[]
for nm,a,part in(("LOCK's video, 49,342 pixels",V,0),("Copy posted in 2022,\npairs with a pixel the video lacks",C,1),("This project's imitation, same pairs",F,1)):
    M,z,q=moves(a,part); k=(gone|np.rot90(gone)) if part else None; at=M[30,30]; o=M.copy(); o[30,30]=-1; print(nm.replace("\n"," "),"| red minus green",show(z,q,k),"highest of 3,720 other moves %.3f, times %.2f"%(o.max(),at/o.max())); zz=less(a[...,1]-a[...,2]); print("     green minus blue",show(zz,np.rot90(zz),k)); O.append((nm,M))
cm=CM.from_list("d",["#184f95","#efefef","#c0302f"]); f,ax=plt.subplots(1,3,figsize=(11,4.3),constrained_layout=True,facecolor="#ffffff")
for x_,(nm,M) in zip(ax,O):
    h=x_.imshow(M[15:46,15:46],cmap=cm,vmin=-.11,vmax=.11,extent=(-15.5,15.5,15.5,-15.5)); x_.set_title(nm,fontsize=10,color="#222"); x_.set_xlabel("moved sideways, pixels",fontsize=9); x_.set_xticks([-15,0,15]); x_.set_yticks([-15,0,15]); x_.annotate("%.3f"%M[30,30],(0,0),(5,-6),fontsize=10,color="#222",arrowprops=dict(arrowstyle="-",color="#222",lw=.8)); [s.set_visible(False) for s in x_.spines.values()]
ax[0].set_ylabel("moved down, pixels",fontsize=9); b=f.colorbar(h,ax=ax,shrink=.8); b.set_label("likeness with the quarter turn",fontsize=9); b.outline.set_visible(False); f.savefig("analysis/turned-cause/lost-pixels.png",dpi=110)
