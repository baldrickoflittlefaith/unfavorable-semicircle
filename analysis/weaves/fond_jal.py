"FOND: order of the two kinds of column. JALVINSACH: density of dots in even and odd rows.   python -B analysis/weaves/fond_jal.py PICS.npz OUTDIR"
import numpy as np, sys
from PIL import Image
Z=np.load(sys.argv[1]); out=sys.argv[2]
F=Z["FOND"].astype(float); a=F[30:220]; v=a.transpose(1,0,2).reshape(200,-1); 
r=a-a.mean(0); band=np.array([np.median(r[i],0) for i in range(len(r))])   # colour of each row
s=np.array([np.corrcoef(r[:,x].ravel(),band.ravel())[0,1] for x in range(200)]); k=np.where(s>.5,"A",np.where(s<.3,"b","?"))
print("FOND: likeness of each column to the bands of colour, 200 columns, sorted:",np.round(np.sort(s)[::8],2).tolist()); print("order (A follows the bands, b does not):","".join(k))
kk="".join(k); runs=[(x,kk[x:x+2]) for x in range(199) if kk[x]==kk[x+1]]; print("neighbours of the same kind:",len(runs),"of 199, at",[x for x,_ in runs]); print("same kind two apart: %d of 198"%sum(kk[x]==kk[x+2] for x in range(198)))
par=[(kk[x]=="A")==(x%2==0) for x in range(200)]; print("A on even columns (1) or odd (0):","".join("1" if p else "0" for p in par))
c=np.clip(F,0,255).astype(np.uint8); A,B=c[:,k=="A"],c[:,k!="A"]; print("columns: A",A.shape[1],"b",B.shape[1])
im=Image.new("RGB",(1840,684),(40,40,40))
for i,q in enumerate((c,A,B)): im.paste(Image.fromarray(q).resize((600,684),0),(i*620,0))
im.save(out+"/fig-fond.png"); Image.fromarray(A).save(out+"/second-fond-bands.png"); Image.fromarray(B).save(out+"/second-fond-lines.png")
J=np.clip(Z["JALVINSACH"][4:],0,255).astype(np.uint8); m=J.max(2)>40; y=np.arange(len(J))
def d(sel): 
    w=np.where(sel)[0]; return np.array([[m[w[(w//50)==i]][:,x:x+50].mean() for x in range(0,500,50)] for i in range(10)])
q=[d(y%4==i) for i in range(4)]; c=lambda a,b:np.corrcoef(a.ravel(),b.ravel())[0,1]
print("JALVINSACH density of dots in 50 x 50 squares, rows mod 4: 0-2 %.2f, 1-3 %.2f | 0-1 %.2f, 0-3 %.2f, 1-2 %.2f, 2-3 %.2f"%(c(q[0],q[2]),c(q[1],q[3]),c(q[0],q[1]),c(q[0],q[3]),c(q[1],q[2]),c(q[2],q[3])))
x=np.arange(500); qc=[np.array([[m[i*50:i*50+50][:,(x//50==j)&(x%4==t)].mean() for j in range(10)] for i in range(10)]) for t in range(4)]
print("   columns mod 4: 0-2 %.2f, 1-3 %.2f | 0-1 %.2f, 0-3 %.2f, 1-2 %.2f, 2-3 %.2f"%(c(qc[0],qc[2]),c(qc[1],qc[3]),c(qc[0],qc[1]),c(qc[0],qc[3]),c(qc[1],qc[2]),c(qc[2],qc[3])))
for n,p in (("even",0),("odd",1)):
    w=m[p::2]; dim=((J[p::2].max(2)>40)&(J[p::2].max(2)<200)); print("  ",n,"rows: lit %.3f, of the lit ones half-bright (41-199) %.3f; upright lines: strongest columns"%(w.mean(),dim.sum()/w.sum()),np.argsort(-w.mean(0))[:12].tolist(),"; lit share by column mod 12",np.round([w[:,np.arange(500)%12==i].mean() for i in range(12)],3).tolist())
