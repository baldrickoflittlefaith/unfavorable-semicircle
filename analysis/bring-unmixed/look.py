"""Before the marks: each pixel by itself only (no pixel is compared with its turned one).   PY -B analysis/bring-unmixed/look.py"""
import sys; sys.path[:0]=["analysis/copied-parts"]
import numpy as np
from bring import lay
P=lay(3,147); v=P[np.isfinite(P[...,0])]
print(v.shape,"all white",(v>=250).all(1).mean(),"all black",(v<=5).all(1).mean())
for i in range(3): print("RGB"[i],"<=5 %.3f  6-85 %.3f 86-170 %.3f 171-249 %.3f >=250 %.3f"%tuple(np.histogram(v[:,i],[-1,5.5,85.5,170.5,249.5,256])[0]/len(v)))
u,c=np.unique((v/16).astype(int),axis=0,return_counts=True); o=np.argsort(-c)[:25]
for i in o: print(u[i]*16,c[i])
lum=v@[.299,.587,.114]; print(np.histogram(lum,16)[0]); 
for i in range(3): print(np.histogram(v[:,i],32,(0,256))[0])
