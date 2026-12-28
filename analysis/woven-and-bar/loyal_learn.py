"""L1b: the same question with a program that learns from made cases.  python -uB loyal_learn.py > loyal_learn.txt"""
from loyal_lib import *
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import GroupKFold
def move(x,y,m=8):
    "likeness in place, and the best at sideways moves up to m, mean of the colors"
    r=[]
    for d in range(-m,m+1):
        a,b=(x[:,d:],y[:,:y.shape[1]-d]) if d>=0 else (x[:,:d],y[:,-d:]); a=a-a.mean((0,1)); b=b-b.mean((0,1)); r.append(((a*b).mean((0,1))/np.sqrt(a.var((0,1))*b.var((0,1))+1)).mean())
    return [r[m],max(r),min(r),abs(int(np.argmax(r))-m)]
def borders(a):
    e=(np.abs(np.diff(a,axis=1))>100).astype(np.float32); p=e.mean((0,1)); o=[]
    for d in (1,2,3,4,5):
        r=[]
        for m in range(-8,9):
            x,y=(e[:-d,m:],e[d:,:e.shape[1]-m]) if m>=0 else (e[:-d,:m],e[d:,-m:]); r.append(float(((x*y).mean((0,1))/(x.mean((0,1))*y.mean((0,1))+1e-3)).mean()))
        o+=[r[8],max(r),float(np.mean(r))]
    return o
def figures(a):
    u,v=(spec(t) for t in UV(a)); f=[]
    for b in range(5):
        x,y=(t[:,:,3*b:3*b+3] for t in (u,v)); f+=[np.linalg.norm(y)/(np.linalg.norm(x)+1)]; z=np.concatenate([x/(np.sqrt((abs(x)**2).mean((0,1,2)))+1),y/(np.sqrt((abs(y)**2).mean((0,1,2)))+1)],-1).reshape(-1,6)
        w=np.sort(np.linalg.eigvalsh(z.conj().T@z))[::-1]; f+=list(w/w.sum()); f+=[canon(x,y)]
    for s in (2,4,8): f+=move(gaussian_filter(a[::2],(s/2,s,0)),gaussian_filter(a[1::2],(s/2,s,0)))
    return f+borders(a)
def learn(X,y): return RandomForestClassifier(500,min_samples_leaf=3,class_weight="balanced",random_state=0,n_jobs=1).fit(X,y)
if __name__=="__main__":
    rng=np.random.default_rng(77); P={k:v for k,v in {**held(),**docs()}.items() if min(v.shape[:2])>=128 and "LOYAL" not in k.upper()}; t=like(Q); D=[]; N=200; names=list(P); fold=dict(zip(names,rng.permutation(len(names))%5))
    # the folds are fixed first; a weave of two takes both from one fold, so that neither is known
    for kind in ("two","tints","fields"):
        n=tried=0
        while n<N and tried<30000:
            g=int(rng.integers(5)); a,*_,k=make(kind,{q:P[q] for q in names if fold[q]==g},rng); tried+=1
            if (np.abs(like(a)-t)<=.1).all(): D.append((kind,g,figures(a),figures(a[:64]),figures(a[64:]))); n+=1
        print(kind,"kept",n,"of",tried,flush=True)
    kind=np.array([d[0] for d in D]); y=(kind=="two").astype(int); g=np.array([d[1] for d in D]); X=[np.array([d[i] for d in D]) for i in (2,3,4)]
    ps=[]
    for j,nm in enumerate(("whole quarter","upper 64 rows","lower 64 rows")):
        p=np.zeros(len(y))
        for f in range(5): p[g==f]=learn(X[j][g!=f],y[g!=f]).predict_proba(X[j][g==f])[:,1]
        r=(p>=.5)==y; s=np.maximum(p,1-p)>=.8; ps.append(p)
        print("%s: right, two %.3f, one %.3f (tints %.3f, fields %.3f), evenly weighted %.3f; surely called %.2f of cases, right among them %.3f"%(nm,r[y==1].mean(),r[y==0].mean(),r[kind=="tints"].mean(),r[kind=="fields"].mean(),(r[y==1].mean()+r[y==0].mean())/2,s.mean(),r[s].mean() if s.any() else 0))
    F=learn(X[0],y); H=learn(np.r_[X[1],X[2]],np.r_[y,y]); q=F.predict_proba([figures(Q)])[0,1]; hh=[H.predict_proba([figures(x)])[0,1] for x in (Q[:64],Q[64:])]
    print("TOP LEFT: chance given to two pictures %.2f; upper 64 rows %.2f, lower %.2f"%(q,*hh)); print("   share of made cases with as much or more: two %.2f, tints %.2f, fields %.2f"%tuple((ps[0][kind==k]>=q).mean() for k in ("two","tints","fields")))
    fx=np.array(figures(Q)); z=(X[0]-X[0].mean(0))/(X[0].std(0)+1e-6); zq=(fx-X[0].mean(0))/(X[0].std(0)+1e-6); near_=lambda v,M:np.sort(np.sqrt(((M-v)**2).mean(1)))[:5].mean(); dq=near_(zq,z); ds=[near_(z[i],np.delete(z,i,0)) for i in range(len(z))]; print("   is it like the made cases at all? mean distance to the 5 nearest %.2f; share of made cases as far: %.3f"%(dq,np.mean(np.array(ds)>=dq)))
    nm=[f"fineness {b+1}: {c}" for b in range(5) for c in ("difference/sum","size 1","size 2","size 3","size 4","size 5","size 6","canonical")]+[f"smoothed {s}: {c}" for s in (2,4,8) for c in ("in place","best","least","move")]+[f"borders {d} apart: {c}" for d in range(1,6) for c in ("in place","best","mean")]
    for i in np.argsort(-F.feature_importances_)[:8]: print("   weight %.3f  %-28s top left %.3f; two %.3f, tints %.3f, fields %.3f (medians)"%(F.feature_importances_[i],nm[i],fx[i],*[np.median(X[0][kind==k,i]) for k in ("two","tints","fields")]))
    Fo=held(); a=np.concatenate([Fo["FOND bands"],Fo["FOND lines"]],1); b=np.asarray(np.load("analysis/shared-sources/set.npz")["FOND bands"]); print("   FOND bands and lines, 128 rows: sizes",Fo["FOND bands"].shape,Fo["FOND lines"].shape)
    w=[]
    for _ in range(20):
        i,j=rng.integers(0,100),rng.integers(0,24); x,yy=(Fo[k].swapaxes(0,1)[j:j+64,i:i+128] for k in ("FOND bands","FOND lines")); m=np.empty((128,128,3),np.float32); m[::2]=x; m[1::2]=yy; w.append([F.predict_proba([figures(c)])[0,1] for c in (m,sharpen(m,rng))])
    print("   FOND's two pictures in alternate lines, 20 places: median chance for two pictures %.2f as it is, %.2f sharpened"%tuple(np.median(w,0)))
