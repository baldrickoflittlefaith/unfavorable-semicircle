"""season.py NET SEASON WIDTH layout|copies|widths : see CHECKS.txt"""
from cases import *; from method import *; import time
import st; src=open('analysis/straighten/scrambled.py').read(); exec(src[src.index('def shuffled'):src.index('def run(')])
def pairs(x,p,W,test):       # as in analysis/straighten/final.py
    at=np.full(p.max()+1,-1); at[p]=np.arange(len(p)); i=np.flatnonzero(test)
    def d(o): q=p[i]-W+o; r=np.full(len(i),np.nan); v=np.where((q>=0)&(q<p[i]),at[np.clip(q,0,len(at)-1)],-1); z=v>=0; r[z]=abs(x[i[z]]-x[v[z]]).sum(1); return r
    a=d(0); B=np.array([d(o) for o in OFF]); c=(~np.isnan(B)).sum(0); b=np.where(c>0,np.nansum(B,0)/np.maximum(c,1),np.nan); ok=~np.isnan(a)&~np.isnan(b); return i[ok],a[ok],b[ok]
def bits(net,x,W,seed,P=48,hid=None):
    """log2 evidence of width W against no rows, no layout chosen; the same yardstick (rows of 100) for every width"""
    _,e,r,_=sweep(net,x,W,P=P,seed=seed,hid=hid); _,_,Y,V=packed(x,hid); return e+float((alone(net,Y,V,W).sum()-alone(net,Y,V,100).sum())/np.log(2)),float(r.mean())
if __name__=='__main__':
    f,S,W,what=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4]; net=getnet(f); x,t,names=st.season(S); x=np.ascontiguousarray(x,np.float32); n=len(x); z=np.arange(n); os.makedirs(T2+'/out',exist_ok=True)
    if what=='layout':
        s=time.time(); p,A,d=everything(net,x,W); c=certainty(p,A,W); L=p[-1]+1-n; print(f'season {S}, {n} videos, {W} wide: {L} empty places ({L/(n+L):.0%}); expected share of right pairs {np.nanmean(c):.2f}; lost in the {len(d["samples"])} layouts {np.percentile(d["samples"][:,-1]-d["samples"][:,0]+1-n,[5,50,95]).astype(int).tolist()}; {time.time()-s:.0f}s',flush=True)
        H=np.full((n,2),np.nan); P_=[]
        for k in range(5): hid=z%5==k; q,_,_=everything(net,x,W,hid=hid,seed=10+k); i,u,v=pairs(x,q,W,hid); H[i,0]=u; H[i,1]=v; P_.append(q); print(f'  fold {k}: {1-u.sum()/v.sum():.3f}',flush=True)
        sc=lambda m:1-np.nansum(H[m,0])/np.nansum(H[m,1]); print(f'hidden score, five folds: {sc(z>=0):.3f}; first half {sc(z<n//2):.3f}, second half {sc(z>=n//2):.3f}'+(f'; before 2,600 {sc(z<2600):.3f}, from 2,600 {sc(z>=2600):.3f}' if S=='17' else '')+(f'; before 2,502 {sc(z<2502):.3f}, from 2,502 {sc(z>=2502):.3f}' if S=='16' else ''),flush=True)
        for a,b in [(k*n//10,(k+1)*n//10) for k in range(10)]: print(f'  videos {a} to {b-1}: empty {(p[b-1]-p[a]+1-(b-a))/(p[b-1]-p[a]+1):.0%}, expected right pairs {np.nanmean(c[a:b]):.2f}, hidden {sc((z>=a)&(z<b)):.3f}')
        np.savez_compressed(f'{T2}/out/{S}-{W}.npz',pos=p,cer=c,hs=H,samples=d['samples'],folds=np.stack(P_),x=x,t=t,num=[v[0] for v in names],vid=[v[1] for v in names])
    elif what=='copies':
        hid=z%5==2; print(f'season {S}, {W} wide, fold 2: hidden score as it stands | new method | empty places | expected right pairs')
        for nm,mk in (('true order',lambda x,r:x),('pieces',pieces),('shuffled',shuffled)):
            for sd in range(1,2 if nm=='true order' else 6):
                y=np.ascontiguousarray(mk(x,np.random.default_rng(sd)),np.float32); p,A,d=everything(net,y,W,hid=hid,seed=sd); print(f'  {nm} {sd}: {straight(y,z,W,hid):.3f} | {straight(y,p,W,hid):.3f} | {p[-1]+1-n} | {np.nanmean(certainty(p,A,W)):.2f}',flush=True)
                np.savez_compressed(f'{T2}/out/{S}-{W}-{nm.replace(" ","-")}-{sd}.npz',pos=p,x=y,cer=certainty(p,A,W))
    else:
        R_={}; parts=[('whole',0,n),('first half',0,n//2),('second half',n//2,n)] if n>1000 else [('whole',0,n)]; Ws=range(60,164,4) if n>3000 else range(20,100,4) if n>500 else range(12,60,3)
        for nm,a,b in parts:
            r={w:max(bits(net,x[a:b],w,sd) for sd in (1,2)) for w in Ws}; m=max(r,key=lambda w:r[w][0]); print(f'season {S} {nm}: best {m}; width:bits/mean loss rate',' '.join(f'{w}:{v[0]:.0f}/{v[1]:.2f}' for w,v in r.items()),flush=True)
