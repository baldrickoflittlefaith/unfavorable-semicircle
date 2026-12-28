"""Planted .NET series under realistic order errors.  The generator runs in a 'true' order: the new order (order_key.txt) with
adjacent videos whose best keys differ by <= TAU seconds swapped with probability 1/2.  Videos are lost with probability LOSS
before posting.  The planted file is written in the old order (ids_old.txt), the new order (order_key.txt) or the true order.
usage: order_plant.py MODE SEASONS SEED LOSS STEP OFFSET TAU old|new|true > file
MODE letters | titles | digits | minstd (titles from minstd 16807, as js.c family 2).  SEASONS: '16' or '4,5,7' (one generator each,
seeds SEED, SEED+1, ...).  Same output format as real.txt.  'true' puts the planted seasons last (for checks)."""
import sys,random
sys.path.insert(0,'.'); from plant import Net
KEY=[l.split() for l in open('order_key.txt')]          # season title tf tl best id, in the new order
LET=dict(zip([k[5] for k in KEY],[l.split()[1] for l in open('real_best.txt')]))
OLD=[l.split()[1] for l in open('ids_old.txt')]
def true_order(s,tau,rng):
    K=[k for k in KEY if k[0]==s]; T=[k[5] for k in K]; b=[float(k[4]) for k in K]; i=0
    while i<len(T)-1:
        if b[i+1]-b[i]<=tau and rng.random()<0.5: T[i],T[i+1]=T[i+1],T[i]; i+=2
        else: i+=1
    return T
def plant(mode,seasons,seed,loss,step,off,tau,view):
    row={k[5]:[k[0],LET[k[5]],k[1]] for k in KEY}; rng=random.Random(seed*7+1); TT=[]
    for si,s in enumerate(seasons):
        T=true_order(s,tau,rng); TT+=T
        if mode=='minstd': x=seed+si
        else: g=Net(seed+si); [g.next(2) for _ in range(off)]
        for v in T:
            while True:
                if mode=='minstd':
                    d=[]
                    for _ in range(step): x=x*16807%2147483647; d.append(x*1000000//2147483647)
                else: d=[g.next(n) for n in ([37]+[1000000]*(step-1) if mode=='letters' else [1000000]+[37]*(step-1) if mode=='titles' else [10]*step)]
                if rng.random()>=loss: break
            row[v][2 if mode in('titles','minstd') else 1]=str(d[0])
    order=OLD if view=='old' else [k[5] for k in KEY]
    if view=='true': order=[v for v in order if row[v][0] not in seasons]+TT
    return [' '.join(row[v])+'\n' for v in order]
if __name__=="__main__":
    a=sys.argv; sys.stdout.writelines(plant(a[1],a[2].split(','),int(a[3]),float(a[4]),int(a[5]),int(a[6]),float(a[7]),a[8]))
