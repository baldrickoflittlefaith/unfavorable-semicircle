"""How much of RATE and of BROTHER 16 is shared; and CLEAN's fourth step.  python -B all_rate2.py"""
from all_wave import *
def cover(r,x): k=r[:,1]>1.5*max(r[:,5].max(),.1); return k,"%d of %d pieces (highest backwards %.3f, middle likeness of those found %.2f)"%(k.sum(),len(r),r[:,5].max(),np.median(r[k,1]) if k.any() else 0)
r=run("RATE.webm","L","BROTHER 16-9I","L",0,545,.45,5.,1.1305,1.1335,.0005); k,t=cover(r,0); print("RATE left, 0.45 s every 5 s, in BROTHER 16 left:",t); print(" not found at (s):",r[~k,0])
# the other way: BROTHER 16 slowed = laid over RATE at 1/1.132
r=run("BROTHER 16-9I","L","RATE.webm","L",0,179,.4,2.,1/1.1335,1/1.1305,.0004,4000,17,60); k,t=cover(r,0); print("BROTHER 16 left, 0.4 s every 2 s, in RATE 17 to 60 s:",t); print(" found at (s):",r[k,0])
for a,b,ql,qh in ((190,330,3.96,4.04),(680,990,7.75,7.87)):
    for f in ("L",): r=run("CLEAN 1-",  "L","CLEAN 1-","L",a,b,4.*(ql/4),10.,ql,qh,.0005,1500,42 if ql<5 else 42,85); k,t=cover(r,0); print("CLEAN 1 left %d to %d s in 42 to 85 s:"%(a,b),t,"speed %.4f"%np.median(r[k,2]) if k.any() else "")
