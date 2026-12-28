"""D1b': which three corners of Remesh's squares, in which order, do the groups list? No grid is needed.  PYTHON -B signed.py WORK OLDWORK"""
import sys, itertools, os, numpy as np; from place import groups, BOX
W,O=sys.argv[1:3]; np.set_printoptions(precision=2,suppress=True,linewidth=190); TR=list(itertools.permutations(range(4),3)); nm=lambda t:"".join(str(i+1) for i in t)
def stat(T):
    """T: groups x 3 x 3 in the rule's axes -> 3 axes x 3 places x 2 directions, difference between the two signs; and counts"""
    N=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); a=np.abs(N).argmax(1); s=np.sign(N[np.arange(len(N)),a]); c=T-T.mean(1,keepdims=True); o=np.zeros((3,3,2)); e=np.zeros((3,3,2)); n=np.zeros((3,2),int)
    for d in range(3):
        q=[k for k in range(3) if k!=d]; m=[]
        for i,g in enumerate((1,-1)): x=c[(a==d)&(s==g)][:,:,q]; n[d,i]=len(x); m.append((x.mean(0),x.var(0)/max(len(x),1)))
        o[d]=(m[0][0]-m[1][0])/2; e[d]=np.sqrt(m[0][1]+m[1][1])/2
    return o,e,n
like=lambda a,b:float((a*b).sum()/np.sqrt((a**2).sum()*(b**2).sum()))
Z=np.load(f"{O}/old-remesh-8-SMOOTH.npz"); F,V=Z["F"],Z["V"]*100; PRED={}
for t in TR: PRED[t]=stat(V[F[:,list(t)]].astype(float))[0]
S48=[(p,f) for p in itertools.permutations(range(3)) for f in itertools.product((1,-1),repeat=3)]
def tell(name,T,flip):
    T=T*np.array(flip); o,e,n=stat(T); L=sorted(((like(o,PRED[t]),nm(t)) for t in TR),reverse=True); print(f"\n{name}: {len(T)} groups; by axis and sign",n.tolist()); print("   the 18 numbers, levels:",o.ravel(),"| error about",round(float(e.mean()),4)); print("   likeness to the 24 choices:"," ".join("%s %.2f"%(b,a) for a,b in L[:6]),"... least %s %.2f"%(L[-1][1],L[-1][0]))
    t=[t for t in TR if nm(t)==L[0][1]][0]; print("   predicted for %s:           "%nm(t),PRED[t].ravel()); print("   by axis:",[ [ (nm(q),round(like(o[d],PRED[q][d]),2)) for q in sorted(TR,key=lambda q:-like(o[d],PRED[q][d]))[:2]] for d in range(3)])
    r=np.random.default_rng(0); G=np.zeros(1000); K=np.array([PRED[t] for t in TR])
    for i in range(1000): v=np.stack([K[r.integers(24)][d] for d in range(3)]); G[i]=max(like(o,PRED[t]) for t in [TR[r.integers(24)]]) if 0 else like(o,v)
    sh=np.take_along_axis(T,np.argsort(r.random((len(T),3)),1)[:,:,None],1); print("   a choice drawn at random for each axis (1,000): 95%% under %.2f, most %.2f; places shuffled in each group: best %.2f"%(np.quantile(G,.95),G.max(),max(like(stat(sh)[0],PRED[t]) for t in TR)))
    B=sorted(((max((like(stat(T[::3][:,:,list(p)]*np.array(f))[0],PRED[t]),nm(t)) for t in TR),p,f) for p,f in S48),reverse=True)[:4]; print("   all 48 turns and mirrors, best:",[(round(b[0][0],2),b[0][1],b[1],b[2]) for b in B])
if __name__=="__main__":
    for D in (7,8,9):
        for k in ("true","ctl"):
            f=f"{W}/dual-{k}{D}.npy"
            if os.path.exists(f): tell(f"OUR CONTROL depth {D}, {'before' if k=='true' else 'after'} the video",np.load(f).astype(float),BOX["dual"][2])
    for s in ("dual","fend"): T=groups(W,s); tell(s.upper(),T,BOX[s][2]); h=len(T)//2; tell(s.upper()+" first half",T[:h],BOX[s][2]); tell(s.upper()+" second half",T[h:],BOX[s][2])
