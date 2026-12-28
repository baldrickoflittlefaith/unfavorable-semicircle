"What is shared by the rows of HARVEST's striped rectangle, once the colour of each row is taken out? python3 -B analysis/harvest-rectangle/texture.py OUT.png"
import numpy as np,sys
from PIL import Image
h=np.fromfile("viewer/composites/one-offs/harvest.rgb",np.uint8).reshape(700,750,3).astype(float)[:,np.arange(750)%15!=8]
a=h[39:139,35:153]; v=a.max(2); w=a.min(2); print("lowest / highest channel, middle %.3f, middle half %.3f to %.3f"%(np.median(w/np.maximum(v,1)),*np.percentile(w/np.maximum(v,1),[25,75])))
bad=(w/np.maximum(v,1)>.3).mean(0); print("columns with more than 5% of pixels off that ratio:",np.flatnonzero(bad>.05).tolist())
n=100; a=a[:,:n]; v=v[:,:n]; r=v/np.median(v,1,keepdims=True); z=r-r.mean(1,keepdims=True)          # the last 18 columns touch the picture beside it
c=np.corrcoef(z); print("columns used",n,"; likeness of rows at distance",{d:round(float(np.median(np.diag(c,d))),2) for d in (1,2,3,5,10,20,40)})
s=np.linalg.svd(z,full_matrices=False)[1]; print("share of one pattern common to all rows: %.2f, of the first five: %s"%((s**2/(s**2).sum())[0],np.round((s**2/(s**2).sum())[:5],2)))
mx,mn=a.max(2),a.min(2); d=np.maximum(mx-mn,1); R,G,B=a[...,0],a[...,1],a[...,2]; H=np.where(mx==R,((G-B)/d)%6,np.where(mx==G,(B-R)/d+2,(R-G)/d+4))*60; H=(H+90)%360
zh=H-np.median(H,1,keepdims=True); ch=np.corrcoef(zh); print("hue: row spread %.1f degrees; likeness of rows at distance"%zh.std(),{d:round(float(np.median(np.diag(ch,d))),2) for d in (1,2,3,5,10,20,40)})
def pic(q,lo,hi): return np.clip((q-lo)/(hi-lo)*255,0,255).astype(np.uint8)
A=Image.fromarray(a.astype(np.uint8)).resize((n*5,500),0); X=Image.fromarray(pic(z,-.25,.25)).convert("RGB").resize((n*5,500),0); Y=Image.fromarray(pic(zh,-12,12)).convert("RGB").resize((n*5,500),0)
im=Image.new("RGB",(n*15+40,500),"white"); [im.paste(q,(i*(n*5+20),0)) for i,q in enumerate((A,X,Y))]; im.save(sys.argv[1])
