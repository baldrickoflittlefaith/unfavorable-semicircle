"""final.py SEASON draw|scrambled WIDTH : the final rule. Both programs place the season; windows of 500 videos that lost less than THR by the new one take the old program's gaps, the others the new one's."""
import sys;sys.path.insert(0,'analysis/straighten')
import st; from st import *
os.environ['TIMES_TMP']=TMP; sys.path.insert(0,'analysis/season-times'); import common as C2
src=open(H+'/scrambled.py').read(); exec(src[src.index('def shuffled'):src.index('def run(')])
THR=float(open(H+'/threshold.txt').read().split()[0])
def both(x,W,hid=None,seed=1):
    """positions by the rule, by the new, by the old; which videos the old program placed; bits"""
    x=np.ascontiguousarray(x,np.float32); n=len(x); st.MODEL='deepnarrow'; pn,gain,rate,_=layout(x,W,hid,seed=seed); h=np.zeros(n,bool) if hid is None else hid
    go=C2.fit(x.astype(float),W,None,h,G=min(3500,int(n*1.2)+50)).astype(int); po=np.arange(n)+go-go[0]; rn=np.diff(np.r_[pn[0]-1,pn])-1; ro=np.diff(np.r_[po[0]-1,po])-1
    k=max(1,round(n/500)); e=np.linspace(0,n,k+1).astype(int); low=np.zeros(n,bool)
    for a,b in zip(e,e[1:]): low[a:b]=rn[a:b].sum()/(rn[a:b].sum()+b-a)<THR
    r=np.where(low,ro,rn); r[0]=0; return np.cumsum(r+1)-1,pn-pn[0],po,low,gain,rate
def pairs(x,p,W,test):
    at=np.full(p.max()+1,-1); at[p]=np.arange(len(p)); i=np.flatnonzero(test)
    def d(o): q=p[i]-W+o; r=np.full(len(i),np.nan); v=np.where((q>=0)&(q<p[i]),at[np.clip(q,0,len(at)-1)],-1); z=v>=0; r[z]=abs(x[i[z]]-x[v[z]]).sum(1); return r
    a=d(0); B=np.array([d(o) for o in OFF]); c=(~np.isnan(B)).sum(0); b=np.where(c>0,np.nansum(B,0)/np.maximum(c,1),np.nan); ok=~np.isnan(a)&~np.isnan(b); return i[ok],a[ok],b[ok]
if __name__=='__main__':
    S,what,W=sys.argv[1],sys.argv[2],int(sys.argv[3]); x,t,names=season(S); n=len(x); z=np.arange(n)
    if what=='draw':
        p,pn,po,low,gain,rate=both(x,W); lost=lambda q:int(q[-1]-q[0]-n+1); e=np.flatnonzero(np.diff(low.astype(int)))+1; parts=list(zip(np.r_[0,e],np.r_[e,n]))
        print(f'season {S}, {W} wide: {gain:.0f} bits, rate {rate:.3f}; lost by the rule {lost(p)}, new program {lost(pn)}, old program {lost(po)}; threshold {THR}')
        bg=density(x); st.MODEL='deepnarrow'; O=[place(*o[-1]) for o,_,_,_ in many(lambda sd:draw(x,W,gaps_of(pn),D=2,bg=bg,rate=rate,moves=100000,rounds=20,keep=5,heat=1.6,seed=sd),[(k,) for k in (1,2,3,4)])]
        mix=lambda q:np.cumsum(np.where(low,np.diff(np.r_[p[0]-1,p])-1,np.diff(np.r_[q[0]-1,q])-1)+1)-1; ON=[q-q[0] for q in O]; O=[mix(q) for q in O]; hs={k:np.full((n,2),np.nan) for k in ('rule','new','old')}
        for f_ in range(5):
            hid=z%5==f_; a,b,c,_,_,_=both(x,W,hid,seed=10+f_); O.append(a); ON.append(b)
            for k,q in (('rule',a),('new',b),('old',c)): i,u,v=pairs(x,q,W,hid); hs[k][i,0]=u; hs[k][i,1]=v
        sc=lambda k,s:1-np.nansum(hs[k][s,0])/np.nansum(hs[k][s,1])
        print(f'hidden straightness, whole: rule {sc("rule",z>=0):.3f}, new {sc("new",z>=0):.3f}, old {sc("old",z>=0):.3f}, as posted (best order) {straight(x,z,W,z>=0):.3f}')
        for a,b in parts+[(0,n//2),(n//2,n)]+([(0,2600),(2600,n)] if S=='17' else []): s=(z>=a)&(z<b); r=np.diff(np.r_[-1,p])[s]-1; print(f'  videos {a} to {b-1}, drawn by the {"old" if low[a:b].all() else "new" if not low[a:b].any() else "mixed"} program: lost {r.sum()} ({r.sum()/(r.sum()+b-a):.0%}); hidden: rule {sc("rule",s):.3f}, new {sc("new",s):.3f}, old {sc("old",s):.3f}')
        i,a,c=agree(p,O,W); cer=np.full(n,np.nan); cer[i]=c; cer3=np.full(n,np.nan); cer3[i]=agree(p,O,W,3)[2]; print(f'pairs kept in 80% of nine other layouts: within 1 {(c>=.8).mean():.0%}, within 3 {(cer3[i]>=.8).mean():.0%}')
        i_,_,c_=agree(pn,ON,W); cn=np.full(n,np.nan); cn[i_]=c_; cn3=np.full(n,np.nan); cn3[i_]=agree(pn,ON,W,3)[2]; print(f'new program alone: pairs kept in 80% of nine other layouts: within 1 {(c_>=.8).mean():.0%}, within 3 {(cn3[i_]>=.8).mean():.0%}')
        y=shuffle(x,30,np.random.default_rng(9)); sp=both(y,W)[0]
        # the old program alone: how steady it is, over five hidden fifths and four other settings
        nb=np.zeros(n,bool); Q_=[np.arange(n)+C2.fit(x.astype(float),W,None,z%5==f_,G=min(3500,int(n*1.2)+50)).astype(int) for f_ in range(5)]+[np.arange(n)+C2.fit(x.astype(float),W,None,nb,G=min(3500,int(n*1.2)+50),m=a_,q=b_).astype(int) for a_,b_ in ((.1,.03),(.3,.03),(.15,.015),(.15,.06))]
        i,a,c=agree(po,Q_,W); co_=np.full(n,np.nan); co_[i]=c; co3=np.full(n,np.nan); co3[i]=agree(po,Q_,W,3)[2]; print(f'old program alone, better order: pairs kept in 80% of nine other layouts: within 1 {(c>=.8).mean():.0%}, within 3 {(co3[i]>=.8).mean():.0%}')
        np.savez_compressed(f'{TMP}/layout-{S}-{W}-new.npz',pos=pn,low=np.zeros(n,bool),cer=cn,cer3=cn3,hs=hs['new'],x=x,t=t,num=[v[0] for v in names],vid=[v[1] for v in names],shx=y,shp=both(y,W)[1])
        np.savez_compressed(f'{TMP}/layout-{S}-{W}-old.npz',pos=po,low=np.ones(n,bool),cer=co_,cer3=co3,hs=hs['old'],x=x,t=t,num=[v[0] for v in names],vid=[v[1] for v in names],shx=y,shp=both(y,W)[2])
        np.savez_compressed(f'{TMP}/layout-{S}-{W}.npz',pos=p,low=low,cer=cer,cer3=cer3,hs=hs['rule'],x=x,t=t,num=[v[0] for v in names],vid=[v[1] for v in names],shx=y,shp=sp)
    else:
        print(f'season {S}, {W} wide: hidden score as it stands | by the rule; new; old | lost; bits'); T=[]; hid=z%5==2
        for nm,mk in (('true order',lambda x,r:x),('shuffled',shuffled),('pieces',pieces)):
            for sd in range(1,2 if nm=='true order' else 6):
                y=np.ascontiguousarray(mk(x,np.random.default_rng(sd)),np.float32); p,pn,po,low,g,_=both(y,W,hid,seed=sd); h=[straight(y,q,W,hid) for q in (p,pn,po)]; T.append((nm,h[0],g,int(p[-1]-n+1))); print(f'  {nm} {sd}: {straight(y,z,W,hid):.2f} | {h[0]:.3f}; {h[1]:.3f}; {h[2]:.3f} | {T[-1][3]}; {g:.0f}',flush=True)
        t=T[0]; c=T[1:]; pc=[v[1] for v in c if v[0]=='pieces']; ok=t[1]>max(v[1] for v in c) and t[1]>=max(pc)+.1 and t[2]>max(v[2] for v in c); print(f'MARK D: {"passed" if ok else "FAILED"}. true order {t[1]:.3f}, pieces {min(pc):.3f} to {max(pc):.3f}, shuffled to {max(v[1] for v in c if v[0]=="shuffled"):.3f}; evidence {t[2]:.0f} against {max(v[2] for v in c):.0f}; lost {t[3]} against {min(v[3] for v in c)} to {max(v[3] for v in c)}')
