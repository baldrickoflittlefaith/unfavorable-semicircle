"""report5.py : all layouts against CHECKS.txt; writes runs5.tsv, means5.tsv, prints the report. From the project folder, PYTHONPATH=analysis/straighten4, S2_TMP=<here>/s2. work/straighten4/all: the layouts that straighten4 writes to S2_TMP/all"""
import os,sys,csv; HERE=os.path.dirname(os.path.abspath(__file__)); sys.argv=sys.argv[:1]
from lib4 import *
OLD='work/straighten4/all/'; K={'turned':20,'pieces':10,'moved':6}; REC=done(); f3=lambda a:' '.join('%.3f'%v for v in a)
SH={(r['case'],int(r['width']),r['kind'],int(r['seed']),int(r['fold'])):float(r['shape']) for r in csv.DictReader(open('analysis/straighten4/shapes.tsv'),delimiter='\t')}
R5=open(HERE+'/runs5.tsv','w'); M5=open(HERE+'/means5.tsv','w'); R5.write('season\tkind\tseed\tfold\tscore\tshape\tempty\tsource\n'); M5.write('season\tkind\tseed\tmean_score\tmean_shape\tpooled_score\tscore_min\tscore_max\n')
for S in ('4','16','5','7b','17'):
    W=WIDTH[S]; X=part(colours(S),N); O=[('true',0)]+[(k,s) for k,n in K.items() for s in range(1,n+1)]; Q=np.full((len(O),5,4),np.nan); bad=0
    for a,(k,s) in enumerate(O):
        c=1 if k=='true' else 100+s; y=make_copy(X,k,s,W)
        for f in range(5):
            old=k=='true' or f==0; p=(OLD if old else HERE+'/all/')+f'{S}-{W}-{k}-{s}-{c}-{f}.npz'
            if not os.path.exists(p): continue
            z=np.load(p); q=z['pos'].astype(int); assert (z['x']==y).all() and (z['hid']==(folds(N,c)==f)).all(),p
            i,u,v=pairs(y,q,W,z['hid']); Q[a,f]=1-u.sum()/v.sum(),shape(y,q,W,z['hid']),u.sum(),v.sum()
            if old: bad+=abs(Q[a,f,0]-REC[(S,W,k,s,c,f)][2])>6e-5 or abs(Q[a,f,1]-SH[(S,W,k,s,f)])>6e-5
            R5.write(f'{S}\t{k}\t{s}\t{f}\t{Q[a,f,0]:.4f}\t{Q[a,f,1]:.4f}\t{q[-1]+1-N}\t{"recorded" if old else "new"}\n')
    miss=int(np.isnan(Q[:,:,0]).sum()); print(f'SEASON {S}, {W} wide: {185-miss} of 185 runs; recorded figures that do not come out again: {bad}')
    if miss: print('  NOT FINISHED: no verdict'); continue
    m,h=Q[:,:,0].mean(1),Q[:,:,1].mean(1); po=1-Q[:,:,2].sum(1)/Q[:,:,3].sum(1); kd=np.array([k for k,_ in O])
    for a,(k,s) in enumerate(O): M5.write(f'{S}\t{k}\t{s}\t{m[a]:.4f}\t{h[a]:.4f}\t{po[a]:.4f}\t{Q[a,:,0].min():.4f}\t{Q[a,:,0].max():.4f}\n')
    print(f'  true order: mean score {m[0]:.4f} (folds {f3(Q[0,:,0])}), mean shape {h[0]:.4f} (folds {f3(Q[0,:,1])}), pooled {po[0]:.4f}')
    for k in K:
        g=np.flatnonzero(kd==k); b,e=g[m[g].argmax()],g[h[g].argmax()]
        print(f'  {k}, {len(g)}: score of means: average {m[g].mean():.4f}, best {m[b]:.4f} (number {O[b][1]}, folds {f3(Q[b,:,0])}), as high {(m[g]>=m[0]).sum()} | shape: average {h[g].mean():.4f}, best {h[e]:.4f} (number {O[e][1]}, folds {f3(Q[e,:,1])}), as high {(h[g]>=h[0]).sum()} | pooled best {po[g].max():.4f}')
    t=kd=='turned'; m1=m[0]>m[1:].max(); s2=h[0]>h[t].max(); print(f'  MARK 1 {"passed" if m1 else "MISSED"}, lead {m[0]-m[1:].max():+.4f}; SIGN 2 {"passed" if s2 else "MISSED"}, lead {h[0]-h[t].max():+.4f}; pooled lead {po[0]-po[1:].max():+.4f}'); print('  VERDICT (later test):','FAILS' if not m1 else 'PASSES' if s2 else 'UNDECIDED')
    A,B=Q[1:,:,0],Q[t][:,:,1]; e1=np.mean([np.prod((A<v).mean(1)) for v in Q[0,:,0]]); e2=np.mean([np.prod((B<v).mean(1)) for v in Q[0,:,1]])
    r=np.random.default_rng(1); n=200000; F=r.integers(0,5,(n,37)); V=Q[np.arange(37),F]; b1=V[:,0,0]>V[:,1:,0].max(1); b2=V[:,0,1]>V[:,t,1].max(1)
    print(f'  one fifth at random: mark 1 met {e1:.3f}, sign 2 met {e2:.3f}, both {(b1&b2).mean():.3f} (drawn: {b1.mean():.3f}, {b2.mean():.3f})')
    print('  true fold: single copy runs (of 180) as high in score / of 100 turned in shape:',' '.join(f'{f}: {(A>=Q[0,f,0]).sum()}/{(B>=Q[0,f,1]).sum()}' for f in range(5)),f'| spread among the five folds of a copy, mean sd: score {Q[1:,:,0].std(1,ddof=1).mean():.3f}, true {Q[0,:,0].std(ddof=1):.3f}; highest single copy run {A.max():.4f}')
