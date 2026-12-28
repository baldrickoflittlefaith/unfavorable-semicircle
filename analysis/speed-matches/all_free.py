"""Free wave test of leads: 24 pieces from the lead's stretch, each at any speed within 4% (steps 0.05%) and any place within 60 s of the lead in the other sound.  SPEED=work python -B all_free.py LEADS.tsv OUT.tsv
A piece counts if it scores 1.5 times the best of all pieces turned the other way. Piece: 0.4 s of the fast sound (1 s when the fast one is faster than 3 times)."""
from all_wave import *; import time; T0=time.time(); NM={k:v.split("/")[-1][:30] for k,v in L}; o=open(sys.argv[2],"a")
for l in open(sys.argv[1]):
    a=l.rstrip("\n").split("\t"); q=float(a[4]); s0=float(a[5]); f0=float(a[6]); n=max(1,int(a[9])); d=(5 if "short" in sys.argv[1] else 60)*max(n,2); W=.4 if q<3 else 1.
    try:
        lo=max(0,f0-60 if a[7]=="f" else f0-d-60); r=run(a[0],a[1],a[2],a[3],s0,s0+d*q-W*q,W*q,(d-W)*q/24,q*.96,q*1.04,q*.0005,4000,lo,lo+d+120)
        r=r[:24]; x,y=(r[:,1],r[:,5]) if a[7]=="f" else (r[:,5],r[:,1]); k=x>1.5*y.max(); t="%d of %d	best %.3f	other way %.3f	speeds %s"%(k.sum(),len(r),x.max(),y.max()," ".join("%.4f"%v for v in r[k,2][:8]) if a[7]=="f" else "-")
    except Exception as e: t="ERROR %r"%e
    o.write("\t".join(a)+"\t"+t+"\n"); o.flush(); print("%.0f"%(time.time()-T0),a[7],NM[a[0]],a[1],"x%.3f"%q,NM[a[2]],a[3],t,flush=True)
