"""halves.py SEASON : mark A for each half alone: evidence of the half against ten block-shuffled copies of the same half (five of 10, five of 30), same widths."""
import sys;sys.path.insert(0,'analysis/straighten')
from st import *
import st; st.MODEL=open(H+'/width-model.txt').read().split()[0]   # the forecast that measures width best on known pictures (mark H)
S=sys.argv[1]; x,_,_=season(S); n=len(x); W=range(60,165,16) if n>3000 else range(24,100,12) if n>1000 else range(12,64,8); G=9000 if n>3000 else 3000; rng=np.random.default_rng(6)
for nm,y in (('first half',x[:n//2]),('second half',x[n//2:])):
    top=lambda y:max(v.gain for v in scan(y,W,None,G=G).values()); a=top(y); o=[top(shuffle(y,b,rng)) for b in (10,)*5+(30,)*5]; print(f'season {S} {nm}: {a:.0f} bits, shuffled {min(o):.0f} to {max(o):.0f}: {"passed" if a>50 and a>max(o) else "FAILED"}',flush=True)
