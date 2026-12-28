"""seven.py : 7a's gaps against the new layout of 7b (mark in CHECKS.txt). The chain is that of analysis/straighten/seven.py, unchanged. No graphics card. First argument: the saved layout"""
import sys; LAY=sys.argv[1]; sys.argv=['x']; src=open('analysis/straighten/seven.py').read(); exec(src[:src.index('if len(sys.argv)>1')])
z=np.load(LAY); assert (z['x'][:600]==b).all()
def test(q,nm):
    g=np.diff(q.astype(int))-1; got=np.array([g[u:v].sum() for u,v in zip(j,j[1:])]); need=np.maximum(da-db,0); f=need>0; N=len(got); o=[]
    for w in (3,0):
        near=np.array([got[max(0,k-w):k+w+1].sum() for k in range(N)])>0; h=near[f].mean(); r=np.array([near[(np.flatnonzero(f)+s)%N].mean() for s in range(10,N-10)]); o.append(f'{"within three steps" if w else "at the step itself"} {h:.0%}, shifted {r.mean():.0%}, share of shifts below it {(r<h).mean():.0%}')
    print(f'{nm}: {got.sum()} empty places in the stretch, 7a proves {need.sum()} at {f.sum()} of {N} steps;',' | '.join(o))
test(z['pos'],'new program, main layout')
for k,q in enumerate(z['folds']): test(q,f'  without fifth {k}')
