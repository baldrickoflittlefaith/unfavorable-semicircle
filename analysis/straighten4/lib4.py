"""lib4.py : the program and the copies of analysis/straighten3 (lib.py, unchanged), a table of its own, a fixed part of each season, and the measure of large shapes. See CHECKS.txt"""
import sys; A4=sys.argv[:]; sys.argv=[A4[0]]; sys.path.insert(0,'analysis/straighten3')
import lib; from lib import *
sys.argv=A4; H4='analysis/straighten4'; lib.TAB=H4+'/runs.tsv'; WIDTH.update({'4':92,'5':100,'16':100}); LOSS['17']=.25
SEASONS=('17','7b','4','5','16')
torch.cuda.set_per_process_memory_fraction(2.6*2**30/torch.cuda.get_device_properties(0).total_memory)
def part(x,N): a=(len(x)-N)//2; return np.ascontiguousarray(x[a:a+N])      # the N videos in the middle, the same rule for every season
N=1800; BLUR=np.exp(-.5*(np.arange(-12,13)/4.)**2)
def shape(x,p,W,hid):
    """large shapes over many rows: 1 - (distance of each hidden video to the blurred colours 2 to 8 rows above it) / (mean distance to the same blurred rows 20 and 30 columns to either side). Only seen videos are blurred"""
    p=np.asarray(p)-p[0]; m=p.max()+1; A=np.zeros((m+80,3)); w=np.zeros(m+80); s=~hid; A[p[s]+40]=x[s]; w[p[s]+40]=1
    B=np.stack([np.convolve(A[:,k],BLUR,'same') for k in range(3)],1); Z=np.convolve(w,BLUR,'same'); ok=Z>BLUR.sum()/4; B=np.where(ok[:,None],B/np.maximum(Z,1e-9)[:,None],np.nan); i=np.flatnonzero(hid); u=v=0.
    for k in range(2,9):
        def d(o): q=p[i]-k*W+o; r=np.full(len(i),np.nan); g=(q>=0)&(q<m); r[g]=abs(x[i[g]]-B[q[g]+40]).sum(1); return r
        a=d(0); b=np.mean([d(o) for o in (-30,-20,20,30)],0); g=~np.isnan(a)&~np.isnan(b); u+=a[g].sum(); v+=b[g].sum()
    return 1-u/v if v>0 else np.nan
def one4(net,D_,case,x,W0,W,kind,seed,c,f):
    """as one() of straighten3, but the copy is made at width W0 and placed at width W, and every layout is kept"""
    k=(case,W,kind,seed,c,f)
    if k in D_: return D_[k][2]
    y=make_copy(x,kind,seed,W0); hid=folds(len(y),c)==f; s=time.time(); p,A,d=everything(net,y,W,hid=hid,seed=10*c+f+1); i,u,v=pairs(y,p,W,hid); s=time.time()-s
    D_[k]=(u.sum(),v.sum(),1-u.sum()/v.sum(),p[-1]+1-len(p),s); os.makedirs(T2+'/all',exist_ok=True); np.savez_compressed(f'{T2}/all/{case}-{W}-{kind}-{seed}-{c}-{f}.npz',pos=p,x=y,hid=hid,W=W)
    open(lib.TAB,'a').write('\t'.join(map(str,k))+'\t%.0f\t%.0f\t%.4f\t%d\t%.0f\n'%D_[k]); return D_[k][2]
