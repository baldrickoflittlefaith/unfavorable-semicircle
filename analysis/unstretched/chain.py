"""chain.py WORK : the three FORM paths chained at the measured seams (seams2.txt): do they stay in one band?"""
import sys; import numpy as np; W=sys.argv[1]; O=1103
q=[np.load(f'{W}/path_form{i}.npz')['pos'].astype(float) for i in range(3)]; K=[len(x) for x in q]
def chain(e1,e2):                                             # last piece of FORM 0 -> piece 1 of FORM 1 is 2288, two steps on; last of FORM 1 -> piece 0 of FORM 2 is 959, one step on
    a=q[0]; b=q[1]-q[1][1]+a[-1]+2288+e1; c=q[2]-q[2][0]+b[-1]+959+e2; return np.r_[a,b,c]
def fit(p,k):
    best=(0,)
    for D in np.arange(1219.70,1219.8501,.0005):
        r=np.sort(p-k*D); lo=r[:len(r)//50:4]; n=(np.searchsorted(r,lo+O,'right')-np.searchsorted(r,lo,'left')); j=int(n.argmax()); best=max(best,(n[j]/len(r),round(float(D),4)))
    return best
for i in range(3): print('FORM',i,'alone: share inside one band %.5f, step %.4f'%fit(q[i],np.arange(K[i])))
k=np.arange(sum(K)); print('all three chained: inside one band %.5f, step %.4f'%fit(chain(0,0),k),flush=True)
for e in (-600,-400,-200,-100,100,200,400,600): print('  seams wrong by %d: first %.5f, second %.5f'%(e,fit(chain(e,0),k)[0],fit(chain(0,e),k)[0]),flush=True)
