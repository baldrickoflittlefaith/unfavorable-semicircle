"""report.py : the runs against the marks of CHECKS.txt. Prints; writes nothing. With the word provisional: the 13 widths 60, 68 ... 156 alone, for every list alike. From the project folder, no graphics card."""
import glob,sys,numpy as np
H='analysis/season-17-width'; PR='provisional' in sys.argv; WS=list(range(60,161,8 if PR else 4)); R={}
if PR: print('PROVISIONAL: 13 of 26 widths')
for f in glob.glob(H+'/runs-2*.tsv'):
    for l in open(f):
        v=l.split('\t')
        if v[0]!='list': R.setdefault(v[0],{}).update({int(v[1]):(float(v[2]),float(v[3]),int(v[4]))} if not PR or int(v[1]) in WS else {})
B={}
for n,d in R.items():
    if all(w in d for w in WS): m=max(WS,key=lambda w:d[w][0]); B[n]=(d[m][0],m,d[m][1],d[m][2])
C=lambda *k:{n:v for n,v in B.items() if n.split('-')[0] in k}
cp=C('turned','pieces','moved'); tu=C('turned'); nu=C('slow','cycle'); print(f'complete lists: {len(B)} of 69; copies {len(cp)} of 36, slow lists {len(nu)} of 8')
for k in ('turned','pieces','moved','slow','cycle'):
    c=C(k)
    if c: a=[v[0] for v in c.values()]; q=[v[2] for v in c.values()]; print(f'{k}: {len(c)} lists, best scores mean {np.mean(a):.3f}, highest {max(a):.3f}; shapes mean {np.mean(q):.3f}, highest {max(q):.3f}; best widths {" ".join(str(v[1]) for v in c.values())}')
if len(tu)==20:
    av={w:np.mean([R[n][w][0] for n in tu]) for w in WS}; print('turned copies, mean score by width:',' '.join(f'{w}:{v:.3f}' for w,v in av.items()))
if 'true' in B:
    t=B['true']; print(f'SEASON 17: best width {t[1]}, score {t[0]:.3f}, shapes {t[2]:.3f}, empty {t[3]}\n  by width:',' '.join(f'{w}:{v[0]:.3f}' for w,v in sorted(R['true'].items())))
    if len(tu)==20: e={w:R['true'][w][0]-av[w] for w in WS}; m=max(e,key=e.get); print(f'  less the turned copies\' mean: best width {m} ({e[m]:+.3f});',' '.join(f'{w}:{v:+.3f}' for w,v in e.items()))
    if len(cp)==36 and len(nu)==8:
        h=max(v[0] for v in cp.values()); g=max(v[0] for v in nu.values()); u=max(v[2] for v in tu.values()); k=sum(v[0]>=t[0] for v in cp.values()); better=k==0
        print(f'  copies as high {k} of 36 (highest {h:.3f}); slow lists as high {sum(v[0]>=t[0] for v in nu.values())} of 8 (highest {g:.3f}); shapes: turned copies as high {sum(v[2]>=t[2] for v in tu.values())} of 20 (highest {u:.3f})')
        print('  RESULT:','better than the scrambled copies' if better else 'not better than the scrambled copies','; counts toward a picture:','yes' if better and t[0]>g and t[2]>u else 'no')
if len(cp)==36:
    h=max(v[0] for v in cp.values())
    for l in (10,25,40):
        q=[(n,W,B[f't{n}-{l}']) for n,W in ((12,84),(13,84),(14,95),(15,95),(16,108),(17,108),(18,120),(19,120)) if f't{n}-{l}' in B]
        if q: print(f'known pictures, {l}% lost: {sum(v[0]>h for _,_,v in q)} of {len(q)} above all copies; best width within 4 of the true one {sum(abs(v[1]-W)<=4 for _,W,v in q)}, within 4 of 100 {sum(abs(v[1]-100)<=4 for _,_,v in q)}; '+', '.join(f't{n} true {W} best {v[1]} ({v[0]:.3f})' for n,W,v in q))
