"""The whole sample against ⊕BELT 0 left near 314.1 s and ⊕BELT 14 left near 273.9 s, value by value. python -B same.py"""
from values import *; y=np.load(W/"sample2.npy"); np.set_printoptions(linewidth=200)
def hp(z,w=240): return z-np.convolve(np.pad(z,(w,w),mode="edge"),np.ones(2*w+1)/(2*w+1),"valid")
for k,t0,t1 in (("BE0",312.5,317.),("BE14",272.5,276.),("BE20",280.0,283.5)):
    x=decode(path(k))[0][int(t0*SR):int(t1*SR)].astype(float); C=13000.7; best=(0,)
    for pb in (0,.25,.5,.75):
        B=hp(read(x,SR,C,pb/C,int((t1-t0)*C)-4,C/2))
        for F in np.arange(375.76,375.93,.02):
            for ph in np.arange(0,1,.125):
                v=hp(read(y,FS,8*F,ph/8/F,2600,1503)); w=v[740:2300]; w=w/np.sqrt(w@w); c=np.correlate(B,w,"valid"); q=np.cumsum(np.r_[0,B*B]); c/=np.sqrt(q[len(w):]-q[:-len(w)]+1e-12); i=int(c.argmax()); 
                if c[i]>best[0]: best=(float(c[i]),i,pb,F,ph,v,B,c,float(np.max(np.correlate(B,w[::-1],"valid")/np.sqrt(q[len(w):]-q[:-len(w)]+1e-12))))
    s,i,pb,F,ph,v,B,c,back=best; o=np.r_[c[:max(0,i-40)],c[i+41:]]; a=i-740; print("%s left: values 740-2300 likeness %.3f at %.4f s (start of the sample %.4f), F %.2f; backwards %.3f; other places (40 values off or more) %.3f"%(k,s,t0+(i+pb)/C,t0+(a+pb)/C,F,back,o.max())); r=[t0+(j+pb)/C for j in np.flatnonzero((c>.6)&(c==np.array([c[max(0,j-200):j+201].max() for j in range(len(c))])))]; print("   all places over 0.6 s:",np.round(r,3))
    for b in range(0,2600,200):
        if a+b>=0 and a+b+200<=len(B): print("   values %4d: %.2f (heights %.2f of the loudest)"%(b,np.corrcoef(v[b:b+200],B[a+b:a+b+200])[0,1],v[b:b+200].std()/v[740:2300].std()),end="")
    print()
    if k=="BE0": np.savez(W/"pair.npz",v=v,B=B[max(0,a):a+2600],a=a)
