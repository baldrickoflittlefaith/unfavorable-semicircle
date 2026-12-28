"""scan_report.py : the quick pass against the stored scores of free-width at eight widths. For the best K of 8 by the quick pass: how often the width with the highest score is among them, how much score is lost, and whether the marks of each season come out as with all eight. Prints only."""
import glob,csv,os,numpy as np
T=os.environ.get('S2_TMP','work/season-17-width'); B={}; R={}
for f in glob.glob(T+'/scan-check-*.tsv'):
    for l in open(f):
        v=l.split('\t')
        if len(v)==6: B.setdefault((v[0],v[1],int(v[2])),{})[int(v[3])]=float(v[4])
for f in ('analysis/straighten4/runs.tsv','analysis/free-width/runs.tsv'):
    for r in csv.DictReader(open(f),delimiter='\t'):
        if int(r['fold'])==0: R.setdefault((r['case'],r['kind'],int(r['seed'])),{})[int(r['width'])]=float(r['score'])
L=[k for k in B if len(B[k])==8 and len(R.get(k,{}))>=8]; print('lists',len(L)); W=sorted(B[L[0]])
def top(k,K): return sorted(W,key=lambda w:-B[k][w])[:K]
for g,s in (('true and known',[k for k in L if k[1]=='true' and 'slow' not in k[0]]),('copies and slow',[k for k in L if k[1]!='true' or 'slow' in k[0]])):
    for K in (1,2,3,4):
        hit=[max(R[k][w] for w in top(k,K))==max(R[k][w] for w in W) for k in s]; loss=np.array([max(R[k][w] for w in W)-max(R[k][w] for w in top(k,K)) for k in s]); ch=np.array([max(R[k][w] for w in W)-np.mean([max(R[k][w] for w in np.random.default_rng(i).permutation(W)[:K]) for i in range(200)]) for k in s])
        print(f'{g}, {len(s)} lists, best {K} of 8: best width among them {np.mean(hit):.0%}; score lost mean {loss.mean():.3f}, most {loss.max():.3f}; with {K} widths at random mean {ch.mean():.3f}')
for S in ('5','7b','16'):
    c=[k for k in L if k[0]==S and k[1]!='true']; t=(S,'true',0); kn=[k for k in L if k[0].startswith(S+'-known')]
    if t not in L: continue
    for K in (1,2,3,4,8): q=lambda k:max(R[k][w] for w in top(k,K)); h=max(map(q,c)); print(f'season {S}, best {K}: {q(t):.3f} against {h:.3f} of {len(c)} copies, lead {q(t)-h:+.3f}, as high {sum(q(k)>=q(t) for k in c)}; known pictures above the copies {sum(q(k)>h for k in kn)} of {len(kn)}')
