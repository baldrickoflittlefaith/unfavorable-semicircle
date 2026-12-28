# lv.py: needs g.i16. Where the levels of the whole soundtrack lie, and the runs of silence. A plain text file has no byte above 126 and no byte 0.
import numpy as np
x=np.memmap("g.i16","<i2","r"); H=np.zeros(300*4); E=np.zeros(300*4); A=np.zeros(8); n=0; CH=1<<23
for c in range(0,len(x)-CH,CH):
    v=x[c:c+CH]/64.
    A[:6]+=[(v<=1).sum(),(v<9).sum(),((v>=9)&(v<=126)).sum(),(v>126).sum(),(v>=200).sum(),(v>=254).sum()]; n+=len(v)
    E+=np.histogram(v,bins=1200,range=(-20,280))[0]
    # flat stretches: moves less than 1.5 over 80 samples
    s=np.lib.stride_tricks.sliding_window_view(v[::4],20); flat=(s.max(1)-s.min(1))<1.5
    H+=np.histogram(s[flat].mean(1),bins=1200,range=(-20,280))[0]
print("share of samples: <=1, <9, 9..126, >126, >=200, >=254:",[round(float(a/n),4) for a in A[:6]])
for nm,h in (("flat levels",H),("all samples",E)):
    g=h.reshape(300,4).sum(1); print(nm,"by whole byte 0..80:",{i-20:int(g[i]*1000/g[20:101].sum()) for i in range(20,101,2)})
# silent runs of 3 s or more, and their level
H=44100; runs=[]; s=None; m=len(x)//H
for i in range(m+1):
    q = i<m and x[i*H:(i+1)*H].std()<32
    if q and s is None: s=i
    if not q and s is not None:
        if i-s>=3: runs.append((s,i-s,round(float(np.median(x[s*H+H:i*H-H]))/64,1)))
        s=None
print("silent runs (start s, length s, byte):",runs)
