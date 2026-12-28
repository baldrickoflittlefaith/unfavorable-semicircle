"""widths.py SEASON FROM TO [FIRST_VIDEO]: every width in single steps. Evidence whole and from FIRST_VIDEO; drawn layouts: colours + gaps in bits; hidden straightness (fold 2)."""
import sys;sys.path.insert(0,'analysis/straighten')
from st import *
import re
src=open(H+'/scrambled.py').read(); a=src.index('OFF='); b=src.index('def run('); exec(src[a:b])
S,lo,hi=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); f0=int(sys.argv[4]) if len(sys.argv)>4 else 0; x,_,_=season(S); n=len(x); bg=density(x); y=x[f0:]; by=density(y); B=base(x,bg); By=base(y,by); hid=np.arange(n)%5==2
G=9000 if n>3000 else 3000; print(f'season {S}: width | evidence whole, lost | evidence from {f0}, lost | drawn: bits (two chains), lost | hidden straightness',flush=True)
for W in range(lo,hi+1):
    r=scan(x,[W],bg,b=B,G=G)[W]; q=scan(y,[W],by,b=By,G=G)[W] if f0 else r; d=[]
    for sd in (1,2): o,l,w,_=draw(x,W,r.g,D=2,bg=bg,rate=r.rate,moves=300000,seed=sd); d.append(l[-15:].mean(0))
    rh=scan(x,[W],bg,b=B,G=G,hid=hid)[W]; o,_,_,_=draw(x,W,rh.g,D=2,bg=bg,rate=rh.rate,moves=200000,hid=hid); p,_=middle([place(*v) for v in o[::3]],W)
    print(f'{W:4} | {r.gain:6.0f} {r.lost:5} | {q.gain:6.0f} {q.lost:4} | '+' '.join(f'{(v[0]+v[1])/np.log(2):.0f}' for v in d)+f' {d[0][2]:.0f} | {straight(x,p,W,hid):.3f}',flush=True)
