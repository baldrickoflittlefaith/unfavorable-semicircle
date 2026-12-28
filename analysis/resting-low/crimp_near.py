"""crimp_near.py OUTDIR : each letter of LIST one byte up and down, OURS, against CRIMP. Run: PYTHON -B crimp_near.py OUTDIR"""
import sys; from crimp_word import *
L = np.array([76, 73, 83, 84])
for d in (-1, 0, 1):
    h, l = ours(L+d, 11.5, sys.argv[1]+"/OURS-near.ogg"); print("OURS %s: levels %s, from CRIMP's %s: %s" % ((L+d).tolist(), h.round(2).tolist(), SEEN.tolist(), (h-SEEN).round(2).tolist()), flush=True)
