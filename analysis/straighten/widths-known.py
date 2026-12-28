"""Range of the width: known pictures, 5,400 videos held, evidence by width with the final program. T is the drop from the best that holds the true width in 90% of them."""
import sys;sys.path.insert(0,'analysis/straighten')
import st; from st import *
rng=np.random.default_rng(31); A={'deep':[],'deepnarrow':[]}; print('picture width loss burst clock | forecast: best width, bits, bits at the true width, lost/true, drop | width:drop')
for r in (.1,.35):
    for i,nm in enumerate(CTRL):
        W=int(rng.integers(80,126)); ck=('17','4')[(i+int(r*20))%2]; x,tr=simulate(nm,W,5400,r,ck,rng,bool(i%2)); print(f'{nm:8} {W:3} {r:.2f} {i%2} {ck:>2}',flush=True)
        for m_ in A:
            st.MODEL=m_; R=scan(x,sorted(set(range(60,165,8))|{W}),None,fine=4,G=9000); m=max(R,key=lambda v:R[v].gain); d=R[m].gain-R[W].gain; A[m_].append((min(40,abs(m-W)),d,i%2,m-W)); print(f'   {m_}: {m}, {R[m].gain:.0f}, {R[W].gain:.0f}, {R[W].lost}/{tr.max()-tr.min()-len(x)+1}, {d:.0f} |',' '.join(f'{w}:{R[m].gain-v.gain:.0f}' for w,v in sorted(R.items())),flush=True)
for m_ in A:
    v=np.array(A[m_]); T=np.sort(v[v[:,2]==0,1])[int(np.ceil(.9*(v[:,2]==0).sum()))-1]; print(f'{m_}: mean distance to the true width (capped at 40) {v[:,0].mean():.1f}; at 10% {v[:10,0].mean():.1f}, at 35% {v[10:,0].mean():.1f}; best minus true {[int(q) for q in v[:,3]]}; T from even pictures {T:.0f} bits, holds the true width in {(v[v[:,2]==1,1]<=T).mean():.0%} of the odd ones; over all twenty 90% at {np.sort(v[:,1])[17]:.0f}')
