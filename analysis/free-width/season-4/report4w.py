"""report4w.py F : the runs of folds 0 to F-1 against CHECKS.txt; no graphics work. Writes runs4w.tsv and best4w.tsv, prints the report. From the project folder, PYTHONPATH=analysis/straighten4, S2_TMP=<here>/s2. work/straighten4/all: the layouts that straighten4 writes to S2_TMP/all"""
import os,sys,csv; HERE=os.path.dirname(os.path.abspath(__file__)); FF=int(sys.argv[1]); sys.argv=sys.argv[:1]
from lib4 import *
O4='work/straighten4/all/'; O5=HERE+'/../../straighten4/five-fifths/all/'; WS=[76,84,92,100,108,116,124,132]; K={'turned':20,'pieces':10,'moved':6}; f3=lambda a:' '.join('%.3f'%v for v in a)
OR=[('true',0)]+[(k,s) for k,n in K.items() for s in range(1,n+1)]; kd=np.array([k for k,_ in OR]); X=part(colours('4'),N); Q=np.full((37,8,FF,2),np.nan); miss=[]; bad=0
OLD={(r['kind'],int(r['seed']),int(r['fold'])):(float(r['score']),float(r['shape'])) for r in csv.DictReader(open(HERE+'/../../straighten4/five-fifths/runs5.tsv'),delimiter='\t') if r['season']=='4'}
R=open(HERE+'/runs4w.tsv','w'); R.write('kind\tseed\twidth\tfold\tscore\tshape\tempty\tsource\n')
for a,(k,s) in enumerate(OR):
    c=1 if k=='true' else 100+s; y=make_copy(X,k,s,92)
    for b,W in enumerate(WS):
        for f in range(FF):
            src='new' if W!=92 else 'straighten4' if k=='true' or f==0 else 'n-fifths'; p={'new':HERE+'/all/','straighten4':O4,'n-fifths':O5}[src]+f'4-{W}-{k}-{s}-{c}-{f}.npz'
            if not os.path.exists(p): miss.append(os.path.basename(p)); continue
            z=np.load(p); q=z['pos'].astype(int); assert len(q)==N and (np.diff(q)>0).all() and int(z['W'])==W and (z['x']==y).all() and (z['hid']==(folds(N,c)==f)).all(),p
            i,u,v=pairs(y,q,W,z['hid']); Q[a,b,f]=1-u.sum()/v.sum(),shape(y,q,W,z['hid']); R.write(f'{k}\t{s}\t{W}\t{f}\t{Q[a,b,f,0]:.4f}\t{Q[a,b,f,1]:.4f}\t{q[-1]+1-N}\t{src}\n')
            if W==92: bad+=max(abs(Q[a,b,f]-OLD[(k,s,f)]))>6e-5
R.close(); print(f'SEASON 4, folds 0 to {FF-1}: {37*8*FF-len(miss)} of {37*8*FF} runs; at 92, figures that differ from n-fifths: {bad}; not a number: {int(np.isnan(Q).sum())-2*len(miss)}')
if miss: print('NOT FINISHED, no verdict. Missing:',*miss); sys.exit()
A=np.arange(37); M=Q.mean(2); m,h=M[:,:,0],M[:,:,1]; w=m.argmax(1); row,sh=m[A,w],h[A,w]; cop=A>0; t=kd=='turned'; WA=np.array(WS)
B=open(HERE+'/best4w.tsv','w'); B.write('kind\tseed\tchosen_width\trow\tshape\t'+'\t'.join(f'row_{x}' for x in WS)+'\t'+'\t'.join(f'shape_{x}' for x in WS)+'\n')
for a,(k,s) in enumerate(OR): B.write(f'{k}\t{s}\t{WS[w[a]]}\t{row[a]:.4f}\t{sh[a]:.4f}\t'+'\t'.join('%.4f'%v for v in np.r_[m[a],h[a]])+'\n')
B.close()
def one(a): return f'{kd[a]} {OR[a][1]}: chosen {WS[w[a]]}, ROW {row[a]:.4f} (folds {f3(Q[a,w[a],:,0])}), SHAPE {sh[a]:.4f} (folds {f3(Q[a,w[a],:,1])}); row at 92 {m[a,2]:.4f}'
print('  '+one(0)); print('    row by width  ',' '.join(f'{W}:{v:.3f}' for W,v in zip(WS,m[0]))); print('    shape by width',' '.join(f'{W}:{v:.3f}' for W,v in zip(WS,h[0])))
for k in K:
    g=np.flatnonzero(kd==k); print(f'  best {k} by row   | '+one(g[row[g].argmax()])); print(f'  best {k} by shape | '+one(g[sh[g].argmax()]))
    print(f'    {k}, {len(g)}: row mean {row[g].mean():.4f}, as high as the season {(row[g]>=row[0]).sum()}; gain over 92 {(row[g]-m[g,2]).mean():+.4f}; shape mean {sh[g].mean():.4f}, as high {(sh[g]>=sh[0]).sum()}; chosen widths '+' '.join(f'{W}:{(w[g]==b).sum()}' for b,W in enumerate(WS)))
P1=row[0]>row[cop].max(); P2=sh[0]>sh[t].max(); print(f'ROW SCORE {"passes" if P1 else "FAILS"}: {row[0]:.4f} against {row[cop].max():.4f}, lead {row[0]-row[cop].max():+.4f}'); print(f'SHAPE SCORE {"passes" if P2 else "FAILS"}: {sh[0]:.4f} against {sh[t].max():.4f}, lead {sh[0]-sh[t].max():+.4f}')
print('VERDICT (later test):','FAILS' if not P1 else 'PASSES' if P2 else 'UNDECIDED'); print('DESCRIBED ONLY')
print(f'  a. season held at 92, {m[0,2]:.4f}, against free copies: lead {m[0,2]-row[cop].max():+.4f}, as high {(row[cop]>=m[0,2]).sum()}'); print('  b. lead at each width alone:',' '.join(f'{W}:{m[0,b]-m[cop,b].max():+.3f}' for b,W in enumerate(WS)))
z=Q[:,:,0]; v=z[:,:,0].argmax(1); r0,s0=z[A,v,0],z[A,v,1]; j=1+r0[1:].argmax(); print(f'  c. fold 0 alone, best of eight: season {r0[0]:.4f} at {WS[v[0]]}, best copy {kd[j]} {OR[j][1]} {r0[j]:.4f} at {WS[v[j]]}, as high {(r0[1:]>=r0[0]).sum()}; shape {s0[0]:.4f} against turned {s0[t].max():.4f}')
o=np.array([[Q[a,np.delete(Q[a,:,:,0],f,1).mean(1).argmax(),f,0] for f in range(FF)] for a in A]); e=o.mean(1); j=1+e[1:].argmax(); print(f'  d. width chosen on the other fifths: season {e[0]:.4f} (folds {f3(o[0])}), best copy {kd[j]} {OR[j][1]} {e[j]:.4f}, lead {e[0]-e[j]:+.4f}, as high {(e[1:]>=e[0]).sum()}')
print(f'  e. gain of the season over 92 {row[0]-m[0,2]:+.4f}'); x=h.max(1); print(f'  f. shape at the best width by shape: season {x[0]:.4f}, best turned {x[t].max():.4f}, best of all copies {x[cop].max():.4f}; SHAPE (chosen by row) best of all 36 {sh[cop].max():.4f}')
S=Q[1:,:,:,0]; print(f'  single copy runs (of {S.size}) as high as the season\'s ROW: {(S>=row[0]).sum()}, highest {S.max():.4f}; empty places are in runs4w.tsv')
