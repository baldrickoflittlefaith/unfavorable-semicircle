# 06c77a84: read backwards from the end of the DC scan, sound let in one row at a time. usage: t8.py seed [roll rows of refinement map: control]
from joint3 import *
import sys
seed=int(sys.argv[1]);roll=int(sys.argv[2]) if len(sys.argv)>2 else 0;k=sys.argv[3] if len(sys.argv)>3 else '06c77a84'
d=setup(k,c0=.17);r=np.roll(np.load('ref_%s1.npz'%k)['P'][:,:,0].astype(int),roll,0);E=d['E']
if roll:d['yr']=np.roll(d['yr'],48*roll);d['wr']=np.roll(d['wr'],48*roll)
if len(sys.argv)<=3 or 1:
    pass
def tot(L):
    U=L>>1;f=U.reshape(3,-1);v=np.diff(f,prepend=f[:,:1],axis=1);return (1+2*np.array([abs(int(a)).bit_length() for a in v.ravel()])).reshape(3,128,128).sum((0,2))
L=np.zeros((3,128,128),int);L[0]=r[127];pad=3;hist=[]
for R in range(127,-1,-1):
    if R<127:  # each run of equal bits takes the level of the right parity nearest the row below
        b=L[0,R+1].copy();row=np.zeros(128,int);c=0
        while c<128:
            e=c
            while e<128 and r[R,e]==r[R,c]:e+=1
            seg=b[c:e];cand=np.unique(np.r_[seg,seg-1,seg+1]);cand=cand[(cand&1)==r[R,c]];row[c:e]=min(cand,key=lambda v:PH[np.minimum(abs(seg-v),7)].sum());c=e
        L[0,:R+1]=row
    st=E*8-pad-tot(L)[R:].sum();w=d['w'].copy();w[:max(0,min(E,int(st)//8+1))]=0;wr=d['wr'].copy();wr[:R*48]=0;dd=dict(d,w=w,wr=wr)
    if st//8>=E:continue
    e,L,pad,out,rd,rr=anneal(dd,L,int(pad),40000,2.5,.4,seed*1000+R,boxr=(R,min(128,R+7),0,128))
    if R%8==0:hist.append((R,round(out[0]),pad,int(st)//8))
print('seed',seed,'roll',roll,hist)
for T in(2.5,1.2):e,L,pad,out,rd,rr=anneal(d,L,int(pad),2500000,T,.25,seed)
print('all rows: total %.0f dc %.0f ref %.0f prior %.0f pad %d scan bits %d'%(e,*out[:3],pad,out[5]),'start of scan = file byte %.2f'%(448+(E*8-pad-out[5])/8),'range',L[0].min(),L[0].max(),'nothing %.0f'%(d['y']**2*d['w']).sum(),flush=True)
np.savez('t8_%s_%d_%d.npz'%(k,seed,roll),L=L[0],pad=pad,e=e,rd=rd,rr=rr,out=out)
