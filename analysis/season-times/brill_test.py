"""Step 2: time-only gap rules against BRILL's known missing numbers"""
from common import *
t,tj=brill(); n=len(t); g=np.zeros(n,bool); g[tj]=True; near=np.convolve(g,np.ones(5),'same')>0; print('BRILL videos',n,'known missing',len(tj),'at',g.sum(),'places'); best=None
for r in 'AB':
    for c in COST:
        k=rule(t,r,c); e=np.repeat(np.arange(n),k); z=k>0; zn=np.convolve(z,np.ones(5),'same')>0; hit=zn[g].mean(); fr=zn[~near].mean()
        print(f'rule {r} cost {c}: placed {k.sum()} at {z.sum()} places; any gap within 2 of: true gaps {hit:.2f}, other videos {fr:.2f}, difference {hit-fr:.2f}')
        for tol in (0,2,5,25):
            m=match(tj,e,tol); o=np.array([match(tj,np.sort((e+s)%n),tol) for s in range(200,n-200,97)]); print(f'   within {tol}: found {m} of {len(tj)} ({m/len(tj):.0%}); false {len(e)-m} of {len(e)}; slid lists find {o.mean():.1f} on average, {(o>=m).mean():.1%} of {len(o)} do as well')
        if best is None or hit-fr>best[0]: best=(hit-fr,r,c)
print('rule for the seasons:',best[1],best[2])
