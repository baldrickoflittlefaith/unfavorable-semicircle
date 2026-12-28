"B, second part: with a Bayer matrix, are the dots where picture > threshold?"
from methods import *
def go(a):
    m=dots(a)[...,3];s=smooth(m[...,None],2.5)[...,0];h,w=m.shape;q=squares(h,w); v=(s>.05)&(s<.95); out=[]
    for n in (2,4,8,16):
        L=[]
        for t in (bayer(n),bayer(n).T,bayer(n)[::-1],bayer(n)[:,::-1]):
            for y in range(n):
                for x in range(n):
                    T=np.roll(t,(y,x),(0,1)); T=np.tile(T,(h//n+1,w//n+1))[:h,:w]; r=(s>T)==(m>0); L.append((r[q&v].mean(),r[~q&v].mean()))
        b=max(L); out.append("Bayer %d: %.3f (middle of all places %.3f)"%(n,b[1],np.median([l[1] for l in L])))
    r=np.random.default_rng(1).random(s.shape); return "; ".join(out)+"; random thresholds %.3f"%((s>r)==(m>0))[v].mean()
for k,a in P.items(): print(k,"|",go(a),flush=True)
e=P["GOLDEN BL"];d=smooth(dots(e)[...,:3],3.)*255;print("made with Bayer 4 |",go(thresh(d.astype(np.float32),bayer(4),PAL["8 pure"],255)))
