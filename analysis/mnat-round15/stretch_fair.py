"""mnat's program on the case it is made for: abrupt joins, equal distances.   PY -B analysis/mnat-round15/stretch_fair.py WORK PROGRAM GOLDEN.webm VOICE-FILE > analysis/mnat-round15/stretch_fair.txt    (CHECKS.txt, 10, second run)"""
src_=open("analysis/mnat-round15/stretch_side.py").read().split('print("planted, 60')[0]; exec(src_)
def cut(x,k,P): h=int(round(P/k)); m=(len(x)-P)//h; return np.concatenate([x[i*h:i*h+P] for i in range(m)]),h
print("abrupt joins at equal distances: true piece, true step | mnat's period, hop, error, sections | likeness: mnat | this project, told the period")
for n,x in src.items():
    for P,k in((1616,3),(2400,2),(3264,3)): y,h=cut(x,k,P); y=(y+rng.normal(0,1e-4,len(y)))[:90*R]; o,q=his(y,"f"); a=ours(y,P)[0]; print(f"  {n}: {P}, {h} | {o} | {like(q,x) if q is not None and len(q)>R else None} | {like(a,x)}",flush=True)
