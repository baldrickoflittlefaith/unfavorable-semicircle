"Are the stripe colours steps of hue, saturation and lightness?   python -B analysis/golden-stripes/hsl.py PICS.npz"
import numpy as np, sys, colorsys
from collections import Counter
G=np.load(sys.argv[1])["GOLDEN-2022"]
def make(hs,ss,ls):
    s={}
    for h in hs:
        for a in ss:
            for l in ls: s.setdefault(tuple(int(v*255+.5) for v in colorsys.hls_to_rgb(h/255,l/255,a/255)),(h,a,l))
    return s
H12=[int(k*255/12+.5) for k in range(12)]
S=make(H12,(0,128,255),(0,64,128,192,255)); R={(a,b,c):0 for a in (0,128,255) for b in (0,128,255) for c in (0,128,255)}
print("colours the HSL steps can make:",len(S),"| the 0/128/255 steps:",len(R),"| shared:",len(set(S)&set(R)))
for n,p in (("top right, odd-odd",G[1:376:2,387:769:2]),("top right, the rest",np.concatenate([G[0:376:2,386:769].reshape(-1,3),G[1:376:2,386:769:2].reshape(-1,3)])),("top left, odd-odd",G[1:376:2,1:384:2]),("bottom left",G[387:674,1:384]),("bottom right",G[387:674,387:769]),("strip",G[677:769,1:769])):
    c=Counter(map(tuple,p.reshape(-1,3).tolist())); c.pop((0,0,0)); t=sum(c.values()); top=[k for k,v in c.items() if v>=4]
    print(n,"| lit",t,"| HSL steps %.3f | 0/128/255 steps %.3f | colours used 4+ times: %d, on HSL steps %d, on 0/128/255 %d"%(sum(v for k,v in c.items() if k in S)/t,sum(v for k,v in c.items() if k in R)/t,len(top),sum(k in S for k in top),sum(k in R for k in top)))
    if n=="top right, odd-odd":
        for k in sorted(top,key=lambda k:-c[k]): print("    ",k,c[k],"HSL",S.get(k),"" if k in S or k in R else "neither")
# how special is it? other step counts
c=Counter(map(tuple,G[1:376:2,387:769:2].reshape(-1,3).tolist())); c.pop((0,0,0)); top=[k for k,v in c.items() if v>=4]; print("other step counts: hue steps, sat steps, light steps -> common colours made exactly, colours in the set")
r=[]
for h in range(2,25):
    for s in (1,2,3,4):
        for l in (2,3,4,5,6,8):
            q=make([int(k*255/h+.5) for k in range(h)],[min(255,int(k*256/s)) for k in range(s+1)],[min(255,int(k*256/l)) for k in range(l+1)]); r.append((sum(k in q for k in top),-len(q),h,s,l))
print(sorted(r,reverse=True)[:8])
