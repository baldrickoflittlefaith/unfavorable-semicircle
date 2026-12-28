"""Step 1 on one soundtrack.  python -B scan.py WORK NAME [NAME-MINUS] > heights-NAME.tsv    (rules H and S every 2 s, rule T every 20 s)"""
import sys,numpy as np; from hlib import *
W=sys.argv[1]+"/"; X=np.memmap(W+sys.argv[2]+".s16","i2","r"); Y=np.memmap(W+sys.argv[3]+".s16","i2","r") if len(sys.argv)>3 else None; f=lambda v:" ".join("%.3f"%q for q in v); TE=int(__import__("os").environ.get("TEVERY","10")); step=float(__import__("os").environ.get("EVERY","1"))
print("rule\tsecond\tk\theights or sizes\tshares\twithin\tnear\tclock\tline\tluck")
for i in np.arange(0,(len(X)//SR)//2,step).astype(int):
    a=i*2*SR; x=X[a:a+2*SR].astype("f4")/32768; x=x-Y[a:a+2*SR].astype("f4")/32768 if Y is not None else x
    if len(x)<SR or rng(x)<.005: continue
    k,m,s,w,n=H(x); print("H\t%d\t%d\t%s\t%s\t%.4f\t%.3f"%(2*i,k,f(m),f(s),w,n)); k,m,n=Srule(x); print("S\t%d\t%d\t%s\t\t\t%.3f"%(2*i,k,f(m),n))
    if i%TE==0:
        x=X[a:a+20*SR].astype("f4")/32768; x=x-Y[a:a+20*SR].astype("f4")/32768 if Y is not None else x
        if len(x)>5*SR: (k,m,s,w,n,r,l),u=T(x); print("T\t%d\t%d\t%s\t%s\t%.4f\t%.3f\t%.4f\t%.0f\t%d"%(2*i,k,f(m),f(s),w,n,r,l,u),flush=True)
