"R4.   python3 -B analysis/weaves/dual_threshold.py PICS.npz OUTDIR"
import numpy as np, sys
from PIL import Image
Z=np.load(sys.argv[1]); G=Z["GOLDEN-2022"].astype(int); D=Z["DUAL"].astype(float)
def best(l,u):
    o=np.argsort(u); s=l[o]; n=len(s); a=np.r_[0,np.cumsum(~s)]+np.r_[0,np.cumsum(s[::-1])][::-1]; i=int(a.argmax()); return a.max()/n,(u[o][min(i,n-1)])
for w,f in (("whole rows of DUAL",lambda y:D[y].mean(1)),("the right half",lambda y:D[y,386:].mean(1)),("the grid places alone",lambda y:D[y][:,387::2].mean(1) if np.ndim(y) else D[y,387::2].mean(0))):
    R=f(np.arange(769)); V={"brightest colour":R.max(1),"green":R[:,1],"red":R[:,0],"blue":R[:,2],"sum":R.sum(1)}
    for n,y0,y1 in (("all grid rows",1,375),("rows 173-375",173,375)):
        ys=np.arange(y0,y1+1,2); share=(G[ys][:,387::2].max(2)>24).mean(1); l=share>.4
        for k,u in V.items():
            b,t=best(l,u[ys]); z=[best(l,u[ys+d])[0] for d in range(-ys[0],769-ys[-1]) if d]; print("DUAL by %s, %s, %s: %d of %d rows lit; one level (%.0f) sorts %.3f right; best other shift %.3f, middle %.3f, %d of %d as good"%(w,k,n,l.sum(),len(l),t,b,max(z),np.median(z),sum(v>=b for v in z),len(z)))
            if w[0]=="w" and k=="brightest colour": print("     wrong rows:",[(int(y),round(float(s),2),int(v)) for y,s,v,q in zip(ys,share,u[ys],l) if q!=(v>=t)][:40])
y=np.arange(1,376,2); a=np.clip(G[y][:,387:769:2],0,255).astype(np.uint8); m=D[y].mean(1); b=np.repeat(np.clip(m,0,255)[:,None],191,1).astype(np.uint8); c=np.where((m.max(1)>=158)[:,None,None],b,0).astype(np.uint8)
im=np.full((188*4,191*4*3+40,3),60,np.uint8)
for i,q in enumerate((a,b,c)): im[:,i*(191*4+20):i*(191*4+20)+191*4]=np.kron(q,np.ones((4,4,1),np.uint8))
Image.fromarray(im).save(sys.argv[2]+"/fig-golden-dual-stripes.png")
R=D.mean(1).max(1); l=(G[y][:,387::2].max(2)>24).mean(1)>.4; z={d:best(l,R[y+d])[0] for d in range(-1,768-375+1)}
print("shifts that sort over 0.90 right:",{d:round(float(v),3) for d,v in z.items() if v>.9})
print("other panels, grid rows, share of dark red or lit places against DUAL's brightest colour, one level:")
for n,y0,y1,x0,x1 in (("bottom right",387,674,387,769),("strip",677,769,1,769)):
    ys=np.arange(y0,y1,2); red=(np.abs(G[ys][:,x0:x1:2]-np.array([128,0,0])).max(2)<=4).mean(1); l=red>(red.min()+red.max())/2; b,t=best(l,R[ys]); z=[best(l,R[ys+d])[0] for d in range(-ys[0],769-ys[-1]) if d]
    print("  ",n,"%d of %d rows red (share from %.2f to %.2f); level %.0f sorts %.3f right; other shifts: best %.3f, middle %.3f, %d of %d as good"%(l.sum(),len(l),red.min(),red.max(),t,b,max(z),np.median(z),sum(v>=b for v in z),len(z)))
