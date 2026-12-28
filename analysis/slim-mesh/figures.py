"""Figures, the model for the viewer.  nice PYTHON -B analysis/slim-mesh/figures.py SCRATCH   (project folder)"""
import sys,os; o=sys.argv[1]; sys.path[:0]=["analysis/shorter-pages","tools","analysis/slim-mesh"]
import numpy as np; import kit; from kit import *; import model
from PIL import Image,ImageDraw
D="analysis/slim-mesh/"; 
for f in ("surface.png","tint.png","slim-surface.model.json"): assert not os.path.exists(D+f),f
kit.O=D; V=np.loadtxt(D+"corners.csv",delimiter=",",skiprows=1,dtype=float)[:,1:]; Q=np.loadtxt(D+"squares.csv",delimiter=",",skiprows=1,dtype=int)[:,1:]
# smoothed by this project: each corner moved half way to the mean of its neighbours, six times
E=np.unique(np.sort(np.r_[Q[:,[0,1]],Q[:,[1,2]],Q[:,[2,3]],Q[:,[3,0]]],1),axis=0); n=np.bincount(E.ravel(),minlength=len(V)); W=V.copy()
for _ in range(6): s=np.zeros_like(W); np.add.at(s,E[:,0],W[E[:,1]]); np.add.at(s,E[:,1],W[E[:,0]]); W=(W+s/n[:,None])/2
def draw(im,P,box,az,el):
    a,e=np.radians(az),np.radians(el); R=np.array([[np.cos(a),np.sin(a),0],[-np.sin(a)*np.sin(e),np.cos(a)*np.sin(e),np.cos(e)],[np.sin(a)*np.cos(e),-np.cos(a)*np.cos(e),np.sin(e)]]); p=(P-(P.max(0)+P.min(0))/2)@R.T; k=2; x0,y0,w=box; t=Image.new("RGB",(w*k,w*k),"#0c0c0c"); d=ImageDraw.Draw(t); f=p[Q]; nr=np.cross(f[:,2]-f[:,0],f[:,3]-f[:,1]); nr/=np.linalg.norm(nr,axis=1)[:,None]+1e-9; nr*=np.sign(nr[:,2:]); L=np.array([.35,.5,.79]); sh=.22+.78*np.clip(nr@L,0,1); s=w*k/34
    for i in np.argsort(f[:,:,2].mean(1)): c=int(235*sh[i]); d.polygon([(w*k/2+x*s,w*k/2-y*s) for x,y in f[i][:,:2]],fill=(c,int(c*.97),int(c*.9)))
    im.paste(t.resize((w,w),Image.LANCZOS),(x0,y0))
im,d=sheet(1010)
for j,(az,el) in enumerate(((30,20),(120,20),(210,20))):
    draw(im,V,(8+j*330,50,324),az,el); draw(im,W,(8+j*330,500,324),az,el)
words(d,30,42,"As calculated: 4,710 squares",n=36); words(d,30,482,"Steps smoothed by this project",n=36)
for j,t in enumerate(("from one side","turned 90 degrees","turned 180")): words(d,170+j*330,870,t,DIM,34,"ms")
words(d,30,960,"Up is the third direction of the grid",DIM,34); save(im,"surface.png")
# the tint through one wave
e=np.load(o+"/err.npy"); t=np.where(~np.isnan(e))[0]; b=((t%342.48)/342.48*48).astype(int); y=np.array([np.expm1(np.median(e[t][b==i])) for i in range(48)]); im,d=sheet(560); X=lambda i:120+i/48*850; Y=lambda v:440-v/14*340
for v in (0,5,10): d.line([120,Y(v),970,Y(v)],fill="#3a3a38",width=2); words(d,104,Y(v)+12,str(v),DIM,34,"rs")
for i in range(47): d.line([X(i+.5),Y(y[i]),X(i+1.5),Y(y[i+1])],fill=ORANGE,width=5)
words(d,30,50,"Difference between uses of one corner, in levels",n=36); words(d,X(9),Y(8),"tint off",n=36,a="ms") if 0 else words(d,int(X(9)),int(Y(8)),"tint off",INK,36,"ms"); words(d,int(X(33)),int(Y(8.5)),"tint on",INK,36,"ms")
for s in (0,3,6,9): x=int(X(s*30/342.48*48)); words(d,x,490,f"{s} s",DIM,34,"ms")
words(d,545,540,"time within one wave of 11.4 seconds",DIM,34,"ms"); save(im,"tint.png")
sc=lambda P:(P-V.min(0)+1)*255/30
model.save(D+"slim-surface.model.json","SLIM, the surface calculated from its connections",[model.faces("Squares as calculated",sc(V),Q,"#ff8a3d"),model.faces("Steps smoothed by this project",sc(W),Q,"#5aa9ff",hidden=True)])
np.savetxt(D+"corners-smoothed.csv",np.c_[np.arange(len(W)),W],fmt=["%d"]+["%.3f"]*3,delimiter=",",header="corner,x,y,z",comments="")
