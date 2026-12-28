"""lib.py : the frozen program of analysis/straighten2 (nothing changed), the copies, the known pictures in a season's colours, and one table of runs. See CHECKS.txt"""
import sys,os,time
A_=sys.argv[:]; sys.argv=[A_[0]]; sys.path.insert(0,'analysis/straighten2')
from season import *
sys.argv=A_; H3='analysis/straighten3'; WIDTH={'3':26,'9':79,'10':100,'17':100,'1':28,'11':14,'7b':100}; LOSS={'3':.2,'9':.2,'10':.35}
def turned(x,r,W):          # rows as posted, from an unknown first column, each turned round by its own random amount: slow drift and short stretches stay, rows do not stand in line
    a=int(r.integers(0,W)); e=np.unique(np.r_[0,np.arange(a,len(x),W),len(x)]); return np.concatenate([np.roll(x[u:v],int(r.integers(0,max(1,v-u))),0) for u,v in zip(e,e[1:])])
def moved(x,r,W): return x[np.argsort(np.arange(len(x))+r.uniform(-W/2,W/2,len(x)),kind='stable')]      # each video moved by up to half a row
def colours(S): return np.ascontiguousarray(st.season(S)[0],np.float32)
def axis(x): m=x-x.mean(0); v=np.linalg.svd(m,full_matrices=False)[2][0]; v=v*np.sign(v.sum() or 1); return m@v
_pics=None
def known(S,k):
    """test picture k of analysis/straighten2 at the season's length, width and loss, order errors from the season's own clocks, and exactly the season's colours: the brightest along the main axis goes to the brightest"""
    global _pics
    _pics=_pics or pd12m('test'); x=colours(S); n=len(x); y,t=picture(load(_pics[k]),WIDTH[S],n,LOSS[S],np.random.default_rng([3,int(S),k]),S); assert len(y)==n
    r=np.random.default_rng(k); o=np.empty_like(x); o[np.lexsort((r.random(n),axis(y)))]=x[np.lexsort((r.random(n),axis(x)))]; return np.ascontiguousarray(o),t
def make_copy(x,kind,seed,W):
    r=np.random.default_rng(1000+seed); y={'true':lambda:x,'pieces':lambda:pieces(x,r),'shuffled':lambda:shuffled(x,r),'turned':lambda:turned(x,r,W),'moved':lambda:moved(x,r,W)}[kind](); return np.ascontiguousarray(y,np.float32)
def folds(n,c): return np.random.default_rng(5000+c).permutation(n)%5
TAB=H3+'/runs.tsv'
def done():
    d={}
    if os.path.exists(TAB):
        for l in open(TAB):
            v=l.rstrip('\n').split('\t')
            if v[0]!='case': d[(v[0],int(v[1]),v[2],int(v[3]),int(v[4]),int(v[5]))]=tuple(float(q) for q in v[6:11])
    else: open(TAB,'w').write('case\twidth\tkind\tseed\tchoice\tfold\tapart_above\tapart_beside\tscore\tempty\tseconds\n')
    return d
def one(net,D_,case,x,W,kind,seed,c,f):
    """one run of the frozen program with one hidden fifth; choice c of the folds, fold f"""
    k=(case,W,kind,seed,c,f)
    if k in D_: return
    y=make_copy(x,kind,seed,W); hid=folds(len(y),c)==f; s=time.time(); p,A,d=everything(net,y,W,hid=hid,seed=10*c+f+1); i,u,v=pairs(y,p,W,hid); s=time.time()-s
    D_[k]=(u.sum(),v.sum(),1-u.sum()/v.sum(),p[-1]+1-len(p),s); open(TAB,'a').write('\t'.join(map(str,k))+'\t%.0f\t%.0f\t%.4f\t%d\t%.0f\n'%D_[k])
    if kind=='true': os.makedirs(T2+'/true',exist_ok=True); np.savez_compressed(f'{T2}/true/{case}-{W}-{c}-{f}.npz',pos=p,cer=certainty(p,A,W),samples=d['samples'],u=np.c_[i,u,v])
