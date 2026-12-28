"""Afterthought, no mark set beforehand: how many pieces come before the first valid one, if a program is opened as GSM from its first byte?   python3 -I -B start.py LIST > start.txt
LOCK: about 8 silent blocks at the start (file played forwards), 219 at the end (if played backwards, these are the pieces before the first valid one)."""
import sys, numpy as np
F=[];
for l in open(sys.argv[1]):
    t,s,h,p=l.rstrip("\n").split("\t"); a=np.fromfile(p,"u1",count=660000)
    if a[:2].tobytes()!=b"MZ": continue
    k=np.flatnonzero(a[::33]>>4==13); F.append((k[0] if len(k) else 20000,int(s)))
F=np.array(F)
for nm,x in (("all Windows programs",F[:,0]),("of 150,000 to 400,000 bytes",F[F[:,1]<400000][:,0])): print(f"{nm}: {len(x)} | pieces before the first valid one, 10/50/90 of 100: {np.percentile(x,[10,50,90]).astype(int).tolist()} | 6 to 9: {((x>=6)&(x<=9)).mean():.1%} | 200 and more: {(x>=200).mean():.1%} | 219 to 225: {((x>=219)&(x<=225)).mean():.1%}")
