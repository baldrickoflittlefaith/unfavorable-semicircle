import sys; sys.path.insert(0,"analysis/slim-mesh"); o=sys.argv[1]
from common import *
import colorsys
z=np.load(o+"/off2.npz"); R,m=z["R"],z["meta"]; n=(m[:,0]*P+m[:,1]).astype(int); x=m[:,2:]; q=1+R/x; i=np.argsort(n); n,q,x,R=n[i],q[i],x[i],R[i]
q3=np.sort(q,1); print("factor of each colour, ordered low mid high: quantiles 5 25 50 75 95"); print(np.quantile(q3,[.05,.25,.5,.75,.95],axis=0).round(3))
print("hist of lowest factor",np.histogram(q3[:,0],np.arange(.76,1.06,.02))[0]); 
ph=(n%342.48); print("by frames into the wave: share with lowest factor under .93, and median lowest"); 
for a in range(140,330,10): k=(ph>=a)&(ph<a+10); print(f"  {a}: {k.sum()} {(q3[k,0]<.93).mean():.2f} {np.median(q3[k,0]):.3f}",end=";")
print(); s=q3[:,0]<.94; h=np.array([colorsys.rgb_to_hsv(*(np.clip(v,0,1.1)/1.1))[0]*360 for v in q]); print("hue of the tint, per 20 degrees",np.histogram(h[s],np.arange(0,361,20))[0]); sat=1-q3[:,0]/q3[:,2]; print("saturation quantiles, tinted",np.quantile(sat[s],[.05,.25,.5,.75,.95]).round(3))
# time dependence of the tint: consecutive known frames
H=np.exp(1j*np.radians(h)); hs=h[s]; ns=n[s]; 
for d in range(1,13): 
    idx={int(a):b for a,b in zip(ns,hs)}; v=[(idx[a+d]-b+180)%360-180 for a,b in idx.items() if a+d in idx]; print("lag",d,len(v),"hue change hist per 40",np.histogram(v,np.arange(-180,181,40))[0].tolist())
c=0
for k in range(len(n)):
    if 20000<n[k]<22000: print(n[k],"tri",(n[k]-2)//3,"ABC"[(n[k]-2)%3],"phase",round(float(ph[k])),"true",x[k].round().astype(int),"factor",q[k].round(2),"hue",round(float(h[k]))) ; c+=1
    if c>45: break
