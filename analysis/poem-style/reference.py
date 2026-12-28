"""Builds the reference: word-run counts, word vectors, word classes. Holds no text of the classes and none a generator was trained on. Writes OUT/ref.pkl"""
import sys,os,pickle; sys.dont_write_bytecode=True; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from collections import Counter
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import svds
from sklearn.cluster import KMeans
from texts import *
FUNC=set("""a an the this that these those my your his her its our their thy thine mine i me we us you he him she it they them thou thee ye who whom whose which what where when why how
and or but nor so yet for if then than as while though although because until till since unless whether of in on at by to from with without into onto upon over under above below beneath between among through
across against along around about after before behind beside beyond during near off out up down toward towards within is am are was were be been being has have had having do does did done will would shall should can could may might must
not no never ever only just all any some each every both either neither such own same other another one more most much many few there here now too very also again still already soon often once o oh ah i'm i'll i've don't can't won't it's that's
nothing something anything none""".split())
def main():
    streams=[]
    for n in REFPROSE+REFVERSE: streams+=[toks(' '.join(p)) for p in paras(n)]
    for k,t in held().items():
        if 'gettysburg' not in k: streams+=[toks(p) for p in re.split(r'\n\s*\n',t)]
    streams=[s for s in streams if s]; c1,c2,c3=Counter(),Counter(),Counter()
    for s in streams:
        c1.update(s); c2.update(zip(s,s[1:])); c3.update(zip(s,s[1:],s[2:]))
    print('words',sum(c1.values()),'different',len(c1))
    V=[w for w,k in c1.most_common() if k>=5]; ix={w:i for i,w in enumerate(V)}; n=len(V); print('with vectors',n)
    def vec(win,dim,direct):
        r,c,v=[],[],[]
        for s in streams:
            q=[ix.get(w,-1) for w in s]
            for i,a in enumerate(q):
                if a<0: continue
                for d in range(1,win+1):
                    for sg in (-1,1):
                        j=i+sg*d
                        if 0<=j<len(q) and q[j]>=0: r.append(a); c.append(q[j]+(n if direct and sg>0 else 0)); v.append(1.)
        m=coo_matrix((v,(r,c)),shape=(n,2*n if direct else n)).tocsr(); tot=m.sum(); a=np.asarray(m.sum(1)).ravel(); b=np.asarray(m.sum(0)).ravel()**.75; b=b/b.sum()
        m=m.tocoo(); x=np.log(m.data*1./(a[m.row]*b[m.col])); k=x>0
        m=coo_matrix((x[k],(m.row[k],m.col[k])),shape=m.shape).tocsr()
        u,s_,_=svds(m,k=dim,random_state=1); u=u*np.sqrt(s_); return u/np.maximum(np.linalg.norm(u,axis=1,keepdims=True),1e-9)
    syn=vec(1,50,True); sem=vec(5,100,False)
    cont=[i for i,w in enumerate(V) if w not in FUNC]
    km=KMeans(40,n_init=3,random_state=1).fit(syn[cont]); cl={V[i]:'#%d'%k for i,k in zip(cont,km.labels_)}
    def cls(w):
        if w in FUNC: return w
        if w in cl: return cl[w]
        for s in ('ing','ed','ly','ness','tion','ous','ful','less','est','er','s'):
            if w.endswith(s): return '?'+s
        return '?'
    k3=Counter()
    for s in streams:
        q=[cls(w) for w in s]; k3.update(zip(q,q[1:],q[2:]))
    pickle.dump(dict(c1=c1,c2=c2,c3=c3,k3=k3,cl=cl,ix=ix,sem=sem.astype('f4')),open(f'{OUT}/ref.pkl','wb'))
    from collections import defaultdict
    g=defaultdict(list)
    for w in V:
        if w in cl and len(g[cl[w]])<7: g[cl[w]].append(w)
    for k in sorted(g): print(k,' '.join(g[k]))
if __name__=='__main__': main()
