"""scrambled.py SEASON WIDTH | known : the same steps on scrambled copies of a season, or on a known picture with videos taken out. Marks D and E in CHECKS.txt."""
import sys;sys.path.insert(0,'analysis/straighten')
from st import *
def shuffled(x,r): return x[r.permutation(len(x))]
def pieces(x,r):       # as in analysis/missing-page/controls.py
    c=[0]
    while c[-1]<len(x): c.append(c[-1]+int(r.integers(20,61)))
    p=[x[a:b] for a,b in zip(c,c[1:])]; return np.concatenate([p[i] for i in r.permutation(len(p))])
OFF=[o for o in range(-12,13) if abs(o)>=6]
def straight(x,p,W,test):
    at=np.full(p.max()+1,-1); at[p]=np.arange(len(p)); i=np.flatnonzero(test)
    def d(o): q=p[i]-W+o; r=np.full(len(i),np.nan); v=np.where((q>=0)&(q<p[i]),at[np.clip(q,0,len(at)-1)],-1); z=v>=0; r[z]=abs(x[i[z]]-x[v[z]]).sum(1); return r
    a=d(0); B=np.array([d(o) for o in OFF]); c=(~np.isnan(B)).sum(0); b=np.where(c>0,np.nansum(B,0)/np.maximum(c,1),np.nan); ok=~np.isnan(a)&~np.isnan(b); return 1-a[ok].sum()/b[ok].sum()
def run(x,W,seed=1):
    x=np.ascontiguousarray(x,np.float32); n=len(x); hid=np.arange(n)%5==2; p,gain,_,_=layout(x,W,hid,seed=seed)
    return p,straight(x,np.arange(n),W,hid),straight(x,p,W,hid),straight(x,p,W,~hid),gain,int(p[-1]-p[0]-n+1)
if sys.argv[1]=='known':
    from PIL import Image
    im=Image.open('sources/community-wiki/docs/june_22_brill_composite.jpg').convert('RGB'); K=np.asarray(im.crop((0,0,im.width,im.width*6//10)).resize((100,60),Image.BOX)).astype(np.float32).reshape(-1,3)
    for share in (0,.1,.3):
        for seed in range(1,2 if share==0 else 6):
            r=np.random.default_rng(seed); keep=np.sort(r.permutation(6000)[:round(6000*(1-share))]); y=K[keep]; p,a,h,f_,g,l=run(y,100); d=abs(p-p[0]-(keep-keep[0])); hid=np.arange(len(y))%5==2
            print(f'taken out {share:.0%}, seed {seed}: missing {keep[-1]-keep[0]+1-len(y)}, placed {l}; within 1 place {(d<=1).mean():.0%}, within 5 {(d<=5).mean():.0%}, middle error {np.median(d):.0f}; upright {up(p,keep,100,100)}; hidden score as left {a:.2f}, new layout {h:.2f}, true gaps {straight(y,keep,100,hid):.2f}',flush=True)
else:
    S,W=sys.argv[1],int(sys.argv[2]); x,_,_=season(S); print(f'season {S}, {W} wide: hidden score as it stands | new layout: hidden, seen; gaps; evidence in bits'); T=[]
    for nm,mk in (('true order',lambda x,r:x),('shuffled',shuffled),('pieces',pieces)):
        for seed in range(1,2 if nm=='true order' else 6):
            _,a,h,f_,g,l=run(mk(x,np.random.default_rng(seed)),W); T.append((nm,h,g,l)); print(f'  {nm} {seed}: {a:.2f} | {h:.3f}, {f_:.3f}; {l}; {g:.0f}',flush=True)
    t=T[0]; c=T[1:]; pc=[v[1] for v in c if v[0]=='pieces']; ok=t[1]>max(v[1] for v in c) and t[1]>=max(pc)+.1 and t[2]>max(v[2] for v in c); print(f'MARK D: {"passed" if ok else "FAILED"}. true order {t[1]:.3f}, pieces {min(pc):.3f} to {max(pc):.3f}, shuffled to {max(v[1] for v in c if v[0]=="shuffled"):.3f}; evidence {t[2]:.0f} against {max(v[2] for v in c):.0f}; gaps {t[3]} against {min(v[3] for v in c)} to {max(v[3] for v in c)}')
