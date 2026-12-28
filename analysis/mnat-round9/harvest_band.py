"""harvest_band.py OUTDIR: in which rows of HARVEST's picture (750 wide) does the hue differ while the largest and smallest number agree? Added after HARVEST's last eighth gave a high value."""
import sys; sys.path.insert(0, "analysis/mnat-round9"); from hue import *
c = np.load(O/"HARVEST, last eighth.npy").astype(np.int16); print(len(c), "frames,", len(c)/750, "rows of 750")
d = c[600*750:]; a, m, b = shares(d, 100)
for i in range(100): print("row %5.1f  A %.2f  B %.2f  pairs %d  grey or black %.2f" % (600+i*len(d)/750/100, a[i], b[i], m[i], ((d[i*len(d)//100:(i+1)*len(d)//100].max(1)-d[i*len(d)//100:(i+1)*len(d)//100].min(1)) < 40).mean()))
