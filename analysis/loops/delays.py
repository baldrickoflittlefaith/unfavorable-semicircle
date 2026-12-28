"""Single delays at the file's own rate, for soundtracks whose replays have several distances.  LOOPS=workfolder python -B delays.py ID CHANNEL FROM TO D1 D2 ... : median over 12 places where the likeness is 0.5 or more"""
import sys,numpy as np; from length import load,lag
k,c,a,b=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]); sr,x=load(k,c,a,b); M=1<<17
for v in sys.argv[5:]:
    D=float(v); g=[]
    for p in np.linspace(0,len(x)-M-D*sr-200,60).astype(int):
        u=lag(x,sr,int(p),D*sr,150,M)
        if u and u[1]>=.5: g.append(u[0])
    if not g: print(v,"no place"); continue
    g=np.array(g); m=np.median(g); o=g[np.abs(g-m)<1]; print("%s %s: %.4f samples (%d places, spread %.4f), %.6f s, from the next whole number %.4f"%(k,v,np.median(o),len(o),o.std(),np.median(o)/sr,np.median(o)-round(np.median(o))),flush=True)
