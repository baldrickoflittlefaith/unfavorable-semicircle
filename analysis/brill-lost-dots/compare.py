"""python3 -B compare.py FOLDER : the picture's cells against equal-sized blocks of real BRILL dots. Rules in CHECKS.txt"""
import sys,numpy as np
F=sys.argv[1]; P=np.load(F+'/picture.npz'); R=np.load(F+'/real.npz'); q=R['num'].argsort(kind='stable')
at=np.r_[0,R['count'].cumsum()]; V=[R['cell'][at[i]:at[i+1]] for i in q]; W=[R['diff'][at[i]:at[i+1]] for i in q]; num=R['num'][q]; back=R['back'][q]
n=np.array([len(v) for v in V]); print('videos',len(V),'dots',n.sum(),'per video mean %.2f'%n.mean(),'percentiles 1 5 50 95 99',np.percentile(n,[1,5,50,95,99]))
print('videos by number of dots:',dict(zip(*map(lambda a:a.tolist(),np.unique(n,return_counts=True)))))
print('mean dots per video in each 3,000 numbers:',[round(float(n[(num>=a)&(num<a+3000)].mean()),2) for a in range(0,30000,3000)])
d=np.concatenate(W); print('dots lighter than the background: %.3f'%(d>0).mean())
print('  by background brightness:',[(a,a+30,int(((back>=a)&(back<a+30)).sum()),round(float(np.concatenate([W[i] for i in np.flatnonzero((back>=a)&(back<a+30))]).__gt__(0).mean()),2)) for a in range(0,240,30) if ((back>=a)&(back<a+30)).sum()>20])
c=np.bincount(np.concatenate(V),minlength=2500).reshape(50,50); N=c.sum(); ev=lambda x:float(((x-N/x.size)**2/(N/x.size)).sum()/(x.size-1))
print('all real dots: evenness (1 = even) cells %.3f columns %.3f rows %.3f; dots per cell %d to %d, even would be %.1f'%(ev(c),ev(c.sum(0)),ev(c.sum(1)),c.min(),c.max(),N/2500))
T=np.load('analysis/layout/tab.npz'); s=T['season']==99; dark=dict(zip(T['num'][s].tolist(),(T['dy'][s]*50+T['dx'][s]).tolist())); print('tab.npz place is one of the real dots in %.3f of BRILL videos'%np.mean([dark.get(int(a),-1) in v for a,v in zip(num,V)]))
last=set(np.concatenate(V[-996:]).tolist()); print('the last 996 real videos together: dots',n[-996:].sum(),'cells filled',len(last))
ed=np.zeros((50,50),bool); ed[[0,-1]]=1; ed[:,[0,-1]]=1
def stats(o):
    K=o.sum(); e=K/50; adj=(o[1:]&o[:-1]).sum()+(o[:,1:]&o[:,:-1]).sum()
    return ((o.sum(0)-e)**2/e).sum(),((o.sum(1)-e)**2/e).sum(),adj/(4900*K*(K-1)/2500/2499),(o&ed).sum()/K
rng=np.random.default_rng(1)
for name in ('occ','sure'):
    o=P[name]; K=int(o.sum()); B=[]; need=[]; x=np.zeros(2500,bool); u=0; tot=0; dd=[]
    for v in V:
        new=np.setdiff1d(v,np.flatnonzero(x)); x[v]=1; u+=1; tot+=len(v)
        if x.sum()>=K:
            x[rng.choice(new,x.sum()-K,replace=False)]=0; B.append(x.reshape(50,50)); need.append(u); dd.append(tot); x=np.zeros(2500,bool); u=0; tot=0
    S=np.array([stats(b) for b in B]); print('---',name,'| cells',K,'| blocks',len(B),'| videos needed to fill as many: %d to %d, middle %d; dots, middle %d'%(min(need),max(need),np.median(need),np.median(dd)))
    def say(t,v,w): lo,hi=np.percentile(w,[.5,99.5]); print('%-10s picture %.3f | blocks: middle %.3f, 99%% within %.3f to %.3f | lower in %.0f%% of blocks | %s'%(t,v,np.median(w),lo,hi,100*(w<v).mean(),'OUTSIDE' if v<lo or v>hi else 'inside'))
    for t,v,w in zip(('b columns','c rows','d touching','e border'),stats(o),S.T): say(t,v,w)
    Z=np.array([b.ravel() for b in B]+[o.ravel()]).astype(float); C=Z@Z.T; m=K*K/2500; Z=(C-m)/np.sqrt(m*(1-K/2500)*(2500-K)/2499); np.fill_diagonal(Z,-99)
    say('f shared',Z[-1].max(),Z[:-1,:-1].max(1)); np.savez(F+f'/blocks-{name}.npz',B=np.packbits(np.array(B)),S=S,p=stats(o),need=need)
