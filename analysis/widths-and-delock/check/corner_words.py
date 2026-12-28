"""Separate check of the words in the corners of PORT, RUN and NODE.   python3 -I analysis/widths-and-delock/check/corner_words.py
Drop one frame in six (25 -> 30 repeats), then read groups of nine: a grey frame, then eight black (0) or white (1).  Every drop place and start is tried."""
import numpy as np, glob, os
def read(f):
    a=np.fromfile(f,np.uint8,3*600).reshape(-1,3).astype(int); s="".join("1" if v.min()>200 else "0" if v.max()<55 else "g" for v in a); r=set()
    for p in range(6):
        t="".join(c for i,c in enumerate(s) if i%6!=p); same=np.mean([s[i]==s[i-1] for i in range(1,min(300,len(s))) if i%6==p] or [0])
        for st in range(60):
            o=""
            for k in range(st,len(t)-8,9):
                w=t[k:k+9]
                if w[0]!="g" or "g" in w[1:]: break
                o+=chr(int(w[1:],2))
            o=o.rstrip("\0")
            if len(o)>=3 and all(32<=ord(c)<127 for c in o):
                first=t[st-8:st] if st>=8 else ""       # the letter before the first grey frame, if the video opens with one
                r.add((len(o),(chr(int(first,2)) if first and "g" not in first and int(first,2)>31 else "")+o,p,st,round(float(same),2)))
    return sorted(r,reverse=True)
if __name__=="__main__":
    n=0
    for f in sorted(glob.glob("viewer/composites/one-offs/*.rgb")+glob.glob("viewer/composites/*.rgb")):
        n+=1; r=read(f)
        if r: print(os.path.basename(f),"| text %r, drop place %d, start %d, share of dropped frames equal to the one before %.2f"%r[0][1:],"| other readings:",len(r)-1)
    print(n,"files, 360 readings each")
