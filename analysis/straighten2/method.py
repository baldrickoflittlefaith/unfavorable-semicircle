"""The whole method for one picture. No setting depends on the picture."""
from place import *; from consensus import *
def turnback(p): return (p.max(-1,keepdims=True)-p)[...,::-1].copy()
def everything(net,x,W,hid=None,seed=1,F=3,P=48,sweeps=6,chains=6,rounds=1,again=4,info=None):
    """F searches from the front and F from the back (the picture turned by half a circle), chains from the best, one layout from all. returns positions, shares, dict of details"""
    x=np.asarray(x); xr=x[::-1].copy(); hr=None if hid is None else np.asarray(hid)[::-1].copy(); S=[];ev=[];d={}
    for k in range(F):
        p,e,r,w=sweep(net,x,W,P=P,seed=100*seed+k,hid=hid); S.append(p[0]); ev.append(e)
        p,e,r,w=sweep(net,xr,W,P=P,seed=100*seed+50+k,hid=hr); S.append(turnback(p[0])); ev.append(e)
    ev=np.array(ev); d['front bits']=ev; b=np.concatenate([2*np.argsort(-ev[::2]),2*np.argsort(-ev[1::2])+1]).reshape(2,-1).T.ravel()     # best from the front, best from the back, and so on
    S=np.stack([S[i] for i in b]); st=S[np.arange(chains)%len(S)]; keep=[]
    q=settle(net,x,W,st,sweeps=sweeps,hid=hid,seed=seed,log=lambda i,q,m:keep.append(q.cpu().numpy().copy())); Z=np.concatenate(keep[2:]+[S]); p,A=consensus(Z,W); d['first']=p
    for r in range(rounds):
        keep=[]; q=settle(net,x,W,np.concatenate([p[None]]*2+[q.cpu().numpy()[:chains-2]]),sweeps=again,hid=hid,seed=seed+77+r,log=lambda i,q,m:keep.append(q.cpu().numpy().copy())); Z=np.concatenate([Z[-len(S):]*1]+[Z[:-len(S)][-chains*2:]]+keep[1:]); p,A=consensus(Z,W); d['round%d'%r]=p
    d['samples']=Z; d['chains']=keep[-1] if rounds else q.cpu().numpy(); d['fronts']=S; return p,A,d
