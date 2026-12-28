"""Season 17: the old picture row by row against the new layout, for the same videos, and what each explanation of a tear predicts."""
import sys;sys.path.insert(0,'analysis/straighten')
from st import *
src=open(H+'/scrambled.py').read(); exec(src[src.index('OFF='):src.index('def run(')])
W=int(sys.argv[1]); OLD='-old' if 'old' in sys.argv else ''; z=np.load(f'{TMP}/layout-17-{W}{OLD}.npz'); xf,tf,nf=season(17,'file'); g=np.load('analysis/layout/kept/s17_W100.npz')['g0']; n=len(xf); po=np.arange(n)+g; ix={v:k for k,v in enumerate(z['vid'])}; k=np.array([ix[v[1]] for v in nf]); pn=z['pos'][k].astype(int); hs=z['hs'][k]
late=abs(tf[:,0]-(tf[:,1]-4))>20; moved=abs(k-np.arange(n))>=3; run=np.diff(np.r_[-1,z['pos']])-1; run[0]=0; go=np.diff(np.r_[-1,po])-1; go[0]=0
print('row of the old picture | straightness: old (fitted), new (hidden) | lost before these videos: old, new | videos whose clocks differ by over 20 s | placed 3 or more elsewhere by the better order')
R=[]
for r in range(po.max()//100+1):
    t=po//100==r; a=straight(xf,po,100,t) if r else np.nan; h=hs[t]; h=h[~np.isnan(h[:,0])]; b=1-h[:,0].sum()/h[:,1].sum() if len(h) else np.nan; R.append((a,b,go[t].sum(),run[k[t]].sum(),late[t].mean(),moved[t].mean())); print(f'{r:3} | {a:5.2f} {b:5.2f} | {go[t].sum():3} {run[k[t]].sum():3} | {late[t].mean():.0%} | {moved[t].mean():.0%}')
R=np.array(R); q=R[1:]; bad=q[:,0]<.3; print('old rows below 0.3:',(np.flatnonzero(bad)+1).tolist()); print('in them: newly found losses a row %.0f, late clocks %.0f%%, moved %.0f%%; in the other rows: %.0f, %.0f%%, %.0f%%'%(q[bad,3].mean(),100*q[bad,4].mean(),100*q[bad,5].mean(),q[~bad,3].mean(),100*q[~bad,4].mean(),100*q[~bad,5].mean()))
