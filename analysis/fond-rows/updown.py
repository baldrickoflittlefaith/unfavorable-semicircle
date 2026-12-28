"Step 3f: do the marks start sharply and fade?   python -B analysis/fond-rows/updown.py PICS.npz WORKDIR"
import sys; from base import *; from scipy.stats import binomtest
F,m,n,h,B=load(sys.argv[1]); own=~B&(m>40); Z=np.load(sys.argv[2]+"/marks.npz"); lab=Z["lab"]; v=[]; a=b=0; f=[]; l=[]
for y0,x0 in Z["first"]:
    if y0<40: continue
    i=lab[y0,x0]; q=np.argwhere(lab==i); s=0; c=0
    for x in np.unique(q[:,1]):
        if A[x]: continue
        ys=q[q[:,1]==x][:,0]; p,e=ys.min(),ys.max()
        if e+1>=228 or not(own[p-1,x] and own[e+1,x]): continue
        d1=np.abs(n[p-1,x]-n[p,x]).max(); d2=np.abs(n[e,x]-n[e+1,x]).max(); f.append(d1); l.append(d2); s+=d1-d2; a+=d1>d2; c+=1
    if c: v.append(s)
v=np.array(v); print("runs %d: first step larger in %d; median first step %.2f, last step %.2f"%(len(f),a,np.median(f),np.median(l)))
print("marks %d: first steps larger in %d, smaller in %d, equal in %d; chance by coin toss %.1e"%(len(v),(v>0).sum(),(v<0).sum(),(v==0).sum(),binomtest(int((v>0).sum()),int((v!=0).sum())).pvalue))
