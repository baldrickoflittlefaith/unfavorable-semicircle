"""Seedless test of .NET's rule on the letters, with any lags.  If each video's sound is Next(37) of one running .NET generator,
letter[t] = letter[t-55] - letter[t-34] (or one less), mod 37, which chance gives 2 times in 37.  Lost videos shift the lags,
so every pair a > b, a <= 90, is scored: z-score of the share against 2/37, within seasons, digits and letters in the file order given.
usage: lag_scan.py FILE.txt [ORDER] [planted LOSS SEED | shuffled SEED]"""
import sys, numpy as np
EL="0123456789ABCDEFGHIJKLMNOP*QRSTUVWXYZ"
order=sys.argv[2] if len(sys.argv)>2 else EL
R=[l.split() for l in open(sys.argv[1])]
se=np.array([int(r[0]) for r in R]); le=np.array([int(r[1]) for r in R])
first7=np.where(se==7)[0][:270]; le[first7]=99      # season 7a: only 0 and 1, left out as in reuse.py
full={s for s in np.unique(se) if len(set(le[(se==s)&(le<37)]))==37}   # only seasons that use all 37 sounds
le[~np.isin(se,list(full))]=99
mode=sys.argv[3] if len(sys.argv)>3 else ''
rng=np.random.default_rng(int([x for x in sys.argv if x.isdigit()][-1]) if mode in ("planted","shuffled") else 0)
if mode=='planted':     # independent .NET generator per season, letters by Next(37), videos lost at random
    loss=float(sys.argv[4]); MB=2147483647
    for s in full:
        idx=np.where(se==s)[0]; need=len(idx)
        seed=int(rng.integers(1,161803398)); a=[0]*56; mj=161803398-seed; a[55]=mj; mk=1
        for i in range(1,55):
            ii=21*i%55; a[ii]=mk; mk=mj-mk; mk+=MB if mk<0 else 0; mj=a[ii]
        for _ in range(4):
            for i in range(1,56):
                a[i]-=a[1+(i+30)%55]; a[i]+=MB if a[i]<0 else 0
        ix,ip=0,21; out=[]
        while len(out)<need:
            ix=ix%55+1; ip=ip%55+1; r=a[ix]-a[ip]; r-= r==MB; r+=MB if r<0 else 0; a[ix]=r
            if rng.random()>=loss: out.append(EL.index(order[int(r*37/MB)]))
        le[idx]=out
elif mode=='shuffled':
    for s in np.unique(se):
        idx=np.where((se==s)&(le<37))[0]; le[idx]=rng.permutation(le[idx])
code=np.array([order.index(EL[x]) if x<37 else -1 for x in le])
SIGN=-1 if 'plus' not in sys.argv else 1
best=[]
for a in range(2,91):
    for b in range(1,a):
        x=code[a:]; y=code[:-a]; z=code[a-b:-b]
        ok=(x>=0)&(y>=0)&(z>=0)&(se[a:]==se[:-a])
        d=((x-(y-z))%37 if SIGN<0 else (x-(y+z))%37)[ok]; n=len(d); h=np.count_nonzero((d==0)|(d==(36 if SIGN<0 else 1)))
        p=2/37; zs=(h-n*p)/np.sqrt(n*p*(1-p)); best.append((zs,a,b,h/n,n))
zz=np.array([t[3] for t in best]); med=np.median(zz); sd=np.std(zz)
best=[((s-med)/sd,a,b,s,n) for _,a,b,s,n in best]; best.sort(reverse=True)
print(f"[median share {med:.4f}, sd {sd:.4f}] {' '.join(sys.argv[3:])} {'plus' if SIGN>0 else 'minus'} order {order}: (55,34) z {[t for t in best if t[1]==55 and t[2]==34][0][0]:.1f}; top pairs:",
      "  ".join(f"({a},{b}) z {z:.1f} {s:.3f}" for z,a,b,s,n in best[:5]))
