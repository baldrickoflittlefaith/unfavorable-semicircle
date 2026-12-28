"""compare.py save NAME:W ... : places lists with fast.py, keeps the input of every consensus step in S2_TMP/cap, prints seconds by step.
compare.py check FILE [N] : one pass of the frozen path() and of paths() on that input (its first N videos), at two trial values; prints whether every place agrees. The season itself is refused."""
from lists import *; import method,fast,place,consensus as K
def timed(T,n,f):
    def g(*a,**k): torch.cuda.synchronize(); s=time.time(); r=f(*a,**k); torch.cuda.synchronize(); T[n]=T.get(n,0)+time.time()-s; return r
    return g
if A17[1]=='save':
    torch.cuda.set_per_process_memory_fraction(float(os.environ.get('GB','2.6'))*2**30/torch.cuda.get_device_properties(0).total_memory)
    T={}; net=getnet('analysis/straighten2/weights/net.pt'); fc=timed(T,'consensus',fast.consensus); method.sweep=timed(T,'sweep',method.sweep); method.settle=timed(T,'settle',method.settle); place.ends=timed(T,'(ends)',place.ends); place.ways=timed(T,'(ways)',place.ways); cnt=[0]
    for q in A17[2:]:
        nm,W=q.split(':'); assert nm!='true'; T.clear(); x,_,c=make(nm); cnt[0]=0
        def keep(S,W): np.savez_compressed(f'{T2}/cap/{nm}-{W}-{cnt[0]}.npz',S=S,W=W); cnt[0]+=1; return fc(S,W)
        method.consensus=keep; everything(net,x,int(W),hid=folds(NX,c)==0,seed=10*c+1); print(q,{k:round(v,1) for k,v in T.items()},'peak GB %.2f, held %.2f'%(torch.cuda.max_memory_allocated()/2**30,torch.cuda.max_memory_reserved()/2**30),flush=True)
else:
    z=np.load(A17[2]); m=int(A17[3]) if len(A17)>3 else 10**9; S=z['S'][:,:m]; W=int(z['W']); I={}
    def spy(A,lo,hi,W,KM,ems): I.update(A=A,lo=lo,hi=hi,ems=ems); return real(A,lo,hi,W,KM,ems)
    real=fast.paths; fast.paths=spy; s=time.time(); fast.consensus(S,W); a=time.time()-s; A,lo,hi=I['A'],I['lo'],I['hi']; em=K.empties(np.asarray(S,np.int64)-S[:,:1],W); same=[]; s=time.time()
    for e in (em,em+.3): p,_=K.path(A,lo,hi,W,40,0.,e.astype(np.float32)); same.append(bool((p-p[0]==real(A,lo,hi,W,40,[e])[0]).all()))
    print(A17[2].split('/')[-1],'videos',S.shape[1],'states',int((hi-lo).max())+1,'same places:',same,'whole new step %.1f s, two passes of both %.1f s'%(a,time.time()-s),flush=True)
