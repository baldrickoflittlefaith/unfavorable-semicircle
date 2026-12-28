"""notes.py HERE STRAIGHT.npz RECORD : the notes the straightened layer holds, and the record's"""
import sys; sys.path.insert(0,sys.argv[1]); import numpy as np; from tempo import *; from scipy.ndimage import uniform_filter1d as uf
R,t,m,st,f0=load(sys.argv[2]); av=np.nanmean(R,1); c=np.isfinite(R).sum(1); av[c<400]=np.nan
av=av-np.nan_to_num(uf(np.nan_to_num(av),13)); o=[i for i in range(1,len(av)-1) if av[i]>av[i-1] and av[i]>=av[i+1] and av[i]>.12]; print("layer peaks, st over row 0 (%.1f Hz):"%f0, [(i/4,round(float(av[i]),2)) for i in o])
b=read(sys.argv[3]); search.HOP=20; B=search.cq(b,40,384,8192); B=np.clip(B-uf(B,33,axis=0),0,None); ba=B[:,2000:].mean(1); ba-=uf(ba,13); print("record", [(round(40*2**(i/48),1),round(float(ba[i]),2)) for i in range(1,383) if ba[i]>ba[i-1] and ba[i]>=ba[i+1] and ba[i]>.12])
