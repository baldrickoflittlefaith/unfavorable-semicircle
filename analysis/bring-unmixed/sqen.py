"""Looked at after others.py: SQEN and RESQEN over their mirror image   -> sqen.txt, sqen.png"""
import sys; sys.path[:0]=["analysis/bring-unmixed","analysis/turned"]
import numpy as np, pictures; from PIL import Image; from scipy.ndimage import gaussian_filter as G
A=pictures.pictures(); I=[]
for n,f in (("SQEN, halves swapped",lambda a:a[::-1]),("RESQEN, halves swapped",lambda a:np.rot90(a,2).swapaxes(0,1))):
    a=A[n].astype(float).max(2); t=f(a); I+=[a,t]; print(n,"brightness from",a.min().round(),"to",a.max().round(),"| shares at <30, >225: %.2f %.2f"%((a<30).mean(),(a>225).mean()))
    for s in (0,1,2): b=G(a,s) if s else a; print("   smoothed by",s,"likeness %.3f"%np.corrcoef(b.ravel(),f(b).ravel())[0,1],"| moved by 1: %.3f"%max(np.corrcoef(b.ravel(),np.roll(f(b),d,(0,1)).ravel())[0,1] for d in ((0,1),(1,0),(0,-1),(-1,0))))
    d=abs(a-t); print("   equal within 12: %.3f of places; expected if unrelated %.3f"%((d<12).mean(),np.mean([(abs(a-np.roll(t,(i,j),(0,1)))<12).mean() for i in range(4,29,4) for j in range(4,29,4)])))
Image.fromarray(np.clip(np.concatenate([np.pad(i,2,constant_values=128) for i in I],1),0,255).astype(np.uint8)).resize((36*4*10,360),0).save("analysis/bring-unmixed/sqen.png")
