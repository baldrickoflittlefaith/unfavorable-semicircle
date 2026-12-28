"""Share of the cuts for each d.  python -B mix.py WORK RELOCK.webm      Uses across.py; rules in CHECKS.txt"""
import sys,glob
from across import *
def em(o,n=200):
    e=np.c_[np.zeros(len(o)),np.minimum(o,700)].astype(float); e=np.exp(e-e.max(1,keepdims=True)); w=np.full(e.shape[1],1/e.shape[1])
    for _ in range(n): p=e*w; p/=p.sum(1,keepdims=True); w=p.mean(0)
    return w,p
def line(nm,o,g=121):
    w,_=em(o); s=lambda a,b:w[1:][(D>=a)&(D<=b)].sum(); top=np.argsort(-w[1:])[:4]
    print("%-22s cuts %6d  no link %.3f  d -2..4: %.3f  d 118..125: %.3f  elsewhere %.3f  strongest %s"%(nm,len(o),w[0],s(-2,4),s(g-3,g+4),1-w[0]-s(-2,4)-s(g-3,g+4),[(int(D[t]),round(float(w[1+t]),3)) for t in top]),flush=True); return w
if __name__=="__main__":
    W,f=sys.argv[1:3]; R=load(f); dead=states(R)
    for nm in ("LOCK","DELOCK","RETIO","HOLDOUT","HARVEST"):
        for m in ("inserted","replaced"): y=load(W+"/%s-%s.ogg"%(nm,m))[:,0]; O,L=one(y,dead[K0:K0+150*61],0,149*61,True); line(nm+" "+m,np.concatenate([l[0] for l in L]))
    for c in (0,1):
        T=[]
        for a in range(0,1650,150): O,L=one(R[:,c],dead,a*61,min((a+150)*61,len(dead)-1),True); o=np.concatenate([l[0] for l in L]); T.append(o); line("side %d from %d s"%(c,a),o)
        np.save(W+"/mix%d.npy"%c,line("side %d all"%c,np.concatenate(T)))
