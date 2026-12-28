"""Question 3: is the speckle the same in two copies of one picture? Marks in CHECKS.txt.   python3 -I analysis/speckle/copies.py PICS.npz"""
import numpy as np, sys
Z=np.load(sys.argv[1]); rng=np.random.default_rng(23)
def pair(a,b,rows=None):
    A,B=Z[a],Z[b]; h=min(len(A),len(B)); A,B=[q[:h].reshape(-1,3).astype(float) for q in (A,B)]
    one=np.isnan(np.where(A<0,np.nan,A)[:,0])|np.isnan(np.where(B<0,np.nan,B)[:,0]); ok=~one&~np.roll(one,1)&~np.roll(one,-1)
    note=""
    if ok.sum()<1000: # BRINE: no pixel has both neighbours, so use the last shown pixel on each side
        i=np.flatnonzero(~one); A,B=A[i],B[i]; ok=np.ones(len(i),bool); note=" (nearest shown neighbours)"
    g=lambda f:f-(np.roll(f,1,0)+np.roll(f,-1,0))/2
    GA,GB=g(A)*ok[:,None],g(B)*ok[:,None]; L=len(GA); n=np.sqrt((GA**2).sum()*(GB**2).sum()); c=sum(np.fft.irfft(np.fft.rfft(GA[:,k])*np.conj(np.fft.rfft(GB[:,k])),L) for k in range(3))/n
    m=min(2000,L//20); s=c[rng.integers(m,L-m,1000)]; d=np.abs(A-B)[ok]; q=np.abs(GA)[ok]; lit=(A[ok].max(1)>=60)|(B[ok].max(1)>=60); e=np.abs(GA-GB)[ok]
    print(f"{a} and {b}{note}: pixels {ok.sum()}, grain correlation {c[0]:.4f}, best of 1,000 slides {s.max():.4f} | difference between copies: median {np.median(d):.0f}, mean {d.mean():.2f}, 99 in 100 under {np.percentile(d,99):.0f}, largest {d.max():.0f}, pixels over 12 {(np.abs(A-B)[ok].max(1)>12).sum()}"
          f" | in the lit pixels ({lit.sum()}): grain median {np.median(q[lit]):.0f}, difference median {np.median(d[lit]):.0f}")
for a,b in (("LOCK-video","LOCK"),("RELOCK","LOCK"),("LOCK-video","RELOCK"),("HARVEST","DEPTH"),("GOLDEN","GOLDEN-2022"),("BRILL-49999","BRILL"),("BRINE","BRILL"),("BRILL-49999","BRINE")): pair(a,b)
