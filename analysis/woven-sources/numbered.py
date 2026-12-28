"One follow-up: NUMBERED flipped at row 0, column 150, against GOLDEN top left closed up.   python -B analysis/woven-sources/numbered.py PICS.npz"
from common import *
import sys
Z=np.load(sys.argv[1]); a=np.asarray(Image.open(D+COMM["NUMBERED"]).convert("RGB")).astype(int).max(2); print("source",a.shape,"share at 224 or more, by blocks of 45 columns:",[round(float((a[:,x:x+45]>=224).mean()),2) for x in range(0,538,45)])
b=(a>=224)*1.; P=parts(Z,True)
for n in ("GOLDEN top left, second","GOLDEN top left, first"):
    v,m,*_=P[n]; t=targets(v,"GOLDEN")["lit"][:,::-1]*1.; h,w=t.shape; pad=np.full((400,1100),b.mean()); pad[100:201,200:738]=b
    def f(dy,dx):
        o=[]
        for y in range((h-h//45*45)//2,h-44,45):
            for x in range((w-w//45*45)//2,w-44,45):
                p,q=t[y:y+45,x:x+45],pad[100+dy+y:100+dy+y+45,200+dx+x:200+dx+x+45]
                if q.shape!=(45,45) or 100+dy+y+45>205: continue
                c=lambda g:g-g.mean(0)-g.mean(1)[:,None]+g.mean(); p,q=c(p),c(q); o.append((round(float((p*q).sum()),1),round(float((p*q).sum()/np.sqrt((p*p).sum()*(q*q).sum()+1e-9)),3)))
        return o
    print(n,"\n  squares (sum, likeness) in place:",f(0,150)); s=[(abs(sum(q[0] for q in f(y,x))),y,x) for y in range(-6,7) for x in range(130,171)]; print("  total in place %.1f; best near: %s"%(sum(q[0] for q in f(0,150)),max(s)))
