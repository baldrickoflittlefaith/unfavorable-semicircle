"""python marks_all.py > marks.txt : marks M1 and M2 for every search."""
import glob
from marks import *
F = WORK + "/fits/"; A = {}
for f in sorted(glob.glob(F + "*.npy")):
    n = os.path.basename(f)[:-4]
    if n.startswith("wide"):
        k = n.endswith("light"); (x0, y0), (x1, y1) = merc(50, -120), merc(65 if k else 70, -60); A[n] = marks([f], n + " (areas of 100 km)", (x0 + x1) / 2, (y0 + y1) / 2, max(x1 - x0, y1 - y0) / 2, 100e3 * K)
    elif n == "BRING-light-10-1": A[n] = marks([f, F + "BRING-light-7-1.npy"] if os.path.exists(F + "BRING-light-7-1.npy") else [f], "BRING-light, both ranges")
    elif n != "BRING-light-7-1": A[n] = marks([f], n)
