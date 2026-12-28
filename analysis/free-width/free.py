"""free.py LIST... : season:S and control:S (S: 5, 7b, 16), see CHECKS.txt. Begun again, it goes on where it stopped. From the project folder. S2_TMP: scratch folder with pics/ and, in all/, the layouts of analysis/straighten4"""
import sys; A5=sys.argv[:]; sys.argv=[A5[0]]; sys.path.insert(0,'analysis/straighten4')
import lib4; from lib4 import *
H5='analysis/free-width'; WS=(100,76,84,92,108,116,124,132); LOST={'5':.28,'7b':.26,'16':.21}; KIND={'turned':20,'pieces':10,'moved':6}
def mixed(K): return [(k,s) for _,k,s in sorted(((s-.5)/n,k,s) for k,n in K.items() for s in range(1,n+1))]
def as_season(line,x):       # exactly the season's colours, by rank along the main axis, as known() of straighten3
    r=np.random.default_rng(len(line)); n=len(x); o=np.empty_like(x); o[np.lexsort((r.random(n),line))]=x[np.lexsort((r.random(n),axis(x)))]; return np.ascontiguousarray(o)
def known5(S,k):
    x=colours(S); y,t=picture(load(pd12m('test')[k]),100,len(x),LOST[S],np.random.default_rng([5,int(S.strip('b')),k]),S); return as_season(axis(y),x)
def slow(S,k):
    """noise with the season's likeness by distance along the line, made to fall only: no rows, no cycles"""
    x=colours(S); n=len(x); r=np.random.default_rng([6,int(S.strip('b')),k]); a=axis(x); a=np.argsort(np.argsort(a,kind='stable'))/n-.5; m=n//2
    c=np.zeros(2*n); c[:m]=np.minimum.accumulate(np.maximum([(a[:n-d]*a[d:]).mean() for d in range(m)],0)); c[n+1:]=c[1:n][::-1]
    return as_season(np.fft.irfft(np.fft.rfft(r.normal(size=2*n))*np.sqrt(np.maximum(np.fft.rfft(c).real,0)),2*n)[:n],x)
if __name__=='__main__':
    lib.TAB='analysis/straighten4/runs.tsv'; OLD=done(); lib.TAB=H5+'/runs.tsv'; D_=done(); net=getnet('analysis/straighten2/weights/net.pt')
    for nm in A5[1:]:
        t=time.time(); w,_,S=nm.partition(':'); x=part(colours(S),N)
        if w=='season':
            for kd,sd in [('true',0)]+mixed(KIND):
                c=1 if kd=='true' else 100+sd
                for W in WS:
                    if (S,W,kd,sd,c,0) not in OLD: one4(net,D_,S,x,100,W,kd,sd,c,0)
        if w=='control':
            for k in range(1,5):
                for nam,f in (('known',known5),('slow',slow)):
                    y=part(f(S,k),N)
                    for W in WS: one4(net,D_,f'{S}-{nam}{k}',y,100,W,'true',0,1,0)
        print(nm,'%.0f s'%(time.time()-t),time.strftime('%H:%M'),flush=True)
