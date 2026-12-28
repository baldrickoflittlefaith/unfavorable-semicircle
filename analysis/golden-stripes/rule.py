"The frozen rule, its refits, luck, and the other panels.   python -B analysis/golden-stripes/rule.py PICS.npz"
from common import *
from sklearn.linear_model import LogisticRegression
def lev(v): return np.clip(np.floor((v-128)/64+.5),0,2).astype(int)
def rule(M): a=lev(M[...,1]); u=lev(M[...,2]+(M[...,1]-M[...,0])/2)>0; return np.where(a==0,0,np.where(a==1,np.where(u,2,1),np.where(u,4,3)))
def score(p,l,use):
    m=use&(l>=0); hole=(l==0)&(p>0); return (p[m]==l[m]).mean(), (p[m&(l>0)]==l[m&(l>0)]).mean(), (p[m&(l==0)&(p==0)]==0).sum(), hole[m].sum(), (m&(p>0)).sum()
main=(Y<364)[:,None]&np.ones(len(XS),bool); src=lambda dy,mir=1,k=0: D[Y+dy][:,(1152-XS+k) if mir else XS+k]
P=rule(src(0)); s=score(P,lab,main)
print("FROZEN RULE, rows 173-363: all places %.4f right; lit places, colour %.4f right; holes %d of %d places that should be lit (%.3f)"%(s[0],s[1],s[3],s[4],s[3]/s[4]))
print("rows: GOLDEN, columns: the rule",NAMES); print(np.array([[(main&(lab==i)&(P==j)).sum() for j in range(5)] for i in range(5)]))
print("commonest colour alone, lit places: %.4f"%(np.bincount(lab[main&(lab>0)]).max()/(main&(lab>0)).sum()))
dys=[d for d in range(-170,768-376+1) if abs(d)>=10]
for mir in (1,0):
    z=np.array([score(rule(src(d,mir)),lab,main)[:2] for d in dys]); p=score(rule(src(0,mir)),lab,main); print("%s: in place %.4f all, %.4f colour of lit | %d slides: best %.4f, %.4f, middle %.4f, %.4f"%("mirrored" if mir else "not mirrored",p[0],p[1],len(dys),*z.max(0),*np.median(z,0)))
print("near rows:",{d:round(score(rule(src(d)),lab,main)[1],3) for d in (-2,-1,0,1,2)},"near columns:",{k:round(score(rule(src(0,1,k)),lab,main)[1],3) for k in (-4,-2,-1,0,1,2)})
m=main&(lab>0)&(P>0); err=m&(P!=lab); M=src(0); u=M[...,2]+(M[...,1]-M[...,0])/2; gap=np.minimum(np.minimum(abs(M[...,1]-159.5),abs(M[...,1]-223.5)),abs(u-159.5)); print("wrong colours %d; within 4 levels of a step: %d; more than 10 away: %d (of %d places that far away)"%(err.sum(),(err&(gap<=4)).sum(),(err&(gap>10)).sum(),(m&(gap>10)).sum()))
print("video GOLDEN instead of the 2022 one: colour of lit places %.4f"%(lambda l:score(P,l,main)[1])((lambda q:np.where(np.abs(q[:,:,None]-COL).max(3).min(2)<=16,np.abs(q[:,:,None]-COL).max(3).argmin(2),-1))(Z["GOLDEN"][Y][:,XS].astype(int))))
def refit(M,tr):
    g=M[...,1]; ok=main&(lab>=0); t=tr[:,None]&ok; lv=np.arange(100,250)
    t1=lv[np.argmax([((g[t]>=v)==(lab[t]>0)).mean() for v in lv])]; h=t&(lab>0); t2=lv[np.argmax([((g[h]>=v)==(lab[h]>2)).mean() for v in lv])]
    if len(set(np.isin(lab[h],(2,4))))<2: return None
    c=LogisticRegression(C=1e3,max_iter=2000).fit(M[h],np.isin(lab[h],(2,4))); w=c.coef_[0]; uu=c.predict(M.reshape(-1,3)).reshape(g.shape); p=np.where(g<t1,0,np.where(g<t2,np.where(uu,2,1),np.where(uu,4,3)))
    return p,(t1,t2,np.round(w/w[2],2).tolist(),round(-c.intercept_[0]/w[2],1))
print("REFIT on half the rows, tested on the other half (colour of lit places; all places)")
for n,sp in SPL.items():
    for w,tr in (("first half",sp),("second half",~sp)):
        p,par=refit(src(0),tr); te=main&~tr[:,None]; s=score(p,lab,te); f=score(P,lab,te); z=[]
        for d in dys[::4]: r=refit(src(d),tr); z.append(score(r[0],lab,te)[:2])
        r=refit(src(0,0),tr); s0=score(r[0],lab,te); z=np.array(z); print("  ",n,w,"| fitted levels",par,"| %.4f; %.4f | frozen rule there %.4f | %d refitted slides best %.4f; %.4f, middle %.4f; %.4f | not mirrored %.4f; %.4f"%(s[1],s[0],f[1],len(z),*z.max(0)[::-1],*np.median(z,0)[::-1],s0[1],s0[0]))
print("ROW MIX: middle over rows of half the summed difference of colour shares (lit places only), in place %.3f"%np.median([.5*np.abs(np.bincount(P[i][(lab[i]>0)&(P[i]>0)],minlength=5)-np.bincount(lab[i][(lab[i]>0)&(P[i]>0)],minlength=5)).sum()/max(1,((lab[i]>0)&(P[i]>0)).sum()) for i in np.flatnonzero(lit&(Y<364))]))
print("ROWS 365-375: row, share the rule calls lit, share black, dark red, other in GOLDEN"); 
for i in range(96,102): print("  ",Y[i],"%.2f | %.2f %.2f %.2f"%((P[i]>0).mean(),(lab[i]==0).mean(),(lab[i]==1).mean(),(lab[i]<0).mean()))
R=np.arange(1,172,2); p=rule(D[R][:,1152-XS]); print("ROWS 1-171: the rule calls %d of %d places lit"%((p>0).sum(),p.size))
print("OTHER PANELS: likeness of lit with a>0; dark red with the rule's dark red")
def like(a,b): return np.corrcoef(a.ravel()*1.,b.ravel()*1.)[0,1] if a.std() and b.std() else 0
for n,y0,y1,x0,x1 in (("top right (known)",1,364,387,768),("top left",1,376,1,384),("bottom left",387,674,1,384),("bottom right",387,674,387,768),("strip",677,769,1,768)):
    ys=np.arange(y0,y1,2); xs=np.arange(x0,x1,2); q=G[ys][:,xs]; l=q.max(2)>24; r=np.abs(q-COL[1]).max(2)<=1
    for w,X in (("mirrored in the panel",{"top left":384,"bottom left":384,"strip":768}.get(n,1152)-xs),("mirrored in the whole picture",768-xs),("not mirrored",xs)):
        f=lambda d:(lambda v:(like(l,v>0),like(r,np.isin(v,(1,2)))))(rule(D[ys+d][:,X])); a=f(0); z=np.array([f(d) for d in range(-ys[0],769-ys[-1]) if abs(d)>=10]); print("  ",n,"|",w,"| lit %.3f (best of %d slides %.3f) | dark red %.3f (%.3f)"%(a[0],len(z),z[:,0].max(),a[1],z[:,1].max()))
