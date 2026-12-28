"""The shifts between the two copies of a returned passage are whole steps of one unit. Which unit, passage by passage? python -B unit.py > unit.txt"""
from lib import *
p=np.concatenate([np.load(W+"/plat.npy"),np.load(W+"/plat2.npy")]); rng=np.random.default_rng(2); g=np.arange(10,20,.002)
def best(l):
    d=np.diff(l); d=d[(abs(d)>3)&(abs(d)<1500)]; s=np.array([abs(np.exp(2j*np.pi*d/u).mean()) for u in g]); return len(d),s
print("44,100/3,050 = %.4f samples"%(SR/3050))
for a,b in ((7,26),(26,46),(46,78),(543,573),(573,603),(603,633)):
    q=p[(p[:,0]>=a*SR)&(p[:,0]<b*SR)]; q=q[np.argsort(q[:,0])]
    if len(q)<20: print(a,b,"only",len(q)); continue
    n,s=best(q[:,2]); i=int(s.argmax()); t=max(best(rng.permutation(q[:,2])+rng.uniform(-8,8,len(q)))[1].max() for _ in range(10)); print("%d to %d s: %d shifts, unit %.3f samples = %.1f a second, sharpness %.2f, with the shifts blurred at random at most %.2f"%(a,b,n,g[i],SR/g[i],s[i],t))
