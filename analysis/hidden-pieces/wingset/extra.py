"""extra.py : joins first, then hard overload; see the last lines of CHECKS.txt. Tests A and B here; C by lead_check2.py on made2/."""
import numpy as np,makelib as m,constants as c
from scipy.signal import resample_poly; from foldp import curves,prof,agree
(m.H/"made2").mkdir(exist_ok=True)
for k in "harvest redloc holdout wingset".split():
    j=m.unit(m.lay(resample_poly(m.src("one-offs/"+k,150),2,1))); m.save(np.clip(j,-.3,.3),"../made2/O_"+k); f=m.H/"made2"/("O_"+k+".webm")
    x=m.read(f,0,600,1,44100)[0].astype(float); W,Q=c.side(x,44100); c.tell("O_"+k,0,W[None],Q[None]); N=np.random.default_rng(1).uniform(1853*.8,1853*1.2,300); N=N[abs(N-1853)>3]
    print("   B: "+"  ".join("%s %.2f/%.2f"%(q,agree(prof(v,1853,16)),max(agree(prof(v,p,16)) for p in N)) for q,v in curves(x,44100).items()),flush=True)
