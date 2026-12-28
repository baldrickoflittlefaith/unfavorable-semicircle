"""Step 1. python -B heights.py WORK NAME [NAME ...] : rule H of overloaded-layers in stretches, and the count of all values. NAME may be A-B or A+B (channels)."""
import sys,os,numpy as np; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","overloaded-layers")); from hlib import H,rng
W=sys.argv[1]+"/"; g=lambda n:np.fromfile(W+n+".f32","f4")
for nm in sys.argv[2:]:
    if "-" in nm: a,b=nm.split("-"); x=(g(a)-g(b))/2
    elif "+" in nm: a,b=nm.split("+"); x=(g(a)+g(b))/2
    else: x=g(nm)
    print("%s: %d samples, %.3f s, lowest %.3f, highest %.3f, mean %.4f"%(nm,len(x),len(x)/44100,x.min(),x.max(),x.mean()))
    h=np.histogram(x,24,(-1.2,1.2))[0]/len(x)*100; print("  all values, % in steps of 0.1 from -1.2:"," ".join("%.1f"%v for v in h))
    for T in (2,.5):
        n=int(T*44100); K=[]; q=0
        for i in range(0,len(x)-n+1,n):
            y=x[i:i+n]
            if rng(y)<.005: continue
            k,m,s,w,r=H(y); K.append(k); q+=1
            if T==2 and len(x)<60*44100 or (k==3 and T==2): print("  %5.0f s: k %d heights %s shares %s within %.4f near %.3f range %.3f"%(i/44100,k," ".join("%.3f"%v for v in m)," ".join("%.2f"%v for v in s),w,r,rng(y)))
        print("  stretches of %.1f s with sound: %d; k=2: %d, k=3: %d, k=4: %d, k=5: %d, none: %d"%(T,q,*[K.count(v) for v in (2,3,4,5,0)]))
