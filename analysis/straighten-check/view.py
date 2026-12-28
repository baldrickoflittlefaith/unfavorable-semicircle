"""view.py : season 17 to look at: older layout (cut at column 80), the new one, and the new one with its measured creep taken out. Missing places filled from their nearest neighbours (invented), ordinary and inverted.
Creep: for the rows of each third, the sideways step a row that makes pixels 5 and 10 rows apart most alike."""
import csv,sys,numpy as np
from PIL import Image,ImageDraw,ImageFont
sys.path.insert(0,"analysis/straighten"); from st import season
W=101; R=[r for r in csv.DictReader(open("analysis/straighten/season-17.csv")) if r["youtube_id"]]
row=np.array([int(r["row"]) for r in R]); col=np.array([int(r["column"]) for r in R]); c=np.array([[int(r["colour"][i:i+2],16) for i in (0,2,4)] for r in R],float); H=row.max()+1; A=np.full((H,W,3),np.nan); A[row,col]=c
def creep(A,a,b):
    best=[]
    for t in np.arange(-1.5,1.55,.1):
        e=[]
        for d in (5,10):
            for r in range(max(a,d),b): e.append(np.nanmean(np.abs(A[r]-np.roll(A[r-d],int(round(t*d)),0)).sum(1)))       # content of the row above moves right by t*d
        best.append((np.nanmean(e),round(t,1)))
    return min(best)
for a,b in ((0,27),(27,48),(48,H),(0,H)): print(f"rows {a} to {b-1}: creep {creep(A,a,b)[1]:+.1f} columns a row, difference {creep(A,a,b)[0]:.0f}")
t=creep(A,48,H)[1]; B=np.stack([np.roll(A[r],-int(round(t*(r-H+1))),0) for r in range(H)])
l=np.array([(np.nanmean(B,2)<110)[:,np.arange(k-3,k+4)%W].sum()/(~np.isnan(B[:,np.arange(k-3,k+4)%W,0])).sum() for k in range(W)]); k=int(l.argmax()); print(f'cut moved to column {k}, where {l[k]:.0%} of the 7 columns around it are ground'); B=np.roll(B,-k,1)       # chosen for looking, after seeing the picture
xf,tf,nf=season(17,"file"); g=np.load("analysis/layout/kept/s17_W100.npz")["g0"].astype(int); po=np.arange(len(xf))+(g if (np.diff(g)>=0).all() and g.max()>50 else np.cumsum(g)); po=po+20; O=np.full(((po.max()//100+1)*100,3),np.nan); O[po]=xf; O=O.reshape(-1,100,3)
def fill(A):
    B=A.copy()
    while np.isnan(B[...,0]).any():
        P=np.pad(B,((1,1),(1,1),(0,0)),constant_values=np.nan); N=np.stack([P[:-2,1:-1],P[2:,1:-1],P[1:-1,:-2],P[1:-1,2:]]); k=(~np.isnan(N[...,0])).sum(0); m=np.isnan(B[...,0])&(k>0); B[m]=(np.nansum(N,0)/np.maximum(k,1)[...,None])[m]
    return B
f=ImageFont.truetype("/usr/share/fonts/noto/NotoSans-Regular.ttf",22)
for inv in (0,1):
    P=[("Before",O),("New layout",A),("New, leaned back",B)]; im=Image.new("RGB",(3*606+2*24,80*6+44),"#0c0c0c"); d=ImageDraw.Draw(im)
    for i,(n,q) in enumerate(P):
        z=np.clip(fill(q),0,255); z=(255-z if inv else z).round().astype("u1"); im.paste(Image.fromarray(z).resize((z.shape[1]*6,z.shape[0]*6),0),(i*630,44)); d.text((i*630,8),n,font=f,fill="#ddd")
    im.save("analysis/straighten-check/season-17-three%s.png"%("-inverted" if inv else ""))
