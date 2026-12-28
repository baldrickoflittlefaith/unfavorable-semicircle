"""Step 1. python -B rate.py RELOCK.webm : restores, saves W/y.npy, and follows the phase of the bands"""
import sys; from lib import *
os.makedirs(W,exist_ok=True); R=load(sys.argv[1]); k=np.load(OLD+"/kept.npy"); y=restore(R,k); np.save(W+"/y.npy",y); R0=2773.; N=SR
t=np.arange(N)/SR; w=np.hanning(N)
for fr,nm in ((1/8,"1/8"),(1/4,"1/4"),(1/3,"1/3"),(3/8,"3/8")):
    print("band",nm)
    for c in (0,1):
        out=[]
        for s in range(0,len(y)//SR-1):
            x=y[s*SR:s*SR+N,c]*w; f=np.fft.rfftfreq(N*4,1/SR); F=np.abs(np.fft.rfft(x,N*4)); m=(f>fr*R0-12)&(f<fr*R0+12); far=(f>fr*R0-60)&(f<fr*R0+60)&~m; i=np.flatnonzero(m)[F[m].argmax()]
            if F[i]>8*np.median(F[far]): 
                a,b,d=F[i-1:i+2]; ff=f[i]+(f[1]-f[0])*.5*(a-d)/(a-2*b+d); out.append((s,ff/fr,F[i]/np.median(F[far])))
        print(" side",c,"seconds with the line:",len(out)); print("  "," ".join("%d:%.1f(%.0f)"%o for o in out[:400]))
