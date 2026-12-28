"""What the stretches of DOOM3.exe that were not found in LOCK (analysis/lock-icons/lead_check.txt) hold: share of zero bytes, and the best repeat.
  python3 -B analysis/family-pages/lock_misses.py DOOM3.exe > analysis/family-pages/lock_misses.txt"""
import numpy as np,sys
e=np.fromfile(sys.argv[1],np.uint8)
for p in (4220000,4280000,4460000,4640000,5240000,5230000,3860000,4700000):
    s=e[p:p+20000]; v,c=np.unique(s,return_counts=True); q=c/c.sum(); ac=max((np.corrcoef(s[:-d].astype(float),s[d:].astype(float))[0,1],d) for d in range(1,700))
    print(p,"share zero",round((s==0).mean(),2),"bits/byte",round(-(q*np.log2(q)).sum(),2),"commonest",v[c.argmax()],round(c.max()/20000,2),"best repeat",ac, bytes(s[:24]))
