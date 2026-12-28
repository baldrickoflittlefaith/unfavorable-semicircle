# libsndfile/libgsm skip test: a non-GSM file has the 0xD magic nibble in ~1/16 of its 33-byte frames; gsm_decode refuses the rest and the old
# 160-sample buffer is played again. Predicts: change-points on one 160 grid, geometric run lengths of mean ~16. usage: gsmruns.py noise.pkl file...
import sys,numpy as np
exec(open(__file__.replace('gsmruns','dump')).read().split("if __name__")[0])
def geo(name,runs):
    r=np.array(runs);m=r.mean();print('%-26s changes %d mean run %.1f sd %.1f (geometric sd %.1f)  share>=8 %.2f (geom %.2f) >=16 %.2f (%.2f) >=32 %.2f (%.2f)'%(name,len(r),m,r.std(),np.sqrt(m*m-m),*[v for t in(8,16,32) for v in((r>=t).mean(),(1-1/m)**(t-1))]))
for k in('f47ccf3f','5e1085c4','6c5ca3fd'):
    x=get(sys.argv[1],k)[:,0];x=x[np.nonzero(abs(x)>.02)[0][0]:np.nonzero(abs(x)>.02)[0][-1]]
    best=None
    for o in range(160):
        n=(len(x)-o)//160;f=x[o:o+n*160].reshape(-1,160);d=np.sqrt(((f[1:,8:152]-f[:-1,8:152])**2).mean(1));q=(d<.06).mean()
        if best is None or q>best[0]:best=(q,o,d)
    q,o,d=best;ch=np.nonzero(d>=.12)[0];print(k,'grid offset',o,'frames',len(d)+1,'=> file length if GSM: about',33*(len(d)+1),'bytes')
    if len(ch)>3:geo('  clip',np.diff(ch))
for f in sys.argv[2:]:
    b=np.frombuffer(open(f,'rb').read(170000),'u1');fr=b[::33]>>4;h=np.nonzero(fr==13)[0]
    if len(h)>3:geo('  '+f.split('/')[-1][:22],np.diff(h))
