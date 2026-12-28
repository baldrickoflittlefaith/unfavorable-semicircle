# acceptance checks for the two decoded pictures
from t3 import *
import sys
def regs(L):return regions(L)
c=np.load('t3.npz');q=np.load('t5.npz');A,Bm=c['L'],q['L']
print('C3 rows 3-109: equal %.4f, within one level %.4f; rows with codes in both (3-19,106-109): equal %.4f'%((A[3:110]==Bm[3:110]).mean(),(abs(A-Bm)[3:110]<=1).mean(),(A[np.r_[3:20,106:110]]==Bm[np.r_[3:20,106:110]]).mean()))
u=(A>>1)!=(Bm>>1);print('   coarse level (level>>1), which the refinement bit does not give: differs in %d of %d blocks of rows 3-109'%(u[3:110].sum(),107*128))
for k,L,pad,cut in(('caf5ccfe',A,int(c['pad']),None),('d7eb3980',Bm,int(q['pad']),5120)):
    d=setup(k,c0=.12 if k[0]=='c' else .2)
    if k[0]=='c':d['w'],d['wr']=c['w'],c['wr']
    else:d['w'][cut:]=0
    e0,L0,p0,out,rd,rr=anneal(d,L,pad,400000,.5,.2,5);bits=out[5];st=d['E']*8-p0-bits;print(k,'energy %.0f'%e0,out[:3].round(),'nothing %.0f'%(d['y']**2*d['w']).sum(),'scan bits',bits,'C4 start of scan = file byte %.2f'%(448+st/8))
    lab,sz=regs(L0);nm=[i for i in np.argsort(-sz) if sz[i]>=60]
    for i in nm:
        if sz[i]>9000:continue
        R=[]
        for s in(-2,2):
            M=L0.copy();M[lab==i]+=s
            # hold the region at its changed level: only edges move (no region moves are likely at this temperature)
            e,M2,p2,o,_,_=anneal(d,M,p0,60000,.5,.2,3);v=np.bincount((M2[lab==i]+9)).argmax()-9;R.append((s,round(e-e0),'moved back' if v==L0[lab==i][0] else 'held'))
        print('  C5 region of %d blocks at level %d (first block %s):'%(sz[i],L0[lab==i][0],tuple(int(x[0]) for x in np.nonzero(lab==i))),R,flush=True)
    r=(L0&1)
    if k[0]=='c':
        for name,rr_ in(('true map',r),('moved 40 rows',np.roll(r,40,0)),('mirrored',r[:,::-1]),('upside down',r[::-1])):
            R=[]
            wr0=dict(d,wr=d['wr']*0)
            for s in range(1,5):
                # refinement sound left out here, so the map itself is the only thing that differs
                S=min((anneal(wr0,rr_*z,p,0,1,.1)[0],p,z) for p in range(8) for z in(1,-1));e,M,p2,o,_,_=anneal(wr0,rr_*S[2],S[1],1500000,4,.25,s);R.append(round(o[0]))
            print('  C6',name,'DC misfit',R,flush=True)
