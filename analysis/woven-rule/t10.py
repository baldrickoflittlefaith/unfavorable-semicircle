"T10: one picture or two, a layer or a rule, the step.   nice PY -B analysis/woven-rule/t10.py > analysis/woven-rule/t10.txt"
from lib import *
rng=np.random.default_rng(3)
T,B,L,V=[get(k) for k in ("GOLDEN top left","GOLDEN bottom right","GOLDEN bottom left","HARVEST top left")]
def excess(v,k,rowdir):
    "pairs of class k with the first picture at distance 1 and 3, along rows or columns; products by block"
    h,w=v.shape; c=cls(v.shape); y,x=np.nonzero(c==k); o=[]
    ok=(y>=3)&(y<h-3)&(x>=3)&(x<w-3); y,x=y[ok],x[ok]
    P={d:[v[y+(0 if rowdir else s*d),x+(s*d if rowdir else 0)] for s in (-1,1)] for d in (1,3)}; b=(y//32)*100+x//32; return v[y,x],P,b
def ex(v,k):
    r=[]
    D=[excess(v,k,t) for t in (0,1)]; u=np.unique(D[0][2]); idx={i:np.nonzero(D[0][2]==i)[0] for i in u}
    def f(s): c=lambda d:np.mean([np.corrcoef(D[t][0][s],D[t][1][d][j][s])[0,1] for t in (0,1) for j in (0,1)]); return c(1)-c(3),c(1),c(3)
    p=f(np.arange(len(D[0][0]))); z=np.std([f(np.concatenate([idx[i] for i in rng.choice(u,len(u))]))[0] for _ in range(200)]); return p,z
print("ONE GRAIN? likeness at 1 pixel, at 3 pixels, excess (error)")
br=np.arange(B.shape[0])
nf=V@np.float32([.299,.587,.114])
for n,v in (("GOLDEN top left, over 200",(T>200)),("GOLDEN top left, rows 128-375, over 200",(T[128:]>200)),("GOLDEN bottom left, over 200",(L>200)),("GOLDEN bottom right, rows 176-287, any dot",(B[176:].max(2,keepdims=True)>60)),("GOLDEN bottom right, rows 0-159, green over 200",(B[:160,:,1:2]>200)),("ordinary: RAPID",PLAIN["RAPID"][...,:1]),("ordinary: HARVEST bottom",PLAIN["HARVEST bottom"]),("HARVEST, columns 160-371",V[:,160:])):
    for t,k in (("A",0),("D",3)): q=[ex(v[...,i].astype(float),k) for i in range(v.shape[2])]; print(f"{n} | {t} | "+" ; ".join("%.3f %.3f %.3f (%.3f)"%(p[1],p[2],p[0],z) for p,z in q),flush=True)
print("A LAYER OF HALF-LEVEL DOTS ON TOP? first picture only")
for n,a in (("top left",T),("bottom right, rows 0-159",B[:160]),("bottom right, rows 160-287",B[160:])):
    c=cls(a.shape[:2])
    for t,m in (("first",c<3),("second",c==3)):
        q=a[m]; full=(q==255).any(1); half=(q==128).any(1); ww=(q==255).all(1); print(f"{n}, {t}: pixels with a channel at 255 and one not: {int((full&~ww).sum())}, of them with a 128 as well {(half[full&~ww]).mean():.4f}; share with 128 among pixels without any 255 {half[~full].mean():.4f}")
print("THE STEP in the bottom right: dark red (128,0,0), kept in the second, by thirds of the width")
m=(B==(128,0,0)).all(2); c=cls(m.shape)
for x0,x1 in ((0,128),(128,256),(256,382)):
    d=[(m[y:y+2,x0:x1]&(c[y:y+2,x0:x1]==3)).sum() for y in range(0,288,2)]; f=[(m[y:y+2,x0:x1]&(c[y:y+2,x0:x1]<3)).sum()/3 for y in range(0,288,2)]; d,f=map(np.array,(d,f)); s=[]
    for i in range(10,130): r=max(d[i:].sum()/max(f[i:].sum(),.3),1e-3); lo=max(d[:i].sum()/max(f[:i].sum(),.3),1e-3); s.append((d[:i]*np.log(lo)-lo*f[:i]).sum()+(d[i:]*np.log(r)-r*f[i:]).sum())
    s=np.array(s); i=int(s.argmax()); g=np.nonzero(s>s.max()-2)[0]; print(f"columns {x0}-{x1-1}: step at row {2*(i+10)} (likely {2*(g[0]+10)} to {2*(g[-1]+10)}); kept above {d[:i+10].sum()} of {f[:i+10].sum():.0f}, below {d[i+10:].sum()} of {f[i+10:].sum():.0f}")
print("THE RULE IN PLACE AND MOVED: distance of the second from the first after '128 becomes 0'")
from t9 import sh,tv,M4,R4,say
i=R4.index((0,0,2,3)); assert say(R4[i])=="128->0"
for n,a in (("top left",T),("top left, rows 128-375",T[128:]),("bottom right, rows 0-159",B[:160])):
    (A,D,BC,F),_=sh(a); raw,fl=tv(F,D).mean(),tv(BC,A).mean(); o=[]; c=cls(a.shape[:2])
    for mv in (0,16,32,64): b=a.copy(); b[c==3]=np.roll(a,mv,1)[c==3]; (_,D2,_,_),_=sh(b); e=tv(F@M4[i],D2).mean(); o.append(f"moved {mv}: {e:.4f}, gap closed {(raw-e)/(raw-fl):.2f}")
    print(f"{n} | before the rule {raw:.4f} | floor {fl:.4f} | "+" | ".join(o))
print("TOP LEFT, over 200, in two parts"); import t0
for n,a in (("rows 0-127",T[:128]),("rows 128-375",T[128:])): t0.show(n,(a>200)*255.)
