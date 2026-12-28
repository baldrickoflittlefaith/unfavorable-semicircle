"""widths2.py SEASON FROM TO: the evidence again with eight starts instead of three (the three-start values jump by up to 300 bits between neighbouring widths), and the best with loss rates held to at most 10% (rival: few losses)."""
import sys;sys.path.insert(0,'analysis/straighten')
from st import *
import st
S,lo,hi=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); x,_,_=season(S); n=len(x); bg=density(x); B=base(x,bg); full=st.RL; print(f'season {S}: width | best of eight starts, lost, rates | rates at most 10%: bits, lost',flush=True)
for W in range(lo,hi+1):
    b=None; al=[]
    for at in ((1,3),(3,5),(2,8),(4,9),(1,10),(3,10),(5,10),(8,10)):
        r=evidence(x,W,bg,2,at,None,9000,2); al.append(r.e-B); b=r if b is None or r.e>b.e else b
    r=evidence(x,W,bg,2,b.a,b.w,9000,4); b=r if r.e>b.e else b
    st.RL=full[:6]; c=max((evidence(x,W,bg,2,at,None,9000,3) for at in ((1,3),(2,5))),key=lambda r:r.e); st.RL=full
    print(f'{W:4} | {b.e-B:6.0f} {b.lost:5} {[full[k] for k in b.a]} | {c.e-B:6.0f} {c.lost:5} | starts '+' '.join(f'{v:.0f}' for v in al),flush=True)
