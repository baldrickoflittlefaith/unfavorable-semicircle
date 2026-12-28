"""Find the block grid inside the shared BRILL picture, and write a cleaned grey version.
usage: brill_grid.py june_22_brill_composite.jpg outdir"""
import sys, numpy as np, cv2
im=cv2.imread(sys.argv[1]).astype(np.float32); out=sys.argv[2]
mx=im.max(2); mn=im.min(2); sat=mx-mn
g=im.mean(2)
print('grey levels (low-saturation pixels):')
lv=np.bincount(np.round(g[sat<8]).astype(int),minlength=256); print([ (i,int(v)) for i,v in enumerate(lv) if v>4000])
# period of saturated horizontal / vertical line segments
s=(sat>60).astype(np.float32)
hx=np.zeros(1000);hy=np.zeros(1000)
k=np.ones((1,13),np.uint8); hy=cv2.erode(s,k).sum(1); hx=cv2.erode(s,k.T).sum(0)
def period(h,name):
    h=np.minimum(h,np.percentile(h,97)); h=h-h.mean(); best=[]
    for p in np.arange(4,60,0.01):
        z=(h*np.exp(-2j*np.pi*np.arange(len(h))/p)).sum(); best.append((abs(z)/np.sqrt((h**2).sum()*len(h)),p,(np.angle(z)/(-2*np.pi)*p)%p))
    a=np.array(best); o=np.argsort(-a[:,0]); got=[]
    for i in o:
        if all(abs(a[i,1]-q[1])>0.6 for q in got): got.append(a[i]);
        if len(got)>7: break
    print(name,[f'{q[1]:.2f} s={q[0]:.2f} ph={q[2]:.1f}' for q in got])
period(hx,'x'); period(hy,'y')
# cleaned grey: median of unsaturated neighbours
w=(sat<40).astype(np.float32); num=cv2.blur(g*w,(5,5)); den=cv2.blur(w,(5,5))
f=np.where(w>0,g,np.where(den>0.05,num/np.maximum(den,1e-3),np.nan)); 
f2=cv2.medianBlur(np.nan_to_num(f,nan=0).astype(np.uint8),5); f2=np.where(np.isnan(f),cv2.medianBlur(im.max(2).astype(np.uint8),5),f2).astype(np.uint8)
cv2.imwrite(out+'/brill_clean.png',cv2.medianBlur(f2,5)); cv2.imwrite(out+'/brill_max.png',cv2.medianBlur(mx.astype(np.uint8),5)); cv2.imwrite(out+'/brill_min.png',cv2.medianBlur(mn.astype(np.uint8),5))
