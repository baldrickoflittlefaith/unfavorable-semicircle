"""E5 of CHECKS.txt. Use: python3 -I form_edge.py FOLDER"""
import sys,numpy as np
im=np.load(sys.argv[1]+"/form-picture.npy")[:,480:700]; x=[]
for v in im[...,2]:
    n=len(v);k=np.arange(1,n);c=np.cumsum(v)[:-1];a=c/k;b=(v.sum()-c)/(n-k);x.append(480+k[15:-15][(k*(n-k)*(a-b)**2)[15:-15].argmax()])
x=np.array(x,float); r=np.arange(len(x)); print("edge column, middle of every 15 rows:",[float(np.median(x[i:i+15])) for i in range(0,len(x)-9,15)])
A=np.stack([np.ones(len(r)),r/100,(r/100)**2,(r>=69)&(r<137),r>=137],1).astype(float); ok=(r!=68)&(r!=136)
for _ in range(20): s=np.linalg.lstsq(A[ok],x[ok],rcond=None)[0]; e=np.abs(x-A@s); ok=(e<4*np.median(e[ok])+1)&(r!=68)&(r!=136)
g=x[ok]-A[ok]@s; C=np.linalg.inv(A[ok].T@A[ok])*g.var(); print("rows used",ok.sum(),"scatter %.1f"%g.std(),"| step at FORM 1 %.1f +- %.1f, at FORM 2 %.1f +- %.1f"%(s[3],C[3,3]**.5,s[4],C[4,4]**.5))
