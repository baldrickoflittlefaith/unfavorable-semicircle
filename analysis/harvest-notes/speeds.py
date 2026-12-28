"""1e: HARVEST's notes at other speeds and pitches in HARVEST itself. python speeds.py HARVEST_8k.s16 PART ORDERS   PART: near (1/8-8, +-24 semitones, free) or plain (8 to 200 times, longer and lower alike)"""
import sys,numpy as np; from lines import *; from scipy.signal import resample_poly
X=np.memmap(sys.argv[1],np.int16,"r"); part,K=sys.argv[2],int(sys.argv[3]); rng=np.random.default_rng(5); B=1<<22
if part=="near":
    y=np.concatenate([resample_poly(np.asarray(X[i:i+B],float),1,4) for i in range(0,len(X),B)]); r=2000; hop=.12; lo=20.; nb=24*5+16; C=picture(y,r,hop,lo,nb,.4); jobs=[("1/8 to 8 times, free pitch",C,hop,lo,np.exp(np.arange(np.log(1/8),np.log(8)+.001,.06)),range(-48,49),None)]
else:
    y=np.concatenate([resample_poly(np.asarray(X[i:i+B],float),1,64) for i in range(0,len(X),B)]); r=125.; jobs=[]
    for a,b in ((8,25),(25,80),(80,200)):
        lo=33.5/b/1.1; hop=.2*a/2; C=picture(y,r,hop,lo,24*5+12,8/lo/3*1.); jobs.append(("%d to %d times, plain slowing"%(a,b),C,hop,lo,np.exp(np.arange(np.log(a),np.log(b),.01)),None,(-1,0,1)))
if part=="near" and K==0:   # real order only, leaving out speeds within 10% of 1, where the seven copies themselves win
    nm,C,hop,lo,sp,sh,cp=jobs[0]; print("without 0.9 to 1.1 times: best %.3f at %.2f times, %+.1f semitones, from %.0f s"%search(C,hop,24*np.log2(33.5/lo),path(),sp[abs(np.log(sp))>.1],sh)); jobs=[]
for nm,C,hop,lo,sp,sh,cp in jobs:
    base=24*np.log2(33.5/lo); f=lambda P:search(C,hop,base,P,sp,sh,cp); t=f(path()); b=f(path(range(10,-1,-1))); L=[f(path(rng.permutation(11)))[0] for _ in range(K)]
    print("%s: best %.3f at %.2f times, %+.1f semitones, from %.0f s | backwards %.3f | shuffled typical %.3f, highest %.3f, %d of %d do as well"%(nm,t[0],t[1],t[2],t[3],b[0],np.median(L),max(L),sum(v>=t[0] for v in L),K),flush=True)
