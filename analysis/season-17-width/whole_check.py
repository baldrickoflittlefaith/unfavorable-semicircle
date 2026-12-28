"""whole_check.py : pieces-1 at 100, all 5,367 videos: the layout stored by a run with the frozen consensus step against the one fast.py makes from the same last layouts"""
from lists import *; import fast
z=np.load(T2+'/cap/pieces-1-100-1.npz'); p,_=fast.consensus(z['S'],int(z['W'])); q=np.load(T2+'/all/pieces-1-100.npz')['pos']; print('pieces-1 at 100:',len(p),'videos,',int((p-p[0]==q-q[0]).sum()),'in the same place')
