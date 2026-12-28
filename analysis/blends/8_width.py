#!/usr/bin/env python3
"""Row width of a numbered series with gaps: mean |colour difference| of clips W apart, against the mean of all other lags.
python3 -I 8_width.py RGB.npz MAXW"""
import sys,numpy as np
z=np.load(sys.argv[1]);n=z["n"];M=int(sys.argv[2]);a=np.full((n.max()+1,3),np.nan);a[n]=z["rgb"];r=[]
for w in range(2,M):
    d=np.abs(a[w:]-a[:-w]).mean(1);d=d[~np.isnan(d)]
    if len(d)>25: r.append((d.mean(),w,len(d)))
m=np.array([t[0] for t in r]);s=1.48*np.median(np.abs(m-np.median(m)));print("median",round(np.median(m),1),"spread",round(s,1));print([(w,k,round(d,1),"%.1f"%((np.median(m)-d)/s)) for d,w,k in sorted(r)[:10]])
