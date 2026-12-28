"""order-gain.py : the old program with the old order (file time) and with the better one, hidden score over five folds, at the width drawn and, for season 4, at the 100 of the earlier picture."""
import sys,os;sys.path.insert(0,'analysis/straighten')
from st import *
os.environ['TIMES_TMP']=TMP; sys.path.insert(0,'analysis/season-times'); import common as C2
src=open(H+'/final.py').read(); exec(src[src.index('def pairs('):src.index("if __name__")]); OFF=[o for o in range(-12,13) if abs(o)>=6]
def score(x,W):
    n=len(x); A=B=0; H_=np.zeros((n,2))
    for f in range(5):
        h=np.arange(n)%5==f; p=np.arange(n)+C2.fit(x.astype(float),W,None,h,G=min(3500,int(n*1.2)+50)).astype(int); p=p-p[0]; i,a,b=pairs(x,p,W,h); H_[i,0]=a; H_[i,1]=b
    s=lambda q:1-H_[q,0].sum()/H_[q,1].sum(); n2=n//2; return s(slice(None)),s(slice(0,n2)),s(slice(n2,None))
print('season width | old order: whole, first half, second half | better order')
for S,W in (('16',100),('17',100),('4',92),('4',100),('5',100),('7b',100)):
    a=score(season(S,'file')[0],W); b=score(season(S)[0],W); print(S,W,'|',*['%.3f'%v for v in a],'|',*['%.3f'%v for v in b],flush=True)
