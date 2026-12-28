import sys,re;sys.path.insert(0,'/tmp/work/hunt/creator')
from lib import *; import numpy as np
D={}
for i in range(3):
    for l in open(S+f'creator/pr{i}.txt',errors='replace'):
        p=l.rstrip('\n').split('|',3)
        if len(p)>3:
            m=re.findall(r'codec_name=aac.*?duration=([\d.]+)',p[3]); D[p[0]]=(int(p[1]),float(m[0]) if m else np.nan)
T={}
for s in(3,4,5,7,13,16,17):
    v=by[s][1:]; pv=by[s][:-1]; g=np.array([b['t']-a['t'] for a,b in zip(pv,v)],float); c=np.array([r['c'] for r in v]); p=np.array([r['c'] for r in pv]); loc=np.array([np.median(g[max(0,i-50):i+50]) for i in range(len(g))]); x=g-loc; o=(c!='*')&(p!='*')&(g<30)
    L=[k for k in AL if (o&(c==k)).any()]; w=np.array([x[o&(c==k)].mean() for k in L]); wp=np.array([x[o&(p==k)].mean() for k in L]); n=np.array([(o&(c==k)).sum() for k in L]); mu=x[o].mean()
    sz=np.array([np.nanmedian([D[r['youtube_id']][0] for r in v if r['c']==k and r['youtube_id'] in D]) for k in L]); du=np.array([np.nanmedian([D[r['youtube_id']][1] for r in v if r['c']==k and r['youtube_id'] in D]) for k in L])
    print(s,'chi2',round(((w-mu)**2*n/x[o].var()).sum(),1),'dof',len(L)-1,'| corr of mean gap with audio seconds',round(np.corrcoef(w,du)[0,1],2),'with size',round(np.corrcoef(w,sz)[0,1],2),'| audio s range',du.min(),du.max(), '| prev-letter chi2',round(((wp-mu)**2*n/x[o].var()).sum(),1)); T[s]=dict(zip(L,w))
print('letter effect repeat between seasons', [(a,b,round(np.corrcoef([T[a][k] for k in T[a] if k in T[b]],[T[b][k] for k in T[a] if k in T[b]])[0,1],2)) for a in T for b in T if a<b])
for k in 'A8PT*': print(k,[D[r['youtube_id']] for r in by[16] if r['c']==k and r['youtube_id'] in D][:2])
import json,pickle
seg=json.load(open('PROJECT_FOLDER/viewer/review/segments.json')); items=seg if isinstance(seg,list) else list(seg.items())
print(type(seg),items[:3])
def ln(e):
    if isinstance(e,dict): return e.get('length',e.get('dur',e.get('end',0)-e.get('start',0)))
    if isinstance(e,(list,tuple)): 
        q=e[-1]; return q if isinstance(q,(int,float)) else (q[-1] if isinstance(q,list) else ln(q))
le=dict(zip(AL,[ln(e) for e in items])); print(le)
x=np.load('/tmp/work/ph/x.npy')
for s in(16,17):
    print(s,'gap excess (s) by letter',{k:round(float(v),2) for k,v in sorted(T[s].items(),key=lambda t:t[1])}); ks=list(T[s]); print('  corr with spoken clip length',round(np.corrcoef([T[s][k] for k in ks],[float(le[k]) for k in ks])[0,1],2))
