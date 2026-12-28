"""Tests 1 and 2 of CHECKS.txt. Run in WORK: python code_test.py > code_test.txt   Stretches of 4 s, no choice by quality: every 1,000 s from 500 s, and 12 more every 100 s in the quiet last part (27,000 to 33,000 s)."""
from vox import *
G,A=7.5,30.; T=sorted(set(list(range(500,33800,1000))+list(range(27050,33050,500))))
def fit(y,k):
    """gain and offset stay fixed for VOX kinds; for IMA the wave has the same height (16 bit / 16)"""
    c,f=search((y-A)/G,sig=80,B=200,kind=k); e=(y-A)/G-f; return c,e.std()/4096*100,np.median(abs(e))/4096*100
R=[]; print("error left, % of full height: rms / median.   second | VOX | VOX, points backwards | VOX, wrong step table | IMA || roughness of the numbers by starting point 0..7 (little endian), best of the big-endian ones, best with halves swapped")
for t in T:
    a=t*5000+(0 if t<24490 else -1)+(1 if t<24490 else 1); y=np.array(P5[a:a+20000],float); slot=0
    q=[fit(y,0),fit(y[::-1].copy(),0),fit(y,2),fit(y,1)]; c=q[0][0]; ro=[rough(numbers(c,s)) for s in range(8)]; bi=min(rough(numbers(c,s,big=True)) for s in range(8)); sw=min(rough(numbers(c,s,swap=True)) for s in range(8))
    R.append([v for x in q for v in x[1:]]+ro+[bi,sw]); print(t,"|"," | ".join("%.2f / %.2f"%x[1:] for x in q),"||"," ".join("%.2f"%v for v in ro),"| %.2f | %.2f"%(bi,sw),flush=True)
R=np.array(R); m=np.median(R,0); print("middle of all:"," | ".join("%.2f / %.2f"%(m[i],m[i+1]) for i in (0,2,4,6)),"||",m[8:].round(2)); k=R[:,1]<1.5; m=np.median(R[k],0); print("clean ones only (median error under 1.5%%): %d of %d:"%(k.sum(),len(R))," | ".join("%.2f / %.2f"%(m[i],m[i+1]) for i in (0,2,4,6)),"||",m[8:].round(2))
