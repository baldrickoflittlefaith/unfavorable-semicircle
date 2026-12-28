"""python3 -B allsteps.py AVG.npz SAMPLE.npz OUT.npz : a quality step for every video, borrowed from the sampled video with the nearest background (one of 5, at random), for a simulated set as large as the real one"""
import sys,numpy as np
A=np.load(sys.argv[1])['m'][:,:2500]; b=np.concatenate([np.median(A[i:i+3000],1) for i in range(0,len(A),3000)]); Z=np.load(sys.argv[2]); g=np.random.default_rng(4); o=np.argsort(b[Z['pick']]); p=np.searchsorted(b[Z['pick']][o],b)+g.integers(-2,3,len(b)); np.savez(sys.argv[3],pick=np.arange(len(b)),qp=Z['qp'][o[np.clip(p,0,len(o)-1)]])
