"""Six ordinary sounds, each put through Paulstretch twice (different dice), saved as Vorbis, in the shape analysis/limit-copies expects.
paulpairs.py WORK OUT slowing halfblock     writes OUT/cuts.npz. Then run changes.py, addition.py and control.py of analysis/limit-copies on OUT."""
import sys,os,numpy as np; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from make import *
W,O,s,half=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]); os.makedirs(O,exist_ok=True); LAG=[550,440,660,770,660,440]; D=[15.35,15.10,18.15,15.35,17.10,15.65]; o={}; rng=np.random.default_rng(int(s*100)+half)
for i,n in enumerate(('saints','joy','greensleeves','robotvoice','alsavoice','fdr')):
    x=np.load(f'{W}/{n}.npy'); L=int(D[i]*SR/s)+2*half; a=min(int(8*SR),len(x)-L-1); x=x[a:a+L]; N=int((D[i]+2)*SR)
    y=[paul(x,s,half,rng) for _ in (0,1)]; put=lambda v,d:np.pad(v[:N-SR-d],(SR+d,0)); fit=lambda v:np.pad(v,(0,max(0,N-len(v))))[:N]
    A,B=fit(put(y[0],0)),fit(put(y[1],LAG[i])); g=.3/np.abs(A).max(); st=lambda v:np.stack([v,0*v],1).astype(float)
    o[f'a{i}']=st(fit(codec(g*A,'vorbis',O))); o[f'b{i}']=st(fit(codec(g*B,'vorbis',O)))
    if i<3: o[f'm{i}']=st(fit(codec(np.pad(g*A,(1600,0))[:N],'aac',O)))
np.savez(O+'/cuts.npz',**o)
