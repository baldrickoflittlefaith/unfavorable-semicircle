"""Could the screen have found the right file? Takes stretches of DOOM3.exe, decodes them, plays them backwards, slowed and filtered as LOCK is, reads the changes
with the same code, and looks for them in the whole program at all offsets. A calibration on a known file, not evidence about LOCK. It has no Opus or voice in it.
  python3 -I -B analysis/lock-right/power.py DOOM3.exe EMPTYFOLDER > analysis/lock-right/power.txt"""
import sys, os, numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from gsm import decode, slow, P
from screen import pattern, screen
b=open(sys.argv[1],"rb").read(); t=sys.argv[2]+"/t.f32"
for at in (500007,2000011,3500000,4100020,5000001):
    d=slow(decode(b[at:at+33*6700])[::-1]); n=int(len(d)*P); y=d[np.minimum((np.arange(n)/P).astype(int),len(d)-1)].astype("<f4"); y=np.concatenate([np.zeros(int(15*P),"f4"),y]); np.stack([y,y],1).tofile(t)
    s=screen(pattern(t)[140:],b); print(f"stretch from byte {at}: best {s[0]:.3f}, {s[2]}, byte {s[3]*33+s[1]} (true {at})",flush=True); os.remove(t)
