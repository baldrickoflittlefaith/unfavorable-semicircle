# Viterbi: bytes = packed 3-bit pixels (MSB first), each 0 or v. usage: bits3.py noise.pkl prefix enc start nrows out.png [phasebits]
import sys,numpy as np
from PIL import Image
sys.path.insert(0,sys.path[0] or '.')
exec(open(__file__.replace('bits3','dump')).read().split("if __name__")[0])
pkl,k,enc,st,nr,out=sys.argv[1:7];st=int(st);nr=int(nr)
x=get(pkl,k)[1600+st:1600+st+nr*48,0];T=ENC[enc]
if len(x)<nr*48:x=np.pad(x,(0,nr*48-len(x)))
def vit(x,ph,pen=2.0,sig=.05):
    # bit pattern: bit i is 1 iff mask(pixel) and (i+ph)%3==0 ; pixel=(i+ph)//3
    n=len(x)*8; # state = mask of current pixel; process byte by byte with pixel straddle
    # brute: for each byte enumerate masks of the pixels it touches (3 or 4)
    import itertools
    cost={0:0.,1:0.};back=[]
    for b in range(len(x)):
        p0=(b*8+ph)//3;p1=(b*8+7+ph)//3;np_=p1-p0+1
        first_new=(b*8+ph)%3==0
        nc={};bk={}
        for m in itertools.product((0,1),repeat=np_):
            by=0
            for i in range(8):
                g=b*8+i+ph
                if g%3==0 and m[g//3-p0]:by|=128>>i
            e=(x[b]-T[by])**2/(2*sig*sig)+pen*sum(m[i]!=m[i+1] for i in range(np_-1))
            for s in(0,1):
                if not first_new and s!=m[0]:continue
                c=cost[s]+e+(pen*(s!=m[0]) if first_new else 0)
                if m[-1] not in nc or c<nc[m[-1]]:nc[m[-1]]=c;bk[m[-1]]=(s,m)
        for s in(0,1):
            if s not in nc:nc[s]=1e18;bk[s]=(0,(0,)*np_)
        cost=nc;back.append((bk,p0))
    s=min(cost,key=cost.get);tot=cost[s];M=np.zeros((n+ph)//3+2,int)
    for bk,p0 in back[::-1]:
        s,m=bk[s];M[p0:p0+len(m)]=m
    return tot,M
res=[(vit(x,ph),ph) for ph in(0,1,2)]
for (t,M),ph in res:print(k,'phase',ph,'cost/byte',round(t/len(x),3),'fill',M.mean().round(3))
(t,M),ph=min(res,key=lambda r:r[0][0])
im=M[:nr*128].reshape(nr,128)
Image.fromarray((im*255).astype('u1')).resize((768,nr*6),0).save(out)
np.save(sys.argv[7],im) if len(sys.argv)>7 else 0
