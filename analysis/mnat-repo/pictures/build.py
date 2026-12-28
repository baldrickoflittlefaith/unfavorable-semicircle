"""GOLDEN: which version of Windows stands in the log? Only public version numbers are compared and printed; nothing decoded is kept. Run from the project folder.
The decoding is that of analysis/golden-page/example.py, run for other moments of the video."""
import os; os.environ["OPENBLAS_NUM_THREADS"]="1"
import re,sys,io,contextlib,numpy as np
src=open("analysis/golden-page/example.py").read();src=src[:src.index("t = np.array([b for k in S")]
N_=["10240","10586","14393","15063","16299","10685","10856"];pats=[np.array([b for k in "10.0.%s.0"%n for b in (ord(k),0)],"f8") for n in N_]
won=0;tot=0
for q in range(90):
    T=15000+37*q;g={"__name__":"x"};sys.argv=["x","/tmp"]
    try:
        with contextlib.redirect_stdout(io.StringIO()): exec(src.replace("17581.0",str(float(T))),g)
        best=[99.]*len(pats)
        for a in range(30,g["M"]-330,40):
            v=g["solve"](g["z"],a+g["p"],300)[0][50:250]
            W=np.lib.stride_tricks.sliding_window_view(v,len(pats[0]))
            for i,t in enumerate(pats): best[i]=min(best[i],float(np.sqrt(((W-t)**2).mean(1)).min()))
    except Exception as e: print(T,"not decoded",type(e).__name__);continue
    ok=min(best)<4;tot+=ok;won+=ok and int(np.argmin(best))==1
    print("%d s"%T,dict(zip(N_,np.round(best,2).tolist())),"<" if ok else "",flush=True)
print("stretches with a version number: %d; 10586 closest in %d"%(tot,won))
