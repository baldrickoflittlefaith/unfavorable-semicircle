"""What kind of file has as few good frames as LOCK? Share of 33-byte steps whose first four bits are 0xD, in windows as long as LOCK's (6,541 frames), and the longest gap.
  python3 -I -B analysis/lock-right/kinds.py LOCK.f32 LIST.txt > analysis/lock-right/kinds.txt      (needs screen.py beside it)"""
import sys, os, numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from screen import pattern
r=pattern(sys.argv[1])[140:]; i=np.flatnonzero(r); j=i[np.concatenate([[True],np.diff(i)>1])]; g=np.diff(np.concatenate([[0],j,[len(r)]]))
print(f"LOCK: {len(j)} changes ({len(i)} marks, neighbours joined) in {len(r)} blocks, {len(j)/len(r):.2%}; longest gaps {sorted(g.tolist())[-6:]}; random bytes would give 6.25%"); K={}
for p in open(sys.argv[2]):
    p=p.rstrip("\n"); b=np.fromfile(p,np.uint8); h=b[:4].tobytes(); e=p.lower().rsplit(".",1)[-1]
    k="program" if h[:2]==b"MZ" else "picture tga" if e=="tga" else "sound wav" if e=="wav" else "zip" if h[:2]==b"PK" else "installer database" if h==b"\xd0\xcf\x11\xe0" else "video roq" if e=="roq" else "text or other"
    a=b[::33]>>4==13
    for s in range(0,max(1,len(a)-6540),6541):
        w=a[s:s+6541]
        if len(w)<2000: continue
        z=np.flatnonzero(w); K.setdefault(k,[]).append((w.mean(),np.diff(np.concatenate([[0],z,[len(w)]])).max()))
for k,v in K.items(): v=np.array(v); print(f"{k:20s} windows {len(v):5d}; share good, 10/50/90 of 100: {np.round(100*np.percentile(v[:,0],[10,50,90]),2)}%; between 1.5% and 2.5% and with a gap over 500: {((v[:,0]>.015)&(v[:,0]<.025)&(v[:,1]>500)).mean():.1%}")
