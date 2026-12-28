"""The picture: LOCK's cube, ball and star, one pixel a buzz, turned back to file order, beside Doom 3's own files.
  python3 -B analysis/lock-icons/figure.py LOCK.f32 DOOM3FOLDER DOOM3.exe SCRATCHFOLDER"""
import sys; sys.path.insert(0,"analysis/lock-icons")
from bytesearch import *
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
x=load(sys.argv[1]); D=sys.argv[2]; exe=open(sys.argv[3],"rb").read(); PER=32.69783; T0=2.6408      # start and pace as measured in extras.txt
rev=np.frombuffer(exe,np.uint8)[::-1].astype(float)
def fitted(t,secs,LL=24,save=False):
    """filter that turns the program's bytes into LOCK's sound near time t; also how much it explains"""
    k=int((t-T0)*R/PER); n=int(secs*R/PER); y=slots(x,T0*R+k*PER,n,PER); u=up(rev[k:k+n]-rev[k:k+n].mean()); A=np.stack([np.roll(u,j) for j in range(-LL,LL+1)],1); G=A.T@A
    return np.linalg.solve(G+np.eye(len(G))*1e-5*np.trace(G)/len(G),A.T@(y-y.mean())),A,y-y.mean()
w=fitted(1220,60)[0]; q,A,y=fitted(1340,20); print("filter learned at 1220 to 1280 s explains",round(float(1-(y-A@w).var()/y.var()),3),"of the sound at 1340 to 1360 s"); print("filter x10000:",np.round(w*1e4,1))
for t in (385,430,460,520): q,A,y=fitted(t,6); print(t,"s: that filter explains",round(float(1-(y-A@w).var()/y.var()),3),"; best shift in half bytes",max(range(-8,9),key=lambda j:np.corrcoef(np.roll(A@w,j),y)[0,1]))
def rows(p,H,W,c):
    """decoded colours of a W x H picture whose bytes start at p in the program; the filter is star_filter's, learned on one star"""
    P=(W*c+3)//4*4; n=H*P; from decode import picture
    st=T0*R+(len(exe)-p-n)*PER; pad=P-W*c; v,e=picture(x,w,st,H,W,c,PER,.1,3); return v[:,::-1],e
def parts_at(): 
    b=dict(parts(D+"/ccrgb.bmp")); c=dict(parts(D+"/cchsb.bmp")); s=dict(parts(D+"/doom.ico"))
    return exe.find(b["ccrgb.bmp"])+40,exe.find(c["cchsb.bmp"])+40,exe.find(s["doom.ico 48x48 32-bit"])+40
pc,pb,ps=parts_at(); true=[Image.open(D+"/ccrgb.bmp").convert("RGB"),Image.open(D+"/cchsb.bmp").convert("RGB")]; ic=Image.open(D+"/doom.ico"); ic.size=(48,48); true.append(ic.convert("RGB"))
# in time the bytes of a pixel run alpha, red, green, blue (or red, green, blue); mirrored back here
out=[rows(pc,190,190,3),rows(pb,201,202,3),rows(ps,48,48,4)]
fig,ax=plt.subplots(2,3,figsize=(9,6.6),dpi=130,facecolor="white")
for i,((v,e),t,n) in enumerate(zip(out,true,("Cube","Ball","Star"))):
    v=v[...,-3:]; T=np.asarray(t).astype(float); fit=[np.corrcoef(v[...,c].ravel(),T[...,c].ravel())[0,1] for c in range(3)]; print(n,"likeness of the decoded red, green, blue to the file:",np.round(fit,3),"; to the next colour along:",np.round([np.corrcoef(v[...,c].ravel(),T[...,(c+1)%3].ravel())[0,1] for c in range(3)],3))
    lo,hi=np.percentile(v,[1,99]); ax[0,i].imshow(((v-lo)/(hi-lo)).clip(0,1),interpolation="nearest"); ax[1,i].imshow(T.astype(np.uint8),interpolation="nearest")
    ax[0,i].set_title(f"{n}, from LOCK's sound",loc="left",fontsize=10); ax[1,i].set_title(("ccrgb.bmp","cchsb.bmp","doom.ico")[i]+", from Doom 3",loc="left",fontsize=10)
for a in ax.flat: a.set_xticks([]); a.set_yticks([])
fig.tight_layout(); fig.savefig("analysis/lock-icons/lock-and-doom3.png")
