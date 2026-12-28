"""building_real.py FOLDER: the same for the eight sounds of the videos, from dec"""
import sys,numpy as np; sys.path.insert(0,sys.argv[1]); from notes import *; import measure
for n in "DELOCK REDLOC RETIO BRINE HOLDOUT GOLDEN HULL BROAD".split():
    z=np.load(f'dec/{n}.npz'); ch,fs,st=measure.channels(z['a'],int(z['fs'])); np.save(f'ev6/{"music" if n in("DELOCK","REDLOC","RETIO") else "non"}-real{n}.npy',tones(ch[0][1],fs))
