"""Test 4 of CHECKS.txt: the tops of a 200 Hz tone, just above the lowest 16-bit number, read as VOX codes.   python shapes_low.py > shapes_low.txt
Run like shapes_vox.py. -> plow.npy (fitted numbers), sweep.npy"""
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()): from shapes_vox import *
V8=V-V.mean(0)
def numbers2(i,k,p,sg,rng,base=-32768,mul=1):
    d=(i-i0-p[3])/W-r0-k; s=mul*(p[0]+p[1]*d**2*1e-3+p[2]*d**4*1e-6)*np.sin(2*np.pi*(i-i0-p[3])/W); n=np.clip(np.round(base+s+sg*rng.standard_normal(len(i))),-32768,32767); return np.stack([n,np.round(sg*rng.standard_normal(len(i)))],1).astype(int)&65535
def tocodes(n,big=False): lo,hi=n&255,n>>8; lo,hi=(hi,lo) if big else (lo,hi); return np.stack([lo>>4,lo&15,hi>>4,hi&15],2).reshape(-1,8)
def play2(c,kind=0): w=decode(c.ravel(),kind); return np.r_[w[-2:],w][:c.size].reshape(-1,8)
def calc(i,k,p,sg,draws=20,kind=0,big=False,ko=None,**q):
    rng=np.random.default_rng(7); o=0
    for _ in range(draws if sg else 1):
        c=tocodes(numbers2(i,k,p,sg,rng,**q),big)
        if ko: c[:,ko]=c[rng.permutation(len(c))][:,ko]
        o=o+play2(c,kind)
    return o
def scores(w,i,off=0): m=bright(i); a=w-w.mean(0); return cor(w[:,3:6].mean(1)[m],lv[i][m]),cor(a.ravel(),V8[i].ravel())
A0=np.array([OLD[1]*16,OLD[2]*16,OLD[3]*16,0.])
BO=[(60,160),(0,120),(-60,120),(-4,4)]
def fit(sg,**q): R=differential_evolution(lambda p:-scores(calc(rows(0),0,p,sg,draws=3,**q),rows(0))[0],BO,popsize=10,maxiter=40,seed=1,tol=1e-5); return R.x
if __name__=="__main__":
    print("nothing fitted (old formula x 16), by size of the noise:",{s:round(scores(calc(rows(0),0,A0,s),rows(0))[0],3) for s in (0,.5,1,2,4,8)})
    F={s:fit(s) for s in (0,.5,1,2,4,8)}; S={s:scores(calc(rows(0),0,F[s],s),rows(0))[0] for s in F}; print("fitted, by size of the noise:",{s:round(v,3) for s,v in S.items()}); sg=max(S,key=S.get); p=F[sg]; np.save("plow.npy",np.r_[p,sg]); print("taken: noise %g steps; top of the tone %.1f steps in the middle, %.1f + %.1f x (d/31.6)^2 + %.1f x (d/31.6)^4, moved by %.2f frames"%(sg,p[0],p[0],p[1],p[2],p[3]))
    K=(0,200,400,600); show=lambda nm,f: print("%-46s"%nm,"  ".join("%6.3f %6.3f"%f(k) for k in K),flush=True)
    print("two scores for each piece (average of points 3 to 5, bright half | all 8 points, whole rows); pieces +0 (fitted), +200, +400, +600")
    show("VOX, fitted",lambda k:scores(calc(rows(k),k,p,sg),rows(k))); show("VOX, nothing fitted",lambda k:scores(calc(rows(k),k,A0,sg),rows(k)))
    for s in (7,-7): show("VOX, moved by %d rows"%s,lambda k:scores(calc(rows(k),k+s,p,sg),rows(k)))
    show("old formula",lambda k:(cor(old(rows(k),k)[bright(rows(k))],lv[rows(k)][bright(rows(k))]),np.nan)); show("tone without a restart",lambda k:(cor(old(rows(k),k,False)[bright(rows(k))],lv[rows(k)][bright(rows(k))]),np.nan))
    show("two measured pieces with each other",lambda k:(cor(lv[rows(k)][bright(rows(k))],lv[rows(k)+(44100 if k<400 else -44100)][bright(rows(k))]),cor(V8[rows(k)].ravel(),V8[rows(k)+(44100 if k<400 else -44100)].ravel())))
    for nm,q in (("read as IMA",dict(kind=1)),("wrong step table, same ends",dict(kind=2)),("high byte first",dict(big=True)),("16 times larger, above -32,768",dict(mul=16)),("256 times larger, above -32,768",dict(mul=256)),("around 0, not pinned",dict(base=0)),("around 0, 256 times larger",dict(base=0,mul=256))): r=fit(sg,**q); show(nm+", fitted",lambda k:scores(calc(rows(k),k,r,sg,**q),rows(k)))
    print("one code replaced by that of other frames:")
    for nm,L in (("low byte, upper half",[0]),("low byte, lower half",[1]),("high byte, upper half",[2]),("high byte, lower half",[3]),("whole high byte",[2,3]),("channel 2",[4,5,6,7])): show("  "+nm,lambda k:scores(calc(rows(k),k,p,sg,ko=L),rows(k)))
    # every second of the middle, nothing changed
    print("every second of the middle, nothing changed: second at original speed, time in HARVEST, score, moved by 7 rows"); O=[]; T1=(i0+r0*W)/44100+T0*625/44100
    for q in range(int(np.ceil(174-T1)),int(311-T1)+1):
        i=rows(0); a=N0*8+(i[0]+q*44100)*8; w=np.array(P5[a:a+len(i)*8],float).reshape(-1,8); y=np.clip(((w/128+128-5.5)/.96)[:,3:6].mean(1),0,255); m=bright(i)
        if q==int(np.ceil(174-T1)): c0=calc(i,0,p,sg)[:,3:6].mean(1)[m]; c7=calc(i,7,p,sg)[:,3:6].mean(1)[m]
        O.append((q+T1,cor(c0,y[m]),cor(c7,y[m])))
    O=np.array(O); np.save("sweep.npy",O); lim=5*np.median(abs(O[:,2])); print("pieces %d; limit %.3f; over it %d; over 0.3: %d; middle value %.3f, moved %.3f"%(len(O),lim,(O[:,1]>lim).sum(),(O[:,1]>.3).sum(),np.median(O[:,1]),np.median(O[:,2])))
    for t,a,b in O: s=int(t*70.56); print("%.1f %d:%02d:%02d %.3f %.3f"%(t,s//3600,s//60%60,s%60,a,b),end=" | ")
    print()
