"""sweeps begun at several loss rates: evidence of each, pairs"""
from cases import *; from place import *; import time
net=getnet(sys.argv[1]); P=int(sys.argv[2]); names=sys.argv[3].split(','); L=[float(v) for v in sys.argv[4].split(',')]
for nm,l,x,t in sets('design',(.1,.2,.35)):
    if nm not in names or l not in L: continue
    s=time.time(); o=[]
    for r in (None,.03,.08,.15,.25,.35,.5): p,ev,rt,w=sweep(net,x,100,P=P,rate0=r,step=.35 if r is None else .12); u=score(p[0],t,100); o.append(f'{r}: {ev:.0f} bits, {u[1]:.2f} ({u[3]:.2f}), lost {u[4]}')
    print(nm,l,'|',' | '.join(o),'%.0fs'%(time.time()-s),flush=True)
