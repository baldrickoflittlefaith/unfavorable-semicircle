"""does changing neighbours in the order help? pairs scored with each video at its new place"""
from cases import *; from method import *
net=getnet(sys.argv[1])
for nm,l,x,t in sets('design',(.1,.35)):
    if nm not in sys.argv[2].split(','): continue
    p,A,d=everything(net,x,100,F=1,chains=4,rounds=0); T=np.sort(t)-t.min(); r=[]
    for lab,q in (('found',p),('true places',T)):
        for pr in (-2,-3.2,-5,-8):
            o=reorder(net,x,100,q,prior=pr); u=np.empty(len(q),int); u[o]=q; r.append('%s %g: %d moved, exact order %.3f to %.3f, pairs %.3f to %.3f'%(lab,pr,(o!=np.arange(len(o))).sum(),(np.argsort(np.argsort(t))==np.arange(len(t))).mean(),(np.argsort(np.argsort(t[o]))==np.arange(len(t))).mean(),score2(q,t,100),score2(u,t,100)))
    print(nm,l,*r,sep='\n   ',flush=True)
