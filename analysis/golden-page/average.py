"""average.py FOLDER : the public sentence "This network connection does not exist." as read at its many places, one by one and averaged. FOLDER is that of analysis/golden-source/final.py. Prints only the values of that sentence.   python3 -B average.py FOLDER"""
import glob, sys, numpy as np
S = "This network connection does not exist."; t = np.array([ord(c) for c in S]); T = np.zeros(77); T[::2] = t; A = []
for f in sorted(glob.glob(sys.argv[1]+"/f_*.npz")):
    v = np.nan_to_num(np.load(f)["v"].astype("f8"), nan=300.); W = np.lib.stride_tricks.sliding_window_view(v, 77); e = np.sqrt(((W-T)**2).mean(1)); A += [W[i] for i in np.flatnonzero(e < 2)]
A = np.array(A); d = np.abs(np.round(A[:, ::2])-t); m = A.mean(0)
print("places with an error under 2 bytes:", len(A)); print("single readings of a letter: exact %.3f, off by one %.3f, by two %.3f, by three %.3f, by more %.3f" % tuple([(d == k).mean() for k in range(4)]+[(d > 3).mean()]))
r = np.round(m[::2]).astype(int); print("averaged letters:", *r); print("right letters:   ", *t); print("averaged: exact %d, off by one %d, by more %d of 39 | mean excess %.2f | zeros at most %.2f" % ((r == t).sum(), (abs(r-t) == 1).sum(), (abs(r-t) > 1).sum(), (m[::2]-t).mean(), m[1::2].max()))
