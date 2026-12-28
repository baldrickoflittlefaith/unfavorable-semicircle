"""Separate check: does NODE hold a second word?  Drop one frame in six at the place the first word uses, then read letters
(a grey frame, then eight black or white) anywhere in PORT, RUN and NODE.   python3 -I analysis/widths-and-delock/check/node_song.py"""
import numpy as np
for n,true in(("port",332),("run",449),("node",699)):
    a=np.fromfile(f"viewer/composites/one-offs/{n}.rgb",np.uint8).reshape(-1,3).astype(int)
    k=np.arange(len(a))%6!=4; b=a[k]; same=(np.abs(a[4::6]-a[3::6][:len(a[4::6])]).max(1)<=6).mean()
    s="".join("1" if v.min()>200 else "0" if v.max()<55 else "g" for v in b); hits=[]; i=0
    while i<len(s)-17:
        o=""; j=i
        while j+9<=len(s) and s[j]=="g" and "g" not in s[j+1:j+9]: o+=chr(int(s[j+1:j+9],2)); j+=9
        if len(o)>=3 and all(32<=ord(c)<127 for c in o): hits.append((o,(i-8 if False else i),i//true,i%true,s[max(0,i-8):i])); i=j
        else: i+=1
    print(n,"frames",len(a),"-> kept",len(b),f"| {true} wide gives {len(b)/true:.4f} rows | repeats equal {same:.4f}")
    for o,p,r,c,before in hits:
        first=chr(int(before,2)) if len(before)==8 and "g" not in before and 31<int(before,2)<127 else ""
        print(f"   {first+o!r} row {r}, column {c-8 if first else c}")
