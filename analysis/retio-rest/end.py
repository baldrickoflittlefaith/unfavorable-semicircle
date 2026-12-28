"""end.py HERE RETIO RECORD : where RETIO's sound begins and ends"""
import sys; sys.path.insert(0,sys.argv[1]); from snd import *
a=read(sys.argv[2]); e=np.array([a[i:i+44].std() for i in range(0,len(a)-44,44)]); k=np.flatnonzero(e>.03); print("loud from %.3f to %.3f s"%(k[0]*44/SR,(k[-1]+1)*44/SR)); b=read(sys.argv[3]); print("record length",len(b)/SR,"end of copy at 1.0018:",3810.67/SR+len(b)/SR*1.0018, "at 1.0016, 1.0020:", 3810.67/SR+len(b)/SR*1.0016,3810.67/SR+len(b)/SR*1.0020)
