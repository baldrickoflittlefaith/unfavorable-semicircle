"""Where inside a block does the sound switch from one repeated pattern to the next? Uses only switches with 2 steady blocks before and 2 after.
  python3 -I -B analysis/lock-right/edges.py LOCK.f32 > analysis/lock-right/edges.txt"""
import sys, numpy as np
B=11815.4; P=B/160; R=48000; x=np.fromfile(sys.argv[1],"<f4").reshape(-1,2)[:,1].astype(float); c=np.concatenate([[0],np.cumsum(x)])
e=np.arange(0,len(x),P); v=np.diff(np.interp(e,np.arange(len(c)),c))/P; v[1:]-=.9535*v[:-1]
d=np.abs(v[160:]-v[:-160]); s=np.convolve(d,np.ones(160),"valid")                      # s[i]: difference between the block at i and the next
same=s<160*.012; out=[]; i=160
# a switch at t: the block before t repeats the one before it, the block after t is repeated by the next
C=np.concatenate([[0],np.cumsum(d)]); n=len(v)
for t in range(320,n-480):
    if s[t-320]<160*.012 and s[t]<160*.012 and s[t-160]>160*.03: out.append(t)
g=[]; 
for t in out:
    if g and t-g[-1][-1]<=60: g[-1].append(t)
    else: g.append([t])
print(len(g),"clean switches: time in s, block, edge as earliest and latest possible old sample (0 to 159)")
for a in g: print(f"{a[0]*P/R:8.2f} {a[0]//160:5d} {a[0]%160:4d} {a[-1]%160:4d}")
