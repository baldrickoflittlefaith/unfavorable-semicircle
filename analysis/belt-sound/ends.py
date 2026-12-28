"""python3 -I ends.py WORK: (1) every offset between 14 and 15 that screen.py scored 0.5+, with no cap, late ones only;
(2) how many windows of a pair sit within 1 sample of the pair's main drift, whatever their score; (3) loudness ratio B/A over time."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import overlap as O
from overlap import *
w=sys.argv[1]; r=np.concatenate([np.load(f'{w}/s{k}.npz')['rows'] for k in 'AB']); O.D=64
for A,B,lo in ((14,15,300),(9,19,300),(15,2,300)):
    o=[]
    for s,c,a,d,t,tc,j,v in r:
        if d!=1 or v<.5 or c!=tc or t>11: continue
        if (int(s),int(t))==(A,DISTINCT.index(B)): o.append((a-j)*4)
        if (int(s),int(t))==(B,DISTINCT.index(A)): o.append((j-a)*4)
    o=np.sort(o); o=o[(o>lo*SR)&(o<16337920-3*SR)]
    print(f'-- {A}->{B}, offsets over {lo} s')
    for g in (np.split(o,np.where(np.diff(o)>40)[0]+1) if len(o) else []):
        q=int(np.median(g)); p,n=prof(belt(A,w),belt(B,w),q); s=p[:,2]; act=~np.isnan(s); ok=np.nan_to_num(s)>=.3
        print(q,f'{q/SR:.2f}s overlap {n/SR:.1f}s share {ok.sum()}/{act.sum()} median {np.nanmedian(s):.2f}')
O.D=2048
for A,B,q in ((0,14,1772231),(2,9,1658485),(15,2,14677000),(6,16,5389547),(5,1,11518538),(1,6,781587),(5,6,12300124),(9,19,15870789)):
    p,n=prof(belt(A,w),belt(B,w),q); both=p[(np.nan_to_num(p[:,2])!=0)]
    print(f'{A}->{B} {q}: windows with sound in both {len(both)}, within 1 sample of offset {(np.abs(both[:,3])<=1).sum()}, expected by chance {len(both)*3/4097:.2f}')
def gain(A,B,q,step=20):
    a,b=belt(A,w),belt(B,w); a0=max(0,q); n=min(len(a)-a0,len(b)-(a0-q)); out=[]
    for i in range(0,n-SR*4,step*SR):
        for c in (0,1):
            x=np.diff(f32(a[a0+i:a0+i+4*SR,c])); y=np.diff(f32(b[a0-q+i:a0-q+i+4*SR,c])); e=float(x@y)/(float(x@x)+1e-12); f=float(x@y)/(float(y@y)+1e-12); out.append(f'{e:.3f}/{f:.2f}')
    print(f'{A}->{B} L,R gain fits (B~g*A / A~g*B) each {step}s:',' '.join(out))
gain(2,9,1658485); gain(15,2,14677000,4); gain(0,14,1772231); gain(6,16,5389547); gain(5,6,12300124,5); gain(14,15,15734147,4)
