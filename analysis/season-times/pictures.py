"""Step 4: straightness of each layout, against slid times; then season 17's (and 16's) width.  pictures.py RULE COST"""
from common import *
R,c=sys.argv[1],float(sys.argv[2]); SET={16:(2450,.3),17:(0,.15)}
bonus=lambda t:shifted(pause(t,1))
def main(s):
    a,m=SET[s]; x,t=season(s); n=len(x); hid=hidden(n); test=hid&(np.arange(n)>=a); W=100; k=rule(t,R,c); b=bonus(t); sc=lambda g:straight(x,g,W,test)
    G={'as posted':np.zeros(n,int),'times only':np.cumsum(k),'colours only':fit(x,W,None,hid,m=m),'colours with times':fit(x,W,b,hid,m=m)}
    old=np.load(f'analysis/layout/kept/s{s}_W100.npz')['g0']; v={q:sc(g) for q,g in G.items()}
    print(f'\nseason {s}, 100 wide, scored on {test.sum()} hidden videos from {a}'); [print(f'   {q}: straightness {v[q]:.3f}, lost {g[-1]-g[a]}, pixels with one above {len(pairs(x,g,W,test)[0])}') for q,g in G.items()]
    print(f'   (earlier colours-only layout, which saw every video: {sc(old):.3f})')
    S=np.arange(50,n-50,7); o=np.array([sc(np.cumsum(np.roll(k,q))) for q in S]); print(f"   times only, slid: average {o.mean():.3f}, 99% {np.percentile(o,99):.3f}; as good {(o>=v['times only']).mean():.1%} of {len(S)}")
    S=np.linspace(50,n-50,40).astype(int); o=np.array([sc(fit(x,W,np.roll(b,q),hid,m=m)) for q in S]); print(f"   colours with slid times: average {o.mean():.3f}, best {o.max():.3f}; as good {(o>=v['colours with times']).mean():.1%} of 40",flush=True)
    np.savez_compressed(f'{TMP}/main_{s}.npz',**{q.replace(' ','_'):g for q,g in G.items()})
def widths(s):
    a,m=SET[s]; x,t=season(s); n=len(x); hid=hidden(n); test=hid&(np.arange(n)>=a); k=rule(t,R,c); b=bonus(t); WW=np.arange(85,121); nb=(n-a+499)//500
    print(f'\nseason {s}: straightness by width, odd blocks / even blocks / all')
    for nm in ('as posted','times only','colours only','colours with times'):
        A=np.zeros((len(WW),nb));B=A.copy()
        for w,W in enumerate(WW):
            g=np.zeros(n,int) if nm=='as posted' else np.cumsum(k) if nm=='times only' else fit(x,W,None if nm=='colours only' else b,hid,m=m); i,u,v=pairs(x,g,W,test); q=(i-a)//500; A[w]=np.bincount(q,u,nb); B[w]=np.bincount(q,v,nb)
        f=lambda z:1-A[:,z].sum(1)/B[:,z].sum(1); al,od,ev=f(slice(None)),f(slice(0,None,2)),f(slice(1,None,2)); io,ie,ia=od.argmax(),ev.argmax(),al.argmax()
        far=np.where(abs(WW-WW[ia])>=3,al,-9).argmax(); r=al[ia]-al[far]; full=[1-(A[w].sum()-A[w])/(B[w].sum()-B[w]) for w in (ia,far)]; d=full[0]-full[1]; se=np.sqrt((nb-1)/nb*((d-d.mean())**2).sum())
        print(f' {nm}: best in odd {WW[io]} ({od[io]:.3f}; in even {ev[io]:.3f}), best in even {WW[ie]} ({ev[ie]:.3f}; in odd {od[ie]:.3f}); all: best {WW[ia]} {al[ia]:.3f}, best other {WW[far]} {al[far]:.3f}, lead {r:.3f}, standard error {se:.3f}; same within 1: {abs(io-ie)<=1}')
        print('   '+' '.join(f'{W}:{o:.2f}/{e:.2f}/{l:.3f}' for W,o,e,l in zip(WW,od,ev,al)),flush=True); np.savez(f'{TMP}/width_{s}_{nm.replace(" ","_")}.npz',W=WW,al=al,od=od,ev=ev)
for s in (17,16): main(s)
for s in (17,16): widths(s)
