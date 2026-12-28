# corner of d7eb3980, read forwards from row 110: the start is held fixed, sound is let in one row at a time, and the end of the scan is NOT used.
# Check: the unused bits at the end (pad) must come out as 0 to 7.
from joint3 import *
import sys
seed=int(sys.argv[1]);k='d7eb3980';d=setup(k,c0=.2);q=np.load('t5.npz');L=q['L'];L=np.stack([L,0*L,0*L]);L[0,111:,108:]=0;L[0,108:112,108:]=0
ph=np.array([0,1.2,2.2,3,3.6,4.2,4.8,5.4]);w0=d['w'].copy()
def tot(L):
    U=L>>1;f=U.reshape(3,-1);v=np.diff(f,prepend=f[:,:1],axis=1);return (1+2*np.array([abs(int(a)).bit_length() for a in v.ravel()])).reshape(3,128,128).sum((0,2))
start=48040-int(q['pad'])-tot(np.stack([q['L'],0*q['L'],0*q['L']])).sum();pad=48040-start-tot(L).sum();print('start bit',start,'pad with empty corner',pad)
N=60000
for R in range(110,128):
    for rep in range(2):
        e_=start+tot(L)[:R+1].sum();w=w0.copy();w[max(0,int(e_)//8):]=0;dd=dict(d,w=w)
        for bx,pc,p_,T in(((R-1,R+1,104,128),.4,ph,6),((R-1,R+1,8,110),0.,PH,2),((R-2,R+1,104,128),.4,ph,2.5)):
            e,L,pad,out,rd,rr=anneal(dd,L,int(pad),N*(4 if pc else 1),T,.3,seed*100+R,ph=p_,boxr=bx,pc=pc,anchor=1)
    a=int(start+tot(L)[:R].sum())//8;b=min(6005,int(start+tot(L)[:R+1].sum())//8);print(R,'left %.0f of %d'%((rd[a:b]**2*w0[a:b]).sum(),b-a),'pad',pad,'row bits',tot(L)[R],flush=True)
e,L,pad,out,rd,rr=anneal(d,L,int(pad),400000,2,.3,seed,ph=ph,boxr=(110,128,104,128),pc=.4,anchor=1)
print('all rows',out.round(),'pad',pad);np.savez('t7_%d.npz'%seed,L=L,pad=pad,e=e,rd=rd,rr=rr)
for pl in range(3):print('YbR'[pl]);print('\n'.join(' '.join('%2d'%v if v else ' .' for v in L[pl,i,106:]) for i in range(109,128)))
